"""Separate OAuth store with PKCE (MCP SDK) and local-owner approval."""
import hashlib,json,re,secrets,sqlite3,time
from urllib.parse import urlsplit
from mcp.server.auth.provider import AuthorizationCode,RefreshToken,AccessToken,TokenError,AuthorizeError,RegistrationError,construct_redirect_uri
from mcp.shared.auth import OAuthClientInformationFull,OAuthToken
from .remote_config import HOME,PUBLIC
SCOPE='agent'
def digest(value):return hashlib.sha256(value.encode()).hexdigest()
class db:
    def __enter__(self):
        HOME.mkdir(parents=True,exist_ok=True)
        self.conn=sqlite3.connect(HOME/'oauth.sqlite',timeout=20)
        self.conn.execute('CREATE TABLE IF NOT EXISTS records(kind TEXT,id TEXT,data TEXT,expires REAL,PRIMARY KEY(kind,id))')
        return self.conn
    def __exit__(self,kind,value,trace):
        try:
            if kind:self.conn.rollback()
            else:self.conn.commit()
        finally:self.conn.close()
def put(conn,kind,key,data,expires=0):
    conn.execute('INSERT OR REPLACE INTO records VALUES(?,?,?,?)',(kind,key,json.dumps(data),expires))
def get(conn,kind,key):
    row=conn.execute('SELECT data FROM records WHERE kind=? AND id=? AND (expires=0 OR expires>?)',(kind,key,time.time())).fetchone()
    return json.loads(row[0]) if row else None
def consume(conn,kind,key):
    value=get(conn,kind,key)
    if not value:raise TokenError('invalid_grant')
    conn.execute('DELETE FROM records WHERE kind=? AND id=?',(kind,key));return value
def issue(conn,client,subject):
    grant=get(conn,'grant',subject)
    if not isinstance(grant,dict) or grant.get('client_id')!=client:
        raise TokenError('invalid_grant')
    access=secrets.token_urlsafe(36);refresh=secrets.token_urlsafe(48);now=time.time()
    data=dict(client_id=client,subject=subject,scopes=[SCOPE],resource=PUBLIC+'/mcp',expires_at=int(now+3600))
    put(conn,'access',digest(access),data,now+3600)
    put(conn,'refresh',digest(refresh),{**data,'expires_at':int(now+2592000)},now+2592000)
    return OAuthToken(access_token=access,token_type='Bearer',expires_in=3600,refresh_token=refresh,scope=SCOPE)
def active_access_record(conn,token):
    """Resolve a live OAuth grant. A connector identity is NOT owner consent."""
    if not isinstance(token,str) or not token:
        return None
    data=get(conn,'access',digest(token))
    if not isinstance(data,dict):
        return None
    subject=data.get('subject')
    client=data.get('client_id')
    if not isinstance(subject,str) or not subject or not isinstance(client,str) or not client:
        return None
    grant=get(conn,'grant',subject)
    if (not isinstance(grant,dict) or grant.get('client_id')!=client
            or data.get('resource')!=PUBLIC+'/mcp' or data.get('scopes')!=[SCOPE]
            or type(data.get('expires_at')) is not int or data['expires_at']<=time.time()):
        return None
    return data

def authenticated_grant_identity(access):
    """Revalidate SDK-authenticated context against its current stored grant.

    For identity binding only. Never grants owner authority or dispatch rights.
    Do not accept token/subject values from tool arguments.
    """
    if access is None:
        return None
    with db() as c:
        data=active_access_record(c,access.token)
    if (not data or data['subject']!=access.subject
            or data['client_id']!=access.client_id
            or data['scopes']!=access.scopes or data['resource']!=str(access.resource)):
        return None
    return {'subject':data['subject'],'client_id':data['client_id']}

def authenticated_connector_fingerprint(access):
    """Stable, non-secret pairing identifier; never an authorization credential."""
    identity=authenticated_grant_identity(access)
    if identity is None:
        return None
    canonical=json.dumps(
        ['mellow-feedback-connector-v1', PUBLIC+'/mcp', SCOPE,
         identity['client_id'], identity['subject']],
        ensure_ascii=True,separators=(',',':'))
    return digest(canonical)

def active_connector_fingerprints():
    """Candidate identities for a local delivery; owner approval is still required."""
    now=time.time()
    fingerprints=set()
    with db() as c:
        for (raw,) in c.execute("SELECT data FROM records WHERE kind='access' AND expires>?",(now,)):
            try:
                data=json.loads(raw)
                subject,client=data['subject'],data['client_id']
                grant=get(c,'grant',subject)
                if (not isinstance(grant,dict) or grant.get('client_id')!=client
                        or data.get('resource')!=PUBLIC+'/mcp' or data.get('scopes')!=[SCOPE]
                        or type(data.get('expires_at')) is not int or data['expires_at']<=now):
                    continue
                canonical=json.dumps(['mellow-feedback-connector-v1',PUBLIC+'/mcp',SCOPE,client,subject],
                                     ensure_ascii=True,separators=(',',':'))
                fingerprints.add(digest(canonical))
            except (KeyError,TypeError,ValueError):
                continue
    return sorted(fingerprints)



class Provider:
    async def get_client(self,client_id):
        with db() as c:data=get(c,'client',client_id)
        return OAuthClientInformationFull(**data) if data else None
    async def register_client(self,client_info):
        if not client_info.redirect_uris:raise RegistrationError('invalid_redirect_uri')
        for uri in client_info.redirect_uris:
            u=urlsplit(str(uri))
            try:port=u.port
            except ValueError:raise RegistrationError('invalid_redirect_uri')
            loopback=u.hostname in ('127.0.0.1','[::1]','::1','localhost')
            if (not u.hostname or u.username or u.password or u.fragment
                    or (u.scheme!='https' and not (loopback and u.scheme=='http'))
                    or (u.scheme=='https' and port not in (None,443))):
                raise RegistrationError('invalid_redirect_uri')
        with db() as c:
            if c.execute("SELECT count(*) FROM records WHERE kind='client'").fetchone()[0]>=100:raise RegistrationError('invalid_client_metadata')
            put(c,'client',client_info.client_id,client_info.model_dump(mode='json'))
    async def authorize(self,client,params):
        if params.resource not in (None,PUBLIC+'/mcp') or params.scopes not in (None,[],[SCOPE]):raise AuthorizeError('invalid_scope')
        ticket=secrets.token_urlsafe(32)
        with db() as c:
            c.execute('DELETE FROM records WHERE expires>0 AND expires<?',(time.time(),))
            if c.execute("SELECT count(*) FROM records WHERE kind='request'").fetchone()[0]>=100:raise AuthorizeError('temporarily_unavailable')
            pairing=secrets.token_hex(6).upper()
            while any(json.loads(row[0]).get('pairing')==pairing for row in c.execute("SELECT data FROM records WHERE kind='request' AND expires>?",(time.time(),))):
                pairing=secrets.token_hex(6).upper()
            put(c,'request',digest(ticket),dict(client_id=client.client_id,client_name=client.client_name,pairing=pairing,params=params.model_dump(mode='json')),time.time()+600)
        return PUBLIC+'/consent?ticket='+ticket
    async def load_authorization_code(self,client,authorization_code):
        with db() as c:data=get(c,'code',digest(authorization_code))
        return AuthorizationCode(code=authorization_code,**data) if data else None
    async def exchange_authorization_code(self,client,authorization_code):
        with db() as c:
            c.execute('BEGIN IMMEDIATE');data=consume(c,'code',digest(authorization_code.code))
            if data['client_id']!=client.client_id:raise TokenError('invalid_grant')
            return issue(c,client.client_id,data['subject'])
    async def load_refresh_token(self,client,refresh_token):
        with db() as c:data=get(c,'refresh',digest(refresh_token))
        return RefreshToken(token=refresh_token,**data) if data else None
    async def exchange_refresh_token(self,client,refresh_token,scopes):
        with db() as c:
            c.execute('BEGIN IMMEDIATE');data=consume(c,'refresh',digest(refresh_token.token))
            if data['client_id']!=client.client_id or scopes!=[SCOPE]:raise TokenError('invalid_grant')
            return issue(c,client.client_id,data['subject'])
    async def load_access_token(self,token):
        with db() as c:
            data=active_access_record(c,token)
        return AccessToken(token=token,**data) if data else None
    async def revoke_token(self,token):
        with db() as c:c.execute("DELETE FROM records WHERE kind='grant' AND id=?",(token.subject,))
provider=Provider()
def pending():
    with db() as c:
        return [dict(id=key,client_name=data.get('client_name'),
                     redirect_uri=data.get('params',{}).get('redirect_uri'),expires_at=expires)
                for key,raw,expires in c.execute("SELECT id,data,expires FROM records WHERE kind='request' AND expires>?",(time.time(),))
                for data in [json.loads(raw)]]
def approve_pairing(code,allow):
    """Approve only the exact short-lived browser pairing code on the local Hub."""
    if not isinstance(code,str) or not re.fullmatch(r'[0-9A-Fa-f]{12}',code):
        raise TokenError('invalid_request')
    with db() as c:
        rows=c.execute("SELECT id,data FROM records WHERE kind='request' AND expires>?",(time.time(),)).fetchall()
    match=next((key for key,raw in rows if secrets.compare_digest(json.loads(raw).get('pairing',''),code.upper())),None)
    if match is None:raise TokenError('invalid_grant')
    approve(match,allow)
def approve(key,allow):
    with db() as c:
        c.execute('BEGIN IMMEDIATE');data=consume(c,'request',key);p=data['params']
        if allow:
            subject=secrets.token_hex(16);code=secrets.token_urlsafe(36)
            put(c,'grant',subject,dict(client_id=data['client_id']),time.time()+2592000)
            put(c,'code',digest(code),dict(client_id=data['client_id'],subject=subject,scopes=[SCOPE],resource=PUBLIC+'/mcp',expires_at=time.time()+120,code_challenge=p['code_challenge'],redirect_uri=p['redirect_uri'],redirect_uri_provided_explicitly=p['redirect_uri_provided_explicitly']),time.time()+120)
            url=construct_redirect_uri(p['redirect_uri'],code=code,state=p.get('state'))
        else:url=construct_redirect_uri(p['redirect_uri'],error='access_denied',state=p.get('state'))
        put(c,'approved',key,dict(url=url),time.time()+120)
