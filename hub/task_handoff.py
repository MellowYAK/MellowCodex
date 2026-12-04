"""Transfer chat-scoped work through Hub or registered ownership adapters."""
import re
from pathlib import Path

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


def _adapter(name):
    adapter = _ADAPTERS.get(name)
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
    result = _adapter(backend).prepare(project, 'chatgpt:'+source,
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
    adapter = _adapter(backend)
    source_owner, target_owner = 'chatgpt:'+source, 'chatgpt:'+target
    try:
        result = adapter.accept(project, source_owner, target_owner, handoff_id, token)
        task_ids = result.get('task_ids')
        if (not isinstance(task_ids, list) or not task_ids or
                len(task_ids) != len(set(task_ids))):
            raise Conflict('Adapter did not return distinct transferred task IDs')
        owners = adapter.owners(project, task_ids)
        file_claims = adapter.file_claims(project, task_ids)
        if any(owners.get(task_id) != target_owner for task_id in task_ids):
            raise Conflict('Destination task ownership not verified')
        if not isinstance(file_claims, dict) or any(
                owner != target_owner for owner in file_claims.values()):
            raise Conflict('Destination file ownership not verified')
    except Exception as exc:
        if 'result' in locals() and result.get('idempotent'):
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
    return {'backend':backend,**_adapter(backend).cancel(
        project, 'chatgpt:'+source, 'chatgpt:'+target, handoff_id)}
