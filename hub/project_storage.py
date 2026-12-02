"""Explicit per-project native artifact storage; historical task paths remain valid."""
import json
import os
from pathlib import Path
import re
import subprocess
from .config import ARTIFACTS, STATE

def workspace_for(task,state=STATE):
    policy=Path(state)/'project-artifact-roots.json'
    if not policy.is_file():return None
    data=json.loads(policy.read_text(encoding='utf-8-sig'))
    if data.get('version')!=1 or not isinstance(data.get('workspaces'),list):
        raise ValueError('Invalid project artifact storage policy')
    raw=task.get('workspace')
    if not raw:return None
    workspace=Path(raw).resolve()
    return workspace if any(workspace==Path(p).resolve() for p in data['workspaces']) else None

def contained_dir(workspace,relative):
    path=workspace/relative
    if not path.resolve().is_relative_to(workspace):
        raise ValueError('Project storage points outside its workspace')
    path.mkdir(parents=True,exist_ok=True)
    if not path.resolve().is_relative_to(workspace):
        raise ValueError('Project storage changed')
    return path.resolve()

def task_folder(task,root=ARTIFACTS,state=STATE):
    root=Path(root)
    workspace=workspace_for(task,state)
    ident=task['id']
    alias=root/ident
    if workspace is None:
        alias.mkdir(parents=True,exist_ok=True)
        return alias
    if not re.fullmatch('[0-9a-f]{32}',ident):
        raise ValueError('Invalid task artifact identity')
    target=contained_dir(workspace,Path('mcp-artifacts')/ident)
    if alias.is_junction():
        if alias.resolve()!=target:raise ValueError('Task artifact junction has unexpected destination')
    elif alias.exists() or alias.is_symlink():
        raise ValueError('Existing legacy artifact directory requires verified migration before resuming')
    else:
        if os.name!='nt':raise OSError('NTFS junction required for project artifact compatibility')
        for path in (alias,target):
            if any(ch in str(path) for ch in '%!&|<>^"\r\n'):
                raise ValueError('Unsafe junction path')
        subprocess.run(['cmd.exe','/d','/c','mklink','/J',str(alias),str(target)],
                       check=True,capture_output=True)
        if not alias.is_junction() or alias.resolve()!=target:
            raise OSError('Artifact junction verification failed')
    return target

def child_env(task,state=STATE):
    workspace=workspace_for(task,state)
    if workspace is None:return None
    ident=task['id']
    if not re.fullmatch('[0-9a-f]{32}',ident):
        raise ValueError('Invalid task identity')
    cache=Path('cache')
    tmp=cache/'mcp-runtime'/ident
    paths={'TEMP':tmp,'TMP':tmp,'TMPDIR':tmp,'SQLITE_TMPDIR':tmp,
           'HF_HOME':cache/'hf','HF_HUB_CACHE':cache/'hf'/'hub',
           'HUGGINGFACE_HUB_CACHE':cache/'hf'/'hub','TORCH_HOME':cache/'torch',
           'XDG_CACHE_HOME':cache/'xdg','PIP_CACHE_DIR':cache/'pip',
           'CUDA_CACHE_PATH':cache/'cuda','MPLCONFIGDIR':cache/'matplotlib',
           'NUMBA_CACHE_DIR':cache/'numba','UV_CACHE_DIR':cache/'uv'}
    env=os.environ.copy()
    env.update({k:str(contained_dir(workspace,p)) for k,p in paths.items()})
    env['PYTHONDONTWRITEBYTECODE']='1'
    return env
