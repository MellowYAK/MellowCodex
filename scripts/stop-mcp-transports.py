"""Stop only installed MCP transports, preserving Hub, desktop and inference."""
import argparse
import json
import subprocess
from pathlib import Path

import psutil

parser=argparse.ArgumentParser()
parser.add_argument('--service',choices=('mcp','all','hub','gateway','guard','guard_gateway','relay','ollama'),default='mcp')
parser.add_argument('--confirm-tasks',action='store_true')
parser.add_argument('--restart-pair',action='store_true',help='MCP restart also drains its dependent Hub')
args=parser.parse_args()
service=args.service
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from hub.service_health import preflight,quiesce,active_tasks,hub_venv_interpreters,verified_venv_launcher
if args.restart_pair and service!='mcp':raise ValueError('Restart-pair flag is only for MCP restart')
pair=service in ('hub','gateway','all') or args.restart_pair
preflight('Restart' if args.restart_pair else 'Stop',service,args.confirm_tasks)
if pair:
    from hub.service_health import api,PORT
    code,_=api('http://127.0.0.1:'+str(PORT)+'/')
    if code==200:quiesce()
    elif active_tasks() is None or active_tasks():raise RuntimeError('Hub unavailable with active/unknown tasks; no service stopped')

home = Path('C:/ProgramData/MellowGuard')
cfg = json.loads((home / 'current.json').read_text(encoding='utf-8-sig'))
release = home / 'releases' / cfg['release_id']
if release.resolve().parent != (home / 'releases').resolve():
    raise RuntimeError('Invalid release path')
# Use the signed relay ownership implementation and installed environment loader.
ps = f'''
$ErrorActionPreference='Stop'
Import-Module Microsoft.PowerShell.Utility -ErrorAction Stop
. '{release}/scripts/common.ps1'
$c=(Read-GuardRelease '{home}').config
$env:MELLOW_GUARD_HOME='{home}'
$env:MELLOW_GUARD_AUTH_FILE=$c.auth_file
Set-GuardRelayEnvironment -Config $c
Set-Location '{release}'
$state=(& '{release}/venv/Scripts/python.exe' -m mellow_guard.relay status | Out-String) | ConvertFrom-Json
if($LASTEXITCODE -ne 0) {{ throw 'Guard relay status unavailable; ownership not verified' }}
if($state.state -in @('stopped','disabled')) {{ $state | ConvertTo-Json -Compress; exit 0 }}
if($state.state -ne 'running' -or !$state.owned) {{ throw 'Guard relay ownership conflict; refusing stop' }}
& '{release}/venv/Scripts/python.exe' -m mellow_guard.relay stop
exit $LASTEXITCODE
'''
if service in ('mcp','all','guard','guard_gateway','relay'):
    result = subprocess.run(['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-Command', ps], capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError('Guard relay ownership check refused: '+(result.stdout+' '+result.stderr)[-500:])
    state = json.loads(result.stdout)
    if state['state'] not in ('stopped', 'disabled'):
        raise RuntimeError('Relay ownership conflict; nothing else stopped')

def stop_tree(root, argv, expected_source):
    children = [p for p in root.children(recursive=True) if p.name().lower() != 'conhost.exe']
    # A venv launcher has one exact direct child from its own pyvenv.cfg.
    # Refuse descendants belonging to another service or a different command.
    if children and (len(children) != 1 or not verified_venv_launcher(
        root, Path(expected_source).resolve(), {Path(root.exe()).resolve()},
        hub_venv_interpreters(Path(root.exe()).resolve()), children[0].pid)):
        raise RuntimeError('Unexpected child; refusing stop')
    for process in reversed(children):
        process.terminate()
    root.terminate()
    _, alive = psutil.wait_procs(children + [root], timeout=10)
    if alive:
        raise RuntimeError('Transport did not stop')

python = Path(cfg['hub_python']).resolve()
allowed = [
    ['-m','uvicorn','hub.mcp_gateway:app','--host','127.0.0.1','--port',str(cfg['gateway_port']),'--no-access-log'],
    ['-m','hub.mcp_gateway'],
]
for proc in (psutil.process_iter(['exe','cmdline']) if service in ('mcp','all','gateway','hub') else []):
    try:
        if proc.info['exe'] and Path(proc.info['exe']).resolve() == python and proc.info['cmdline'][1:] in allowed:
            stop_tree(proc, proc.info['cmdline'], cfg['hub_source'])
    except psutil.NoSuchProcess:
        pass
if pair or service=='ollama':
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
    from hub.service_health import active_tasks
    tasks=active_tasks()
    if tasks is None or tasks:raise RuntimeError('Active tasks or unknown task state; stop refused')
    targets={'hub':[['-m','uvicorn','hub.app:app','--host','127.0.0.1','--port',str(cfg['hub_port']),'--no-access-log'],['-m','hub.app']], 'ollama':[['serve']]}
    # The existing independent update supervisor uses this exact Hub bind form.
    targets['hub'].append(['-m','uvicorn','hub.app:app','--host','0.0.0.0','--port',str(cfg['hub_port']),'--no-access-log'])
    for key in (('hub','ollama') if service=='all' else ('hub',) if pair else (service,)):
        expected=python if key=='hub' else Path(cfg['hub_root'])/'tools/ollama/ollama.exe'
        for proc in psutil.process_iter(['exe','cmdline','cwd']):
            try:
                if proc.info['exe'] and Path(proc.info['exe']).resolve()==expected.resolve() and proc.info['cmdline'][1:] in targets[key]:
                    if key=='hub' and not any(Path(x.cwd()).resolve()==Path(cfg['hub_source']).resolve() and x.cmdline()[1:]==proc.info['cmdline'][1:] for x in [proc]+proc.children()):raise RuntimeError('Hub working directory ownership mismatch')
                    stop_tree(proc,proc.info['cmdline'], cfg['hub_source'] if key=='hub' else cfg['hub_root'])
            except psutil.NoSuchProcess:pass
def stop_guard_receipt(path, module, release):
    if not path.exists():return
    receipt_bytes = path.read_bytes()
    rec = json.loads(receipt_bytes.decode('utf-8-sig'))
    try:proc = psutil.Process(rec['pid'])
    except psutil.NoSuchProcess:
        raise RuntimeError('Stale Guard receipt; owner handover reconciliation required')
    expected_time = (int(rec['started_utc_ticks']) / 10000000) - 62135596800
    if abs(proc.create_time() - expected_time) > .05:
        raise RuntimeError('Guard receipt PID changed; owner handover reconciliation required')
    if Path(proc.exe()).resolve() != Path(rec['executable']).resolve() or proc.cmdline()[1:] != ['-m',module]:
        raise RuntimeError('Guard receipt mismatch')
    stop_tree(proc, proc.cmdline(), release)
    if psutil.pid_exists(rec['pid']) or any(
        conn.status == psutil.CONN_LISTEN and conn.laddr and conn.laddr.port == int(rec['port'])
        for conn in psutil.net_connections(kind='tcp')):
        raise RuntimeError('Guard transport stop unverified; ownership receipt retained')
    if path.read_bytes() != receipt_bytes:
        raise RuntimeError('Guard ownership receipt changed during stop')
    path.unlink()
for filename, module in [('gateway-process.json','mellow_guard.gateway'),('process.json','mellow_guard.mcp_server')]:
    if service not in ('mcp','all','guard') and not (service=='guard_gateway' and filename=='gateway-process.json'):continue
    stop_guard_receipt(home / 'state' / filename, module, release)
print('Requested owned services stopped; protected OwnerBroker is preserved')
