import ast
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from hub.service_health import hub_venv_interpreters, verified_venv_launcher


def stop_tree():
    source = Path(__file__).resolve().parents[1] / 'scripts/stop-mcp-transports.py'
    tree = ast.parse(source.read_text(encoding='utf-8'))
    function = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'stop_tree')
    scope = {'Path': Path, 'psutil': SimpleNamespace(wait_procs=lambda processes, timeout: (processes, [])),
             'hub_venv_interpreters': hub_venv_interpreters,
             'verified_venv_launcher': verified_venv_launcher}
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(source), 'exec'), scope)
    return scope['stop_tree']


def process(pid, exe, cwd, argv, parent=None):
    obj = SimpleNamespace(pid=pid, exe=lambda: str(exe), cwd=lambda: str(cwd),
                          cmdline=lambda: argv, ppid=lambda: parent,
                          name=lambda: 'python.exe', terminate=Mock())
    obj.children = lambda recursive=False: []
    return obj


def test_stop_accepts_exact_venv_child_and_rejects_foreign_descendant(tmp_path):
    launcher = tmp_path / 'venv/Scripts/python.exe'
    launcher.parent.mkdir(parents=True)
    base = tmp_path / 'base/python.exe'
    (tmp_path / 'venv/pyvenv.cfg').write_text(f'home = {base.parent}\n')
    source = tmp_path / 'source'
    argv = ['python.exe', '-m', 'mellow_guard.mcp_server']
    root = process(1, launcher, source, argv)
    child = process(2, base, source, argv, parent=1)
    root.children = lambda recursive=False: [child]
    stop_tree()(root, argv, source)
    root.terminate.assert_called_once()
    child.terminate.assert_called_once()
    foreign = process(3, tmp_path / 'foreign.exe', source, argv, parent=2)
    root.children = lambda recursive=False: [child, foreign] if recursive else [child]
    with pytest.raises(RuntimeError, match='Unexpected child'):
        stop_tree()(root, argv, source)
    foreign.terminate.assert_not_called()


def test_guard_receipt_removed_only_after_pid_and_port_are_gone(tmp_path):
    source = Path(__file__).resolve().parents[1] / 'scripts/stop-mcp-transports.py'
    tree = ast.parse(source.read_text(encoding='utf-8'))
    function = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'stop_guard_receipt')
    release = tmp_path / 'release'
    executable = release / 'venv/Scripts/python.exe'
    path = tmp_path / 'process.json'
    path.write_text(json.dumps({'pid': 17, 'started_utc_ticks': 621355968000000000,
                                'executable': str(executable), 'port': 8898}))
    proc = process(17, executable, release, ['python.exe', '-m', 'mellow_guard.mcp_server'])
    proc.create_time = lambda: 0
    stopped = Mock()
    runtime = SimpleNamespace(Process=lambda _: proc, NoSuchProcess=RuntimeError,
                              pid_exists=lambda _: False, net_connections=lambda kind: [],
                              CONN_LISTEN='LISTEN')
    scope = {'Path': Path, 'json': json, 'psutil': runtime, 'stop_tree': stopped}
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(source), 'exec'), scope)
    scope['stop_guard_receipt'](path, 'mellow_guard.mcp_server', release)
    stopped.assert_called_once()
    assert not path.exists()
    path.write_text(json.dumps({'pid': 17, 'started_utc_ticks': 621355968000000000,
                                'executable': str(executable), 'port': 8898}))
    runtime.net_connections = lambda kind: [SimpleNamespace(status='LISTEN', laddr=SimpleNamespace(port=8898))]
    with pytest.raises(RuntimeError, match='receipt retained'):
        scope['stop_guard_receipt'](path, 'mellow_guard.mcp_server', release)
    assert path.exists()
