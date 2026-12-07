"""Persistent advisory preferences, never execution authority."""
import json
import re
from copy import deepcopy
from .feedback import sanitize
from ..store import Conflict
from ..bridge_transcript import BridgeTranscript, _linked_chat, conversation_identity

DEFAULT_FOCUS = dict(repeated_reads=True, repeated_tests=False, scope_review=True, documentation=True)
BUILTINS = {
    'default': ('Default', {}, 'standard', ''),
    'loops': ('Loop prevention', dict(repeated_reads=True, repeated_tests=True, scope_review=False, documentation=False), 'minimal', 'Focus on repeated work without new evidence; avoid extra optional tests.'),
    'implementation': ('Implementation first', dict(repeated_reads=True, repeated_tests=True), 'minimal', 'Prioritize implementation, integration and delivery; distinguish required checks from optional tests.'),
    'quality': ('Quality review', dict(scope_review=True, documentation=True), 'quality', 'Review existing requirements and evidence without expanding the objective.'),
    'efficiency': ('Execution efficiency', dict(repeated_reads=True, repeated_tests=True), 'minimal', 'Flag repeated evidence collection and identical verification of an unchanged candidate revision.'),
}

def template_id(value):
    if not isinstance(value,str) or not re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,63}',value):
        raise ValueError('Use a lowercase template ID, 1-64 characters')
    return value

def clean_guidance(value):
    if not isinstance(value,str) or len(value)>900:
        raise ValueError('Guidance must be text up to 900 characters')
    return sanitize(value)

def clean_focus(value):
    if not isinstance(value,dict) or set(value)-set(DEFAULT_FOCUS) or any(type(v) is not bool for v in value.values()):
        raise ValueError('Invalid advisory focus')
    return dict(value)

def clean_emphasis(value):
    if value is not None and value not in ('minimal','standard','quality'):
        raise ValueError('Invalid verification emphasis')
    return value

def default_profile():
    return dict(templates=[],focus=dict(DEFAULT_FOCUS),verification_emphasis='standard',guidance=[],advisory_only=True)

class ProfileStore:
    def __init__(self,store): self.store=store
    def ensure(self):
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS execution_supervision_profiles (id TEXT PRIMARY KEY, revision INTEGER NOT NULL, document TEXT NOT NULL)')
    def list(self):
        self.ensure()
        with self.store.connect() as db:
            rows=db.execute('SELECT * FROM execution_supervision_profiles ORDER BY id').fetchall()
        return [dict(id=k,revision=1,builtin=True,name=n,focus=deepcopy(f),verification_emphasis=e,guidance=g) for k,(n,f,e,g) in BUILTINS.items()]+[dict(json.loads(r['document']),id=r['id'],revision=r['revision'],builtin=False) for r in rows]
    def save(self,template_id_value,expected_revision,name,guidance='',focus=None,verification_emphasis=None,user_confirmed=False):
        if user_confirmed is not True: raise ValueError('Explicit human template save required')
        key=template_id(template_id_value)
        if key in BUILTINS: raise Conflict('Built-in template is immutable')
        if type(expected_revision) is not int or expected_revision<0: raise ValueError('Invalid expected revision')
        if not isinstance(name,str) or not name.strip() or len(name)>100: raise ValueError('Invalid template name')
        doc=dict(name=sanitize(name.strip()),guidance=clean_guidance(guidance),focus=clean_focus({} if focus is None else focus),verification_emphasis=clean_emphasis(verification_emphasis))
        self.ensure()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row=db.execute('SELECT revision FROM execution_supervision_profiles WHERE id=?',(key,)).fetchone()
            if (row['revision'] if row else 0)!=expected_revision: raise Conflict('Template revision changed')
            revision=expected_revision+1
            db.execute('INSERT INTO execution_supervision_profiles VALUES(?,?,?) ON CONFLICT(id) DO UPDATE SET revision=excluded.revision,document=excluded.document',(key,revision,json.dumps(doc,ensure_ascii=False)))
        return dict(doc,id=key,revision=revision,builtin=False)
    def delete(self,template_id_value,expected_revision,user_confirmed=False):
        if user_confirmed is not True: raise ValueError('Explicit human template deletion required')
        key=template_id(template_id_value)
        if key in BUILTINS: raise Conflict('Built-in template is immutable')
        self.ensure()
        with self.store.connect() as db:
            if db.execute('DELETE FROM execution_supervision_profiles WHERE id=? AND revision=?',(key,expected_revision)).rowcount!=1: raise Conflict('Template revision changed or missing')
        return dict(id=key,deleted=True,existing_supervisors_unchanged=True)
    def compile(self,template_ids=None,guidance='',focus=None,verification_emphasis=None):
        ids=[] if template_ids is None else template_ids
        if not isinstance(ids,list) or len(ids)>6: raise ValueError('Select up to six templates')
        ids=[template_id(i) for i in ids]
        if len(set(ids))!=len(ids): raise ValueError('Duplicate template selection')
        available={t['id']:t for t in self.list()} if ids else {}
        profile=default_profile()
        for key in ids:
            if key not in available: raise ValueError('Unknown template: '+key)
            t=available[key]
            profile['templates'].append(dict(id=key,revision=t['revision'],name=t['name']))
            profile['focus'].update(t['focus'])
            if t['verification_emphasis']: profile['verification_emphasis']=t['verification_emphasis']
            if t['guidance']: profile['guidance'].append(t['guidance'])
        profile['focus'].update(clean_focus({} if focus is None else focus))
        emphasis=clean_emphasis(verification_emphasis)
        if emphasis: profile['verification_emphasis']=emphasis
        extra=clean_guidance(guidance)
        if extra: profile['guidance'].append(extra)
        return profile

def resolve_target(store,expected_url):
    conversation_identity(expected_url)
    log=BridgeTranscript(store)
    with store.connect() as db: chat_id=_linked_chat(db,expected_url)
    if not chat_id: raise ValueError('Conversation not linked; use the normal user-initiated MCP connection')
    return dict(chat_id=chat_id,url=log.remote(chat_id),linked=True,dispatch_authorized=False)

def repeated_candidate_tests(actions):
    seen={}
    for a in actions[-20:]:
        args=a.get('args') or {}; result=a.get('result') or {}
        if a.get('tool')!='candidate_test' or a.get('state')!='complete' or not isinstance(result,dict) or result.get('error') or result.get('verified') is not True: continue
        if not isinstance(args.get('candidate_id'),str) or type(args.get('revision')) is not int or not isinstance(args.get('tests'),list) or not args['tests']: continue
        key=json.dumps([args['candidate_id'],args['revision'],args['tests']],sort_keys=True)
        seen.setdefault(key,[]).append(a['id'])
    duplicates=[ids for ids in seen.values() if len(ids)>1]
    return dict(action_ids=duplicates[-1],reason='Identical successful tests on one recorded candidate revision; assess whether another run is needed.') if duplicates else None
