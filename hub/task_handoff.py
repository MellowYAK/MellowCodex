"""Transfer chat-scoped work through Hub or registered ownership adapters."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from .config import STATE

from .conversations import Conversations
from .store import Conflict


def _project(conversations: Conversations, source: str, target: str) -> Path:
    with conversations.store.connect() as db:
        rows=[db.execute('SELECT c.project_id,p.path FROM chats c JOIN projects p ON p.id=c.project_id WHERE c.id=?',(cid,)).fetchone()
              for cid in (source,target)]
    if not all(rows) or rows[0]['project_id'] != rows[1]['project_id']:
        raise Conflict('Source and destination chats must be in the same project')
    return Path(rows[0]['path'])


_ADAPTERS = {}


def register_ownership_adapter(name, adapter):
    """Register an adapter whose accept atomically moves tasks and file claims.

    The adapter must fence active writes, reconcile only stale prior-generation
    locks, and make rollback safe for the current attempt.
    """
    if not re.fullmatch(r'[a-z][a-z0-9_-]{0,63}', name) or name == 'hub':
        raise ValueError('Invalid adapter name')
    if any(not callable(getattr(adapter, method, None))
           for method in ('prepare', 'accept', 'cancel', 'owners', 'file_claims', 'rollback')):
        raise TypeError('Incomplete ownership adapter')
    _ADAPTERS[name] = adapter


class ConfiguredIndexAdapter:
    """Bridge an explicitly owner-approved task-index CLI, not arbitrary repo code.

    The compatible index owns its transaction and preserves task IDs, claims,
    revisions and events. No automatic discovery or execution of repo scripts.
    """
    def __init__(self, root, script, files):
        self.root = root
        self.script = script
        self.files = files

    def _verified_script(self, project):
        if project.resolve() != self.root:
            raise Conflict('Ownership adapter is not approved for this project')
        for relative, digest in self.files.items():
            path = self.root / relative
            if (Path(relative).is_absolute() or '..' in Path(relative).parts
                    or path.is_symlink() or not path.resolve().is_relative_to(self.root)
                    or not path.is_file() or
                    hashlib.sha256(path.read_bytes()).hexdigest() != digest):
                raise Conflict('Approved ownership adapter source changed; owner review required')
        return self.root / self.script

    def _run(self, project, args, token=None):
        script = self._verified_script(project)
        try:
            completed = subprocess.run(
                [sys.executable, str(script), 'task', *args],
                input=token+'\n' if token is not None else '',
                cwd=str(self.root), capture_output=True, text=True,
                timeout=20, check=False)
            if len(completed.stdout) > 8_000_000:
                raise ValueError('Adapter output too large')
            result = json.loads(completed.stdout)
            if not isinstance(result, dict):
                raise ValueError('Invalid adapter result')
        except (subprocess.TimeoutExpired, OSError, ValueError) as exc:
            raise Conflict('Ownership adapter outcome unverified; reconcile before retry') from exc
        if completed.returncode:
            error = result.get('error', '')
            if not isinstance(error, str) or not re.fullmatch(r'[A-Z][A-Z0-9_]{0,100}', error):
                error = 'Project ownership adapter rejected request'
            raise Conflict(error)
        return result

    def prepare(self, project, source_owner, target_owner, task_ids):
        if not all(isinstance(t, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}', t)
                   for t in task_ids):
            raise ValueError('Invalid project task ID')
        return self._run(project, ['handoff-prepare', '--owner', source_owner,
                                  '--to-owner', target_owner, '--ids', *task_ids])

    def accept(self, project, source_owner, target_owner, handoff_id, token):
        if '\n' in token or '\r' in token:
            raise ValueError('Invalid handoff capability')
        return self._run(project, ['handoff-accept', '--owner', target_owner,
                                  '--from-owner', source_owner, '--handoff-id', handoff_id], token)

    def cancel(self, project, source_owner, target_owner, handoff_id):
        return self._run(project, ['handoff-cancel', '--owner', source_owner,
                                  '--to-owner', target_owner, '--handoff-id', handoff_id])

    def ownership_snapshot(self, project, task_ids):
        rows = self._run(project, ['list', '--limit', '10000']).get('tasks')
        if not isinstance(rows, list):
            raise Conflict('Ownership readback unavailable')
        tasks = {r['id']: r for r in rows if isinstance(r, dict) and r.get('id') in task_ids}
        if set(tasks) != set(task_ids):
            raise Conflict('Ownership readback missing transferred tasks')
        owners, claims = {}, {}
        for tid, row in tasks.items():
            owner, paths = row.get('owner'), row.get('paths')
            if not isinstance(owner, str) or not owner or not isinstance(paths, list) or not paths:
                raise Conflict('Ownership readback missing file claims')
            owners[tid] = owner
            for path in paths:
                if not isinstance(path, str) or not path:
                    raise Conflict('Invalid file claim readback')
                claims[(tid, path)] = owner
        return owners, claims

    def owners(self, project, task_ids):
        return self.ownership_snapshot(project, task_ids)[0]

    def file_claims(self, project, task_ids):
        return self.ownership_snapshot(project, task_ids)[1]

    def rollback(self, project, source_owner, target_owner, handoff_id):
        # The index rolls back its own failed transaction. After commit, reversing
        # a transfer without a new authorized capability would be a new mutation.
        raise Conflict('Committed transfer requires ownership reconciliation')


def _configured_adapter(name, project):
    # Server-local owner configuration, never a project manifest or MCP argument.
    path = STATE / 'ownership-adapters.json'
    if not path.is_file() or path.is_symlink():
        return None
    try:
        if path.stat().st_size > 128_000:
            raise ValueError('Oversized adapter configuration')
        config = json.loads(path.read_text(encoding='utf-8-sig'))
        if config.get('version') != 1:
            raise ValueError('Unsupported adapter configuration')
        entries = config.get('backends', {}).get(name, [])
        if not isinstance(entries, list) or len(entries) > 64:
            raise ValueError('Invalid adapter configuration')
        matches = [entry for entry in entries
                   if Path(entry['root']).is_absolute() and
                   Path(entry['root']).resolve() == project.resolve()]
        if not matches:
            return None
        if len(matches) != 1:
            raise ValueError('Ambiguous adapter configuration')
        entry = matches[0]
        script, files = entry['script'], entry['files']
        if (not isinstance(files, dict) or not 1 <= len(files) <= 64 or
                script not in files or Path(script).suffix.lower() != '.py' or
                not all(isinstance(k, str) and isinstance(v, str)
                        and re.fullmatch(r'[a-f0-9]{64}', v) for k, v in files.items())):
            raise ValueError('Missing approved adapter source hashes')
        return ConfiguredIndexAdapter(project.resolve(), script, files)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        raise Conflict('Invalid owner-approved ownership adapter configuration') from exc


def _adapter(name, project):
    adapter = _ADAPTERS.get(name)
    if adapter is None:
        adapter = _configured_adapter(name, project)
    if adapter is None:
        raise Conflict('No ownership adapter registered for this project backend')
    return adapter


def prepare(conversations: Conversations, source: str, target: str, task_ids: list[str],
            backend: str = 'hub') -> dict:
    project = _project(conversations, source, target)
    if not task_ids or len(task_ids)>100 or len(set(task_ids))!=len(task_ids):
        raise ValueError('Provide 1 to 100 distinct task IDs')
    if backend == 'hub':
        if not all(re.fullmatch('[a-f0-9]{32}', tid) for tid in task_ids):
            raise ValueError('Invalid Hub task ID')
        return {'backend':'hub', **conversations.handoff_prepare(source,target,task_ids)}
    result = _adapter(backend, project).prepare(project, 'chatgpt:'+source,
                                       'chatgpt:'+target, task_ids)
    return {'backend':backend,'state':'prepared',**result}


def accept(conversations: Conversations, source: str, target: str, handoff_id: str,
           token: str, backend: str = 'hub') -> dict:
    project=_project(conversations,source,target)
    if not re.fullmatch('[a-f0-9]{32}',handoff_id) or not 20<=len(token)<=256:
        raise ValueError('Invalid handoff capability')
    if backend=='hub':
        result = conversations.handoff_accept(source,target,handoff_id,token)
        with conversations.store.connect() as db:
            owned = {row['task_id'] for row in db.execute(
                'SELECT task_id FROM chat_tasks WHERE chat_id=?', (target,))}
        if not set(result['task_ids']).issubset(owned):
            raise Conflict('Destination no longer owns handed-off tasks')
        return {'backend':'hub', **result}
    adapter = _adapter(backend, project)
    source_owner, target_owner = 'chatgpt:'+source, 'chatgpt:'+target
    # accept is atomic at the backend; a rejected/unknown request is not
    # authorization to reverse any existing ownership.
    result = adapter.accept(project, source_owner, target_owner, handoff_id, token)
    try:
        task_ids = result.get('task_ids')
        if (not isinstance(task_ids, list) or not task_ids or
                len(task_ids) != len(set(task_ids))):
            raise Conflict('Adapter did not return distinct transferred task IDs')
        snapshot = getattr(adapter, 'ownership_snapshot', None)
        if callable(snapshot):
            owners, file_claims = snapshot(project, task_ids)
        else:
            owners = adapter.owners(project, task_ids)
            file_claims = adapter.file_claims(project, task_ids)
        if any(owners.get(task_id) != target_owner for task_id in task_ids):
            raise Conflict('Destination task ownership not verified')
        if not isinstance(file_claims, dict) or any(
                owner != target_owner for owner in file_claims.values()):
            raise Conflict('Destination file ownership not verified')
    except Exception as exc:
        if result.get('idempotent'):
            raise
        try:
            adapter.rollback(project, source_owner, target_owner, handoff_id)
        except Exception as rollback_exc:
            raise Conflict('Handoff rollback requires recovery') from rollback_exc
        raise
    return {'backend':backend,'can_continue':True,**result}


def cancel(conversations: Conversations, source: str, target: str, handoff_id: str,
           backend: str = 'hub') -> dict:
    project=_project(conversations,source,target)
    if not re.fullmatch('[a-f0-9]{32}',handoff_id):raise ValueError('Invalid handoff ID')
    if backend=='hub':
        return {'backend':'hub',**conversations.handoff_cancel(source,target,handoff_id)}
    return {'backend':backend,**_adapter(backend, project).cancel(
        project, 'chatgpt:'+source, 'chatgpt:'+target, handoff_id)}
