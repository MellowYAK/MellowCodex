"""Exercise the real MellowYak index protocol in an isolated source fixture."""
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from hub.conversations import Conversations
from hub.store import Conflict, Store
from hub import task_handoff
from hub.task_handoff import prepare, accept


YAK_INDEX=Path('D:/MellowYak/tools/project_index')


@pytest.mark.skipif(not (YAK_INDEX/'yak_index_cli.py').is_file(),reason='MellowYak source is not installed')
def test_project_index_transfer_preserves_file_claim_and_fences_old_owner(tmp_path, monkeypatch):
    project=tmp_path/'yak';project.mkdir();(project/'.git').mkdir()
    scripts=project/'tools'/'project_index';scripts.mkdir(parents=True)
    for name in ('yak_index.py','yak_active.py','yak_index_cli.py'):
        shutil.copy2(YAK_INDEX/name,scripts/name)
    script=scripts/'yak_index_cli.py'
    def cli(*args,token=None):
        p=subprocess.run([__import__('sys').executable,str(script),'task',*args],
                         cwd=project,text=True,capture_output=True,
                         input=token+'\n' if token else None,timeout=20)
        return p.returncode,json.loads(p.stdout)
    store=Store(tmp_path/'hub.sqlite3');chats=Conversations(store)
    pid=chats.project(project)['id'];source=chats.create(pid)['id'];target=chats.create(pid)['id']
    old='chatgpt:'+source;new='chatgpt:'+target
    code,claimed=cli('claim','--owner',old,'--summary','handoff fixture','--paths','src/shared.py')
    assert code==0
    tid=claimed['task_id']
    state=tmp_path/'owner-state';state.mkdir()
    monkeypatch.setattr(task_handoff,'STATE',state)
    monkeypatch.delitem(task_handoff._ADAPTERS,'project_index',raising=False)
    with pytest.raises(Conflict,match='No ownership adapter registered'):
        prepare(chats,source,target,[tid],backend='project_index')
    hashes={p.relative_to(project).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in scripts.glob('*.py')}
    (state/'ownership-adapters.json').write_text(json.dumps({'version':1,'backends':{
        'project_index':[{'root':str(project),'script':script.relative_to(project).as_posix(),
                          'files':hashes}]} }),encoding='utf-8')
    prepared=prepare(chats,source,target,[tid],backend='project_index')
    assert prepared['task_ids']==[tid]
    with pytest.raises(Conflict,match='HANDOFF_UNAUTHORIZED'):
        accept(chats,source,target,prepared['handoff_id'],'wrong-token-with-enough-length',backend='project_index')
    moved=accept(chats,source,target,prepared['handoff_id'],prepared['token'],backend='project_index')
    assert moved['can_continue'] and moved['task_ids']==[tid]
    owners,claims=task_handoff._adapter('project_index',project).ownership_snapshot(project,[tid])
    assert owners=={tid:new} and claims=={(tid,'src/shared.py'):new}
    assert accept(chats,source,target,prepared['handoff_id'],prepared['token'],backend='project_index')['idempotent']
    code,rejected=cli('update','--owner',old,'--id',tid,'--expected-revision','1','--status','DONE','--note','stale')
    assert code==5 and rejected['error']=='OWNER_MISMATCH'
    code,updated=cli('update','--owner',new,'--id',tid,'--expected-revision','2','--status','DONE','--note','continued')
    assert code==0 and updated['revision']==3
    code,events=cli('events','--id',tid)
    assert code==0
    assert {'TASK_CLAIMED','HANDOFF_PREPARED','HANDOFF_ACCEPTED','TASK_DONE'} <= {e['action'] for e in events['events']}
