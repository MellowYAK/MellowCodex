import json
from pathlib import Path
import pytest
from hub.guardian.control_plane import stage,activate,sha,read,install,version_only_pyproject_change

def test_pyproject_version_only_does_not_require_new_environment():
    old=b'[project]\nversion = "0.29.1"\ndependencies = ["fastapi==1"]\n'
    bumped=b'[project]\nversion = "0.30.0"\ndependencies = ["fastapi==1"]\n'
    changed=b'[project]\nversion = "0.30.0"\ndependencies = ["fastapi==2"]\n'
    assert version_only_pyproject_change(old,bumped)
    assert not version_only_pyproject_change(old,changed)

def test_stage_accepts_version_bump_but_requires_dependency_lock(tmp_path):
    old=b'[project]\nversion="0.29.1"\ndependencies=["fastapi==1"]\n'
    bumped=b'[project]\nversion="0.30.0"\ndependencies=["fastapi==1"]\n'
    changed=b'[project]\nversion="0.30.0"\ndependencies=["fastapi==2"]\n'
    live=tmp_path/'live';source=tmp_path/'source';root=tmp_path/'root'
    for folder in (live,source,root): folder.mkdir()
    (live/'pyproject.toml').write_bytes(old)
    (source/'pyproject.toml').write_bytes(bumped)
    prepared=stage(root,live,source,{'pyproject.toml':sha(bumped)},{'verified':True})
    assert prepared['state']=='PREPARED'
    assert 'version' in read(root/'control-plane-updates'/prepared['id'])['kinds']
    (source/'pyproject.toml').write_bytes(changed)
    with pytest.raises(ValueError,match='Candidate dependency lock missing'):
        stage(root,live,source,{'pyproject.toml':sha(changed)},{'verified':True})

def test_dependency_change_prepares_separate_environment_and_blocks_unowned_activation(tmp_path,monkeypatch):
    import hub.guardian.control_plane as updater
    root=tmp_path/'root';live=tmp_path/'live';source=tmp_path/'source'
    for folder in (root,live,source):folder.mkdir()
    (live/'requirements.lock.txt').write_text('fastapi==1\n')
    (source/'requirements.lock.txt').write_text('fastapi==2\n')
    def fake_prepare(root,job,lock):
        (job/'environment.lock.txt').write_bytes(lock)
        python=job/'environment'/'Scripts'/'python.exe'
        python.parent.mkdir(parents=True)
        python.write_bytes(b'prepared interpreter')
        return {'python':str(python),'python_sha256':sha(python.read_bytes()),'lock_sha256':sha(lock)}
    monkeypatch.setattr(updater,'prepare_environment',fake_prepare)
    release=stage(root,live,source,{'requirements.lock.txt':sha((source/'requirements.lock.txt').read_bytes())},{'verified':True})
    job=root/'control-plane-updates'/release['id']
    assert read(job)['environment']['lock_sha256']==sha((source/'requirements.lock.txt').read_bytes())
    driver=FakeServices()
    with pytest.raises(ValueError,match='owner hub_python handover'):activate(job,driver)
    assert driver.stops==0
    monkeypatch.setattr(updater,'owner_environment_selected',lambda manifest:True)
    assert activate(job,driver)['state']=='ACTIVE_VERIFIED'
    assert driver.started_python==read(job)['environment']['python']

def test_detached_release_can_replace_its_own_control_plane_and_restore(tmp_path):
    root=tmp_path/'root';live=tmp_path/'live';source=tmp_path/'source'
    for folder in (root,live/'hub'/'guardian',source/'hub'/'guardian'): folder.mkdir(parents=True,exist_ok=True)
    path='hub/guardian/control_plane.py'
    (live/path).write_text('VERSION=1\n')
    (source/path).write_text('VERSION=2\n')
    prepared=stage(root,live,source,{path:sha((source/path).read_bytes())},{'verified':True})
    journal=root/'control-plane-updates'/prepared['id']
    assert (journal/'supervisor.py').is_file()
    assert activate(journal,FakeServices())['state']=='ACTIVE_VERIFIED'
    assert (live/path).read_text()=='VERSION=2\n'
    (source/path).write_text('VERSION=3\n')
    failed=stage(root,live,source,{path:sha((source/path).read_bytes())},{'verified':True})
    assert activate(root/'control-plane-updates'/failed['id'],FakeServices((False,True)))['state']=='ROLLED_BACK'
    assert (live/path).read_text()=='VERSION=2\n'

class FakeServices:
    def __init__(self,health=(True,)):self.health=iter(health);self.stops=0;self.starts=0;self.started_python=None
    def idle(self):pass
    def stop(self):self.stops+=1
    def start(self,python=None):self.starts+=1;self.started_python=python
    def healthy(self):return next(self.health)

def prepared(tmp_path):
    root=tmp_path/'state';root.mkdir()
    live=tmp_path/'live';live.mkdir();(live/'app.py').write_text('version=1\n')
    source=tmp_path/'source';source.mkdir();(source/'app.py').write_text('version=2\n')
    files={'app.py':sha((source/'app.py').read_bytes())}
    result=stage(root,live,source,files,{'verified':True})
    return root/'control-plane-updates'/result['id'],live

def test_success_preserves_journal_and_is_idempotent(tmp_path):
    job,live=prepared(tmp_path);driver=FakeServices()
    assert activate(job,driver)['state']=='ACTIVE_VERIFIED'
    assert (live/'app.py').read_text()=='version=2\n'
    assert activate(job,driver)['state']=='ACTIVE_VERIFIED'
    assert driver.starts==1 and driver.stops==1

def test_bad_health_restores_original(tmp_path):
    job,live=prepared(tmp_path);driver=FakeServices((False,True))
    assert activate(job,driver)['state']=='ROLLED_BACK'
    assert (live/'app.py').read_text()=='version=1\n'
    assert driver.starts==2

def test_changed_live_file_prevents_stop(tmp_path):
    job,live=prepared(tmp_path);(live/'app.py').write_text('user_change=1\n')
    driver=FakeServices()
    with pytest.raises(ValueError,match='Live source changed'):activate(job,driver)
    assert driver.stops==0

def test_recover_interrupted_install(tmp_path):
    job,live=prepared(tmp_path);install(job,read(job))
    (job/'status.json').write_text(json.dumps({'state':'INSTALLING'}))
    assert activate(job,FakeServices(),recover=True)['state']=='ROLLED_BACK'
    assert (live/'app.py').read_text()=='version=1\n'

def test_invalid_python_never_staged(tmp_path):
    root=tmp_path/'root';root.mkdir();live=tmp_path/'live';live.mkdir();source=tmp_path/'source';source.mkdir()
    (source/'app.py').write_text("x='broken\n")
    with pytest.raises(SyntaxError):stage(root,live,source,{'app.py':sha((source/'app.py').read_bytes())},{'verified':True})
    assert not (root/'control-plane-updates').exists()

def test_backup_tampering_detected(tmp_path):
    job,live=prepared(tmp_path);(job/'old'/'app.py').write_text('tampered')
    with pytest.raises(ValueError,match='backup/content'):activate(job,FakeServices())
    assert (live/'app.py').read_text()=='version=1\n'


def test_active_work_prevents_shutdown(tmp_path):
    job,live=prepared(tmp_path)
    driver=FakeServices()
    def busy():raise ValueError('Active tasks')
    driver.idle=busy
    with pytest.raises(ValueError,match='Active tasks'):activate(job,driver)
    assert driver.stops==0 and (live/'app.py').read_text()=='version=1\n'

def test_task_admission_preserves_task_during_update(tmp_path,monkeypatch):
    import hub.engine as module
    from hub.store import Store
    store=Store(tmp_path/'tasks.db')
    task=store.create('Keep my work',str(tmp_path),'code','gate-task')
    monkeypatch.setattr(module,'STATE',tmp_path)
    (tmp_path/'control-plane-admission.json').write_text('{"update_id":"pending"}')
    engine=module.Engine(store)
    engine.enqueue(task['id'])
    assert store.get(task['id'])['state']=='paused'
    assert store.get(task['id'])['goal']=='Keep my work'
    assert not engine.jobs
