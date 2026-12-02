import json,os
from pathlib import Path
import pytest
from hub.project_storage import task_folder,child_env

def fixture(tmp_path):
    root=tmp_path/'legacy';root.mkdir()
    state=tmp_path/'state';state.mkdir()
    project=tmp_path/'project';project.mkdir()
    other=tmp_path/'other';other.mkdir()
    (state/'project-artifact-roots.json').write_text(json.dumps({'version':1,'workspaces':[str(project)]}))
    return root,state,project,other

@pytest.mark.skipif(os.name!='nt',reason='NTFS junction')
def test_routed_folder_and_alias(tmp_path):
    root,state,project,other=fixture(tmp_path)
    task={'id':'a'*32,'workspace':str(project)}
    p=task_folder(task,root,state)
    assert p==project/'mcp-artifacts'/task['id']
    (p/'test.txt').write_text('ok')
    assert (root/task['id']).is_junction()
    assert (root/task['id']/'test.txt').read_text()=='ok'
    assert task_folder(task,root,state)==p
    env=child_env(task,state)
    for k in ('TEMP','TMP','HF_HOME','TORCH_HOME','CUDA_CACHE_PATH','UV_CACHE_DIR','SQLITE_TMPDIR'):
        assert Path(env[k]).is_dir() and Path(env[k]).is_relative_to(project)

def test_other_project_unchanged(tmp_path):
    root,state,project,other=fixture(tmp_path)
    task={'id':'b'*32,'workspace':str(other)}
    assert task_folder(task,root,state)==root/task['id']
    assert child_env(task,state) is None

def test_legacy_existing_directory_not_overwritten(tmp_path):
    root,state,project,other=fixture(tmp_path)
    task={'id':'c'*32,'workspace':str(project)}
    old=root/task['id'];old.mkdir();(old/'old.txt').write_text('keep')
    with pytest.raises(ValueError,match='verified migration'):task_folder(task,root,state)
    assert (old/'old.txt').read_text()=='keep'

def test_invalid_task_identity(tmp_path):
    root,state,project,other=fixture(tmp_path)
    with pytest.raises(ValueError):task_folder({'id':'../bad','workspace':str(project)},root,state)
