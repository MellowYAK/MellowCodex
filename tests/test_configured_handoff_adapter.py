"""Verify explicit server approval against a real persistent index protocol."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from hub import task_handoff
from hub.conversations import Conversations
from hub.store import Conflict, Store


INDEX_SOURCE = Path('D:/MellowYak/tools/project_index')


@pytest.mark.skipif(not (INDEX_SOURCE/'yak_index_cli.py').is_file(),
                    reason='Compatible real task index source unavailable')
def test_configured_index_rejects_unapproved_code_and_stale_handoff(tmp_path, monkeypatch):
    project = tmp_path/'external'; project.mkdir(); (project/'.git').mkdir()
    scripts = project/'tools'/'project_index'; scripts.mkdir(parents=True)
    for name in ('yak_index.py', 'yak_active.py', 'yak_index_cli.py'):
        shutil.copy2(INDEX_SOURCE/name, scripts/name)
    script = scripts/'yak_index_cli.py'
    def cli(*args):
        result = subprocess.run([sys.executable, str(script), 'task', *args],
                                cwd=project, capture_output=True, text=True, timeout=20)
        return result.returncode, json.loads(result.stdout)
    store = Store(tmp_path/'hub.sqlite3')
    chats = Conversations(store)
    pid = chats.project(project)['id']
    a, b, c = [chats.create(pid)['id'] for _ in range(3)]
    owner = lambda chat: 'chatgpt:'+chat
    status, claim = cli('claim','--owner',owner(a),'--summary','persistent handoff',
                        '--paths','src/owned.py')
    assert status == 0
    tid = claim['task_id']
    state = tmp_path/'server-state'; state.mkdir()
    monkeypatch.setattr(task_handoff, 'STATE', state)
    monkeypatch.delitem(task_handoff._ADAPTERS, 'configured_index', raising=False)
    def prepare(source, target):
        return task_handoff.prepare(chats, source, target, [tid], backend='configured_index')
    def accept(source, target, handoff):
        return task_handoff.accept(chats, source, target, handoff['handoff_id'],
                                   handoff['token'], backend='configured_index')
    with pytest.raises(Conflict, match='No ownership adapter registered'):
        prepare(a,b)
    files = {p.relative_to(project).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
             for p in scripts.glob('*.py')}
    config = {'version':1, 'backends':{'configured_index':[
        {'root':str(project),'script':script.relative_to(project).as_posix(),'files':files}]}}
    (state/'ownership-adapters.json').write_text(json.dumps(config),encoding='utf-8')
    original = script.read_bytes()
    script.write_bytes(original+b'\n# unapproved change\n')
    with pytest.raises(Conflict, match='source changed'):
        prepare(a,b)
    script.write_bytes(original)
    first = prepare(a,b)
    wrong = dict(first, token='incorrect-token-not-a-capability')
    with pytest.raises(Conflict, match='HANDOFF_UNAUTHORIZED'):
        accept(a,b,wrong)
    assert accept(a,b,first)['can_continue']
    assert accept(a,b,first)['idempotent']
    second = prepare(b,c)
    assert accept(b,c,second)['can_continue']
    with pytest.raises(Conflict, match='Destination task ownership not verified'):
        accept(a,b,first)
    # Read the persisted index again, not an in-memory mock.
    adapter = task_handoff._adapter('configured_index',project)
    owners, claims = adapter.ownership_snapshot(project,[tid])
    assert owners == {tid:owner(c)}
    assert claims == {(tid,'src/owned.py'):owner(c)}
    status, rejected = cli('update','--owner',owner(a),'--id',tid,
                           '--expected-revision','1','--status','DONE','--note','stale')
    assert status == 5 and rejected['error'] == 'OWNER_MISMATCH'
    status, updated = cli('update','--owner',owner(c),'--id',tid,
                          '--expected-revision','3','--status','DONE','--note','continued')
    assert status == 0 and updated['revision'] == 4
    status, events = cli('events','--id',tid)
    assert status == 0
    assert sum(event['action']=='HANDOFF_ACCEPTED' for event in events['events']) == 2
