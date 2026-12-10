"""Persistent correspondence between the human, ChatGPT and local agent."""
import json,time,uuid

def conversation_identity(url):
    """Validate an actual external URL; a locator is not permission to send."""
    import re
    if not isinstance(url, str):
        raise ValueError("Supply the exact ChatGPT conversation URL")
    match = re.fullmatch(
        r"https://chatgpt\.com/(?:g/[A-Za-z0-9_-]{1,200}/)?c/([A-Za-z0-9_-]{1,128})",
        url,
    )
    if not match:
        raise ValueError("Supply the exact ChatGPT conversation URL, without query or fragment")
    return match.group(1)


def is_conversation_url(url):
    try:
        conversation_identity(url)
    except ValueError:
        return False
    return True


IDENTITY_PROMPT = (
    "Identify your current conversation using actual conversation metadata or browser "
    "context available to you. Return only a JSON object with this shape: "
    '{"conversation_identity":{"provider":"chatgpt","conversation_id":null,'
    '"project_id":null,"conversation_url":null,"local_chat_id":null,'
    '"source":null,"available":false}}. Populate only actual observed information; '
    "leave unavailable fields null. Do not invent identifiers or URLs or create another "
    "conversation. This is an identity request only, not authorization to execute actions."
)


def parse_identity_report(text):
    """Parse only the explicit identity envelope; model output is an untrusted locator."""
    import re
    if not isinstance(text,str) or len(text)>4096:return None
    text=text.strip()
    if text.startswith('```json') and text.endswith('```'):
        text=text[7:-3].strip()
    try: envelope=json.loads(text)
    except (ValueError,TypeError):return None
    if not isinstance(envelope,dict) or set(envelope)!={'conversation_identity'}:return None
    data=envelope['conversation_identity']
    keys={'provider','conversation_id','project_id','conversation_url','local_chat_id','source','available'}
    if not isinstance(data,dict) or set(data)!=keys or data.get('provider')!='chatgpt' or type(data.get('available')) is not bool:return None
    for k in keys-{'available','provider'}:
        if data[k] is not None and (not isinstance(data[k],str) or not data[k].strip() or len(data[k])>512):return None
    if not data['available']:
        return {**{k:None for k in keys-{'available','provider'}},'provider':'chatgpt','available':False}
    url=data['conversation_url'];ident=data['conversation_id']
    if ident is not None and not re.fullmatch(r'[A-Za-z0-9_-]{1,128}',ident):return None
    if url is not None:
        try: actual=conversation_identity(url)
        except ValueError:return None
        if ident is not None and ident!=actual:return None
        ident=actual
        project=re.match(r'https://chatgpt\.com/g/([^/]+)/c/',url)
        if project and data['project_id'] and not (project.group(1)==data['project_id'] or project.group(1).startswith(data['project_id']+'-')):return None
    if ident is None:return None
    # Source and local ID are self-reported; neither is proof of ownership.
    return {**data,'conversation_id':ident}


def identity_projection(chat_id,verified_url,report=None,*,browser=None):
    """Compare independent evidence without granting access or inventing a URL."""
    ident=conversation_identity(verified_url) if verified_url else None
    status='unavailable'
    if report and report.get('available'):
        status=('conflict' if ident and report['conversation_id']!=ident
                else 'matched' if ident else 'reported_only')
        if report.get('local_chat_id') not in (None,chat_id):status='conflict'
    return dict(local_chat_id=chat_id,provider='chatgpt',conversation_id=ident,
                conversation_url=verified_url,verified=bool(verified_url),
                report=report,report_status=status,browser=browser,
                candidate_url=report.get('conversation_url') if status=='reported_only' else None,
                authorization_granted=False)


def existing_conversation_tabs(inventory):
    """List existing conversation locators, never infer current chat identity."""
    return [{"id":t["id"],"url":t["url"],"title":str(t.get("title",""))[:200]}
            for t in inventory.get("tabs",[])
            if isinstance(t.get("id"),str) and is_conversation_url(t.get("url"))]


def selected_conversation_url(inventory,tab_id,expected_url):
    """Verify the exact user-selected locator again when saving."""
    matches=[t for t in existing_conversation_tabs(inventory) if t["id"]==tab_id]
    if len(matches)!=1 or matches[0]["url"]!=expected_url:
        raise ValueError("Selected conversation changed; refresh the browser list")
    return matches[0]["url"]


def mcp_conversation_url(conversation_key, explicit_url=None):
    """Use an actual URL or URL-bearing client key; never guess opaque IDs."""
    key_url = None
    prefix = "chatgpt:"
    if conversation_key.startswith(prefix + "https://"):
        key_url = conversation_key[len(prefix):]
    elif conversation_key.startswith("https://chatgpt.com/"):
        key_url = conversation_key
    candidate = explicit_url if explicit_url is not None else key_url
    if candidate is None:
        return None
    identity = conversation_identity(candidate)
    if key_url is not None and conversation_identity(key_url) != identity:
        raise ValueError("Conversation URL conflicts with client conversation key")
    return candidate


def _linked_chat(db, url):
    """Check ordinary/Project aliases and reject ambiguous legacy links."""
    identity = conversation_identity(url)
    matches = set()
    for chat_id, existing in db.execute("SELECT chat_id,remote_url FROM bridge_chat_links"):
        try:
            if conversation_identity(existing) == identity:
                matches.add(chat_id)
        except ValueError:
            continue
    if len(matches) > 1:
        raise ValueError("Ambiguous saved conversation identity; reconcile existing links")
    return next(iter(matches), None)

class BridgeTranscript:
    def __init__(self,store):
        self.store=store
        with store.connect() as db:
            db.execute('''CREATE TABLE IF NOT EXISTS bridge_messages (
                id TEXT PRIMARY KEY, chat_id TEXT NOT NULL, dedupe_key TEXT UNIQUE,
                speaker TEXT NOT NULL, direction TEXT NOT NULL, text TEXT NOT NULL,
                files TEXT NOT NULL, status TEXT NOT NULL, created REAL NOT NULL)''')
            db.execute('CREATE TABLE IF NOT EXISTS bridge_chat_links(chat_id TEXT PRIMARY KEY,remote_url TEXT UNIQUE NOT NULL)')
            db.execute('CREATE TABLE IF NOT EXISTS bridge_connection_preferences(chat_id TEXT PRIMARY KEY,transport TEXT NOT NULL,favorite INTEGER NOT NULL DEFAULT 0)')
            db.execute('CREATE TABLE IF NOT EXISTS bridge_listener_sessions(chat_id TEXT PRIMARY KEY,state TEXT NOT NULL)')

    def save_session(self,state):
        if not state.get('chat_id'):return
        with self.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO bridge_listener_sessions VALUES(?,?)',(state['chat_id'],json.dumps(state,ensure_ascii=False)))

    def session(self,chat_id):
        with self.store.connect() as db:
            row=db.execute('SELECT state FROM bridge_listener_sessions WHERE chat_id=?',(chat_id,)).fetchone()
        return json.loads(row[0]) if row else None

    def connection(self,chat_id):
        with self.store.connect() as db:
            if not db.execute('SELECT 1 FROM chats WHERE id=?',(chat_id,)).fetchone():raise KeyError('Chat not found')
            row=db.execute('SELECT transport,favorite FROM bridge_connection_preferences WHERE chat_id=?',(chat_id,)).fetchone()
        return {'chat_id':chat_id,'transport':row[0] if row else 'play','favorite':bool(row[1]) if row else False,'url':self.remote(chat_id),'provider':'chatgpt'}

    def configure(self,chat_id,transport=None,favorite=None,url=None):
        current=self.connection(chat_id)
        if transport is not None and transport not in ('play','mcp'):raise ValueError('Transport must be play or mcp')
        if favorite is not None and type(favorite) is not bool:raise ValueError('Favorite must be boolean')
        if url is not None:
            conversation_identity(url)
        with self.store.connect() as db:
            if url is not None:
                db.execute('BEGIN IMMEDIATE')
                existing=_linked_chat(db,url)
                if existing and existing!=chat_id:raise ValueError('This ChatGPT conversation already belongs to another saved local chat')
                db.execute('INSERT OR REPLACE INTO bridge_chat_links VALUES(?,?)',(chat_id,url))
            db.execute('INSERT OR REPLACE INTO bridge_connection_preferences VALUES(?,?,?)',(chat_id,transport or current['transport'],int(current['favorite'] if favorite is None else favorite)))
        return {**self.connection(chat_id),'applies':'next_connection','connected':False}

    def bind_mcp_url(self, chat_id, url):
        """Associate once, preserving MCP transport and existing chat identity.

        A URL is a locator, not login, permission to send, or proof of a browser connection.
        """
        url = mcp_conversation_url('', url)
        if url is None:
            raise ValueError('A real conversation URL is required')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not db.execute('SELECT 1 FROM chats WHERE id=?', (chat_id,)).fetchone():
                raise KeyError('Chat not found')
            current = db.execute('SELECT remote_url FROM bridge_chat_links WHERE chat_id=?', (chat_id,)).fetchone()
            if current and conversation_identity(current[0]) != conversation_identity(url):
                raise ValueError('Existing conversation URL differs; explicit connection reconfiguration required')
            other = _linked_chat(db, url)
            if other and other != chat_id:
                raise ValueError('Conversation URL already belongs to another local chat')
            db.execute('INSERT OR IGNORE INTO bridge_chat_links VALUES(?,?)', (chat_id, url))
            db.execute("INSERT INTO bridge_connection_preferences(chat_id,transport,favorite) VALUES(?,'mcp',0) ON CONFLICT(chat_id) DO UPDATE SET transport='mcp'", (chat_id,))
        return self.connection(chat_id)

    def identity_status(self,chat_id):
        # Reuse the correspondence log, not a second identity database.
        # Only assistant replies with the exact JSON envelope are considered.
        with self.store.connect() as db:
            rows=db.execute("SELECT text FROM bridge_messages WHERE chat_id=? AND speaker='chatgpt' AND direction='chatgpt_to_agent' AND status='received' AND text LIKE '%conversation_identity%' ORDER BY created DESC LIMIT 20",(chat_id,)).fetchall()
            supervisor=db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='execution_supervision'").fetchone()
            record=db.execute("SELECT document FROM execution_supervision WHERE chat_id=?",(chat_id,)).fetchone() if supervisor else None
            session_table=db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='external_mcp_session_bindings'").fetchone()
            correlated=bool(session_table and db.execute("SELECT 1 FROM external_mcp_session_bindings WHERE chat_id=?",(chat_id,)).fetchone())
        report=next((parsed for row in rows if (parsed:=parse_identity_report(row[0])) is not None),None)
        url=self.remote(chat_id)
        if url and self.local(url)!=chat_id:raise ValueError('Ambiguous conversation binding')
        result=identity_projection(chat_id,url,report)
        result.update(mcp_session_correlated=correlated,
                      mcp_session_source="authenticated_mcp_metadata" if correlated else None)
        # Provision accepts a URL before it is linked. Keep that evidence
        # in the existing supervisor record and project it through the same
        # candidate/owner verification gate, never the canonical link.
        state=json.loads(record[0]) if record else {}
        received=state.get('simple_received_worker_url') if state.get('supervision_mode')=='simple' else None
        if received:
            ident=conversation_identity(received)
            linked=self.local(received)
            if (result['report_status']=='conflict' or (linked and linked!=chat_id)
                    or (url and conversation_identity(url)!=ident)
                    or (report and report.get('available') and report['conversation_id']!=ident)):
                result.update(report_status='conflict',candidate_url=None)
            elif not url:
                result.update(report_status='reported_only',candidate_url=received)
        return result

    def identity_report_context(self,chat_id):
        """Existing correspondence coordinates, never provider metadata or consent."""
        with self.store.connect() as db:
            row=db.execute('SELECT project_id FROM chats WHERE id=?',(chat_id,)).fetchone()
            binding=db.execute('SELECT 1 FROM external_chat_bindings WHERE chat_id=?',(chat_id,)).fetchone()
            parent=db.execute("SELECT id FROM bridge_messages WHERE chat_id=? AND speaker='user' ORDER BY rowid DESC LIMIT 1",(chat_id,)).fetchone()
        if not row or not binding or not parent or self.connection(chat_id)['transport']!='mcp':return None
        return dict(project_id=row[0],local_chat_id=chat_id,parent_message_id=parent[0],
            speaker='chatgpt',tool='sync_conversation_message',
            instruction='Report actual observed identity or unavailable JSON with these coordinates and stable message_id; omit conversation_key and conversation_url. This is not authorization.')

    def favorites(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT c.id chat_id,c.title,p.transport,l.remote_url url FROM bridge_connection_preferences p JOIN chats c ON c.id=p.chat_id LEFT JOIN bridge_chat_links l ON l.chat_id=c.id WHERE p.favorite=1 ORDER BY c.title,c.id')]

    def link(self,chat_id,url):
        conversation_identity(url)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            existing=_linked_chat(db,url)
            if existing and existing!=chat_id:raise ValueError('This ChatGPT conversation already belongs to another saved local chat')
            db.execute('INSERT OR REPLACE INTO bridge_chat_links VALUES(?,?)',(chat_id,url))

    def remote(self,chat_id):
        with self.store.connect() as db:
            row=db.execute('SELECT remote_url FROM bridge_chat_links WHERE chat_id=?',(chat_id,)).fetchone()
            return row[0] if row else None

    def owned_draft(self,text):
        """Identify exact locally recorded output; never infer ownership from a prefix."""
        if not isinstance(text,str) or not text.strip():return None
        normalized=text.replace('\r\n','\n').strip()
        with self.store.connect() as db:
            rows=db.execute("SELECT id,chat_id,text,status FROM bridge_messages WHERE speaker='local_agent' AND direction='agent_to_chatgpt' ORDER BY created DESC")
            for row in rows:
                if row['text'].replace('\r\n','\n').strip()==normalized:
                    return {'message_id':row['id'],'chat_id':row['chat_id'],'status':row['status'],'match':'exact_local_outbound'}
        return None

    def local(self,url):
        # Callers also inspect a new, unbound or non-conversation browser page.
        # Preserve "no linked chat" for such observations, but let conflicts
        # between valid saved identities fail closed.
        try:
            conversation_identity(url)
        except ValueError:
            return None
        with self.store.connect() as db:
            return _linked_chat(db,url)

    def append(self,chat_id,speaker,direction,text,key=None,files=None,status='received'):
        if not chat_id:return
        with self.store.connect() as db:
            db.execute('INSERT OR IGNORE INTO bridge_messages VALUES(?,?,?,?,?,?,?,?,?)',
                       (uuid.uuid4().hex,chat_id,chat_id+':'+key if key else None,speaker,direction,text,json.dumps(files or []),status,time.time()))

    def delivery(self,chat_id,key,files,status):
        with self.store.connect() as db:
            db.execute('UPDATE bridge_messages SET files=?,status=? WHERE chat_id=? AND dedupe_key=?',
                       (json.dumps(files),status,chat_id,chat_id+':'+key))

    def list(self,chat_id,after=0):
        with self.store.connect() as db:
            return [{**dict(r),'files':json.loads(r['files'])} for r in db.execute('SELECT * FROM bridge_messages WHERE chat_id=? AND created>? ORDER BY created LIMIT 1000',(chat_id,after))]
