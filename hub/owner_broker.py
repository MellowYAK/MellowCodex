"""Client for the separately installed protected Windows owner service."""
from pathlib import Path
import json
import hashlib
import subprocess
from .owner_policy import Snapshot, Override, Tier
CLIENT = Path(r'C:\ProgramData\MellowOwnerBroker\bin\MellowOwnerClient.exe')

# Explicit reviewed old and candidate binaries during the owner-controlled transition.
# Keep the old pin for rollback; never accept an arbitrary local hash.
REVIEWED_CLIENT_SHA256 = frozenset({
    # Owner-upgraded QR enrollment build; prior reviewed hashes remain for rollback.
    '8a75e8e92af8600d5ebd508d02d0ba64bc25bc67b2842be7043c460230013c78',
    # Exact compiled candidate; owner-controlled installation and enrollment still required.
    'fcc6912e57179bc4054acfb182421fedf027d949117dea927a601aaf9202af7a',
    '5d303edd6e749e1d025cf9f2ab844c19652d69f83ef1986c1f82ab2f4c55e7e2',
    '95729ef0baffea9c47294c81c14e80e3a5b0478f91673e9ba1bb13aa27495fa3',
    'dee10482f9c1069935f5a5c297c6712e5bdc184e15309a4aea247ae236cb8944',
})


def _call(request=None, chat_id=''):
    if not CLIENT.is_file():
        return {'ok':False,'error':'Protected owner service is not installed'}
    try:
        if hashlib.sha256(CLIENT.read_bytes()).hexdigest() not in REVIEWED_CLIENT_SHA256:
            return {'ok':False,'error':'Owner client hash differs from reviewed build'}
        args=[str(CLIENT),'request'] if request is not None else [str(CLIENT),'status','--chat',chat_id]
        result=subprocess.run(args,input=json.dumps(request,sort_keys=True,ensure_ascii=True)+'\n' if request is not None else None,
            capture_output=True,text=True,timeout=5,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        data=json.loads(result.stdout)
        if result.returncode or data.get('server_identity_verified') is not True:
            return {'ok':False,'error':'Owner service identity verification failed'}
        return data
    except (OSError,ValueError,subprocess.TimeoutExpired) as exc:
        return {'ok':False,'error':type(exc).__name__}

def owner_status(chat_id=''):
    data=_call(chat_id=chat_id)
    return {**data,'installed':bool(data.get('ok') and data.get('server_identity_verified')),
            'owner_identity_verified':False,
            'owner_grants_enabled':bool(data.get('ok') and data.get('server_identity_verified')),
            'owner_presence_note':'Authenticated service is not proof of a new owner approval.'}

def owner_snapshot(chat_id=''):
    data=_call(chat_id=chat_id)
    if not data.get('ok') or not data.get('server_identity_verified'):
        return Snapshot()
    try:
        overrides={key:Override(Tier(value['tier']),int(value['revision']),value.get('expires_at'))
                   for key,value in data.get('overrides',{}).items()}
        identity=data['install_identity']
        if not isinstance(identity,str) or not identity: return Snapshot()
        return Snapshot(policy_revision=int(data['policy_revision']),default=Tier(data['default']),
                        overrides=overrides,broker_verified=True,
                        broker_install_identity=identity,broker_key_id=identity)
    except (KeyError,TypeError,ValueError):
        return Snapshot()

def authorize_action(request):
    data=_call(request=request)
    if not data.get('ok') or data.get('server_identity_verified') is not True:
        return {'allowed':False,'reason':'owner_broker_unavailable'}
    return data

def feedback_consent_match(chat_id, expected_url, fingerprint):
    """Read-only pairing diagnostic, never permission to dispatch."""
    from .bridge_transcript import is_conversation_url
    import re
    if (not isinstance(chat_id,str) or not re.fullmatch('[a-f0-9]{32}',chat_id)
            or not is_conversation_url(expected_url) or not isinstance(fingerprint,str)
            or not re.fullmatch('[a-f0-9]{64}',fingerprint)):
        return {'broker_verified':False,'consent_matches':False,'dispatch_authorized':False}
    data=_call(request=dict(command='feedback_consent_match',chat_id=chat_id,
                            target_url=expected_url,connector_fingerprint=fingerprint,
                            scope='status_advisory'))
    verified=(isinstance(data,dict) and data.get('ok') is True
              and data.get('server_identity_verified') is True
              and type(data.get('consent_matches')) is bool
              and data.get('dispatch_authorized') is False)
    return {'broker_verified':verified,
            'consent_matches':verified and data['consent_matches'],
            'dispatch_authorized':False}
