"""Transfer chat-scoped work through the Hub or a project's task-index adapter."""
import json
import re
import subprocess
import sys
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


def _adapter(project: Path) -> Path:
    script = project / 'tools' / 'project_index' / 'yak_index_cli.py'
    if not script.is_file() or script.is_symlink() or script.resolve().parent.parent.parent != project.resolve():
        raise Conflict('This project has no supported task-index handoff adapter')
    return script


def _run(project: Path, args: list[str], token: str | None = None) -> dict:
    script = _adapter(project)
    try:
        completed = subprocess.run([sys.executable, str(script), 'task', *args],
                                   input=(token+'\n') if token is not None else None,
                                   cwd=str(project), capture_output=True, text=True,
                                   timeout=20, check=False)
        result = json.loads(completed.stdout)
    except (subprocess.TimeoutExpired, OSError, ValueError) as exc:
        raise Conflict('Project task-index handoff failed; inspect adapter health') from exc
    if completed.returncode:
        raise Conflict(str(result.get('error') or 'Project task-index rejected handoff')[:160])
    return result


def prepare(conversations: Conversations, source: str, target: str, task_ids: list[str],
            backend: str = 'hub') -> dict:
    project = _project(conversations, source, target)
    if not task_ids or len(task_ids)>100 or len(set(task_ids))!=len(task_ids):
        raise ValueError('Provide 1 to 100 distinct task IDs')
    if backend == 'hub':
        if not all(re.fullmatch('[a-f0-9]{32}', tid) for tid in task_ids):
            raise ValueError('Invalid Hub task ID')
        return {'backend':'hub', **conversations.handoff_prepare(source,target,task_ids)}
    if backend != 'project_index':raise ValueError('Unknown handoff backend')
    if not all(re.fullmatch('YAK-[a-f0-9]{12}',tid) for tid in task_ids):
        raise ValueError('Invalid project-index task ID')
    result=_run(project,['handoff-prepare','--owner','chatgpt:'+source,
                         '--to-owner','chatgpt:'+target,'--ids',*task_ids])
    return {'backend':'project_index','state':'prepared',**result}


def accept(conversations: Conversations, source: str, target: str, handoff_id: str,
           token: str, backend: str = 'hub') -> dict:
    project=_project(conversations,source,target)
    if not re.fullmatch('[a-f0-9]{32}',handoff_id) or not 20<=len(token)<=256:
        raise ValueError('Invalid handoff capability')
    if backend=='hub':
        return {'backend':'hub',**conversations.handoff_accept(source,target,handoff_id,token)}
    if backend!='project_index':raise ValueError('Unknown handoff backend')
    result=_run(project,['handoff-accept','--owner','chatgpt:'+target,
                         '--from-owner','chatgpt:'+source,
                         '--handoff-id',handoff_id],token)
    return {'backend':'project_index','can_continue':True,**result}


def cancel(conversations: Conversations, source: str, target: str, handoff_id: str,
           backend: str = 'hub') -> dict:
    project=_project(conversations,source,target)
    if not re.fullmatch('[a-f0-9]{32}',handoff_id):raise ValueError('Invalid handoff ID')
    if backend=='hub':
        return {'backend':'hub',**conversations.handoff_cancel(source,target,handoff_id)}
    if backend!='project_index':raise ValueError('Unknown handoff backend')
    return {'backend':'project_index',**_run(project,['handoff-cancel','--owner','chatgpt:'+source,
                                                      '--to-owner','chatgpt:'+target,'--handoff-id',handoff_id])}
