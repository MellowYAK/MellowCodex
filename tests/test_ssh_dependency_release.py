"""Release acceptance for changed Python dependencies and owner handover fencing."""
import asyncio
from pathlib import Path
import pytest

def test_dependency_release_uses_pinned_candidate_environment():
    from hub.development.runner import run_pytest
    root=Path(__file__).resolve().parents[1]
    tests=[p.relative_to(root).as_posix() for p in sorted((root/'tests').glob('test_ssh_*.py'))
           if p.name!=Path(__file__).name]
    result=asyncio.run(run_pytest(root,tests,120,dependency_lock='requirements.lock.txt'))
    assert result['exit_code']==0,result['output']
    assert not result['timed_out']
    assert '31 passed' in result['output'],result['output']

def test_owner_handover_rejected_before_admission_gate(tmp_path,monkeypatch):
    from hub.guardian import control_plane_jobs as jobs
    updater=jobs.ControlPlaneJobs(tmp_path)
    update_id='a'*32
    updater.path(update_id).mkdir()
    monkeypatch.setattr(jobs,'read',lambda path:{'environment':{'python':'prepared'}})
    monkeypatch.setattr(updater,'status',lambda identifier:{'state':'PREPARED'})
    monkeypatch.setattr(jobs,'owner_environment_selected',lambda manifest:False)
    with pytest.raises(ValueError,match='owner hub_python handover'):
        updater.submit(update_id,'test-owner-preflight')
    assert not (tmp_path/'state'/'control-plane-admission.json').exists()
    assert not (updater.path(update_id)/'launch.json').exists()
