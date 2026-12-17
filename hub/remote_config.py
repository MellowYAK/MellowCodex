"""Optional remote gateway configuration; credentials stay outside the repository."""
import json
import os
import re
import tempfile
from urllib.parse import urlsplit
from .config import STATE

HOME=STATE/'mcp'
CONFIG=STATE/'relay.json'
DIRECT=STATE/'mcp-public-origin.json'

def load():
    try:return json.loads(CONFIG.read_text(encoding='utf-8'))
    except FileNotFoundError:return {'enabled':False}

GATEWAY_PORT=8897
RELAY_PORT=18897

def public_origin():
    try:
        saved=json.loads(DIRECT.read_text(encoding='utf-8'))
        if isinstance(saved,dict) and isinstance(saved.get('origin'),str):return saved['origin'] or f'http://127.0.0.1:{GATEWAY_PORT}'
    except (OSError,ValueError):pass
    legacy=load()
    return legacy.get('public_url','').rstrip('/') if legacy.get('enabled') else f'http://127.0.0.1:{GATEWAY_PORT}'

def save_public_origin(value):
    value=value.strip() if isinstance(value,str) else ''
    if value:
        u=urlsplit(value)
        if (u.scheme!='https' or not u.hostname or u.username or u.password
                or u.path not in ('','/') or u.query or u.fragment or not re.fullmatch(r'[A-Za-z0-9.-]+',u.hostname)):
            raise ValueError('Enter an HTTPS origin without path, credentials, query or fragment')
        value=value.rstrip('/')
    STATE.mkdir(parents=True,exist_ok=True)
    name=None
    try:
        with tempfile.NamedTemporaryFile('w',encoding='utf-8',dir=STATE,prefix='mcp-origin-',suffix='.tmp',delete=False) as f:
            name=f.name
            json.dump({'origin':value},f)
            f.flush();os.fsync(f.fileno())
        os.replace(name,DIRECT)
    finally:
        if name and os.path.exists(name):os.unlink(name)
    return {'public_origin':value,'restart_required':True,'local_url':f'http://127.0.0.1:{GATEWAY_PORT}/mcp'}

PUBLIC=public_origin()
