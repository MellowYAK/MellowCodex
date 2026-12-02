"""Atomic, audited SelfDevelop task and first guidance creation."""
import json
import uuid

from ..store import Conflict, now
from .guidance import Guidance


def _required_action(state, *, normal_direct=False):
    if normal_direct:
        return {
            'failed': 'Read get_task and get_action_log; resolve or cancel_task only if appropriate',
            'waiting_review': 'Read get_action_log, then task_review using the exact task ID and current revision if evidence passes',
            'waiting_user': 'Inspect the existing task and resolve its reported failure; do not replay',
            'queued': 'Poll get_task or wait_task; cancel_task only if obsolete and authorized',
            'running': 'Poll get_task or wait_task; do not submit another task',
            'verifying': 'Poll get_task until verification ends',
            'waiting_desktop': 'Inspect the existing desktop action and its recorded state',
            'paused': 'Inspect the pause and any uncertain action before deciding how to proceed',
        }.get(state, 'Read get_task and get_action_log before deciding how to proceed')
    return {
        'failed': 'selfdevelop_close_failed with the current revision after inspecting evidence',
        'waiting_review': 'selfdevelop_review with the current revision',
        'waiting_user': 'inspect and correct the existing task',
        'queued': 'wait for execution, or stop_task if obsolete',
        'running': 'wait or use stop_task and verify termination',
        'verifying': 'wait for verification',
        'waiting_desktop': 'complete or safely cancel pending desktop action',
        'paused': 'inspect pause and reconcile or cancel safely',
    }.get(state, 'inspect and reconcile existing task before resubmitting')


def _blocker_error(row, reason=None, *, normal_direct=False, pending_action_id=None):
    data = {
        'code': 'normal_direct_blocked' if normal_direct else 'selfdevelop_blocked',
        'chat_mode': 'normal' if normal_direct else 'selfdevelop',
        'blocking_task_id': row['id'],
        'state': row['state'],
        'revision': row['revision'],
        'reason': reason or ('Prior normal task is not terminal' if normal_direct else 'Prior SelfDevelop task is not terminal'),
        'required_action': _required_action(row['state'], normal_direct=normal_direct),
        'automatic_replay_permitted': False,
    }
    if pending_action_id is not None:
        data['pending_action_id'] = pending_action_id
        data['required_action'] = ('Read get_task and get_action_log; wait until the executor has ended, '
                                   'then reconcile_task_action only with an actual observation; never replay')
    return Conflict(json.dumps(data, ensure_ascii=False, sort_keys=True))


def submit_atomic_step(store, chat_id, request_id, instruction, allowed_tools,
                       required_tools=None, required_sources=None, evidence_only=False,
                       exact_patch=None, context_read=None, *, direct_arguments=None, normal_direct=False, direct_tool="run_shell", direct_mode="code"):
    # No task row is created until all guidance is validated.
    if not allowed_tools:
        raise ValueError('Director must provide explicit allowed tools')
    guidance = Guidance(store)
    guide = guidance.validate_request(request_id, instruction, required_tools,
                                      required_sources, allowed_tools, evidence_only,
                                      exact_patch, context_read)
    if not guide['allowed_tools']:
        raise ValueError('Director must provide nonempty validated tool scope')
    idem = 'chat:' + chat_id + ':' + request_id
    task_id = None
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        chat = db.execute('''
            SELECT c.id,c.project_id,p.path AS workspace FROM chats c
            JOIN projects p ON p.id=c.project_id WHERE c.id=?''',
            (chat_id,)).fetchone()
        session = db.execute('SELECT chat_id FROM selfdevelop_sessions WHERE chat_id=?',
                             (chat_id,)).fetchone()
        if not chat or (not session and not normal_direct):
            raise Conflict('Chat/session not found')
        if normal_direct:
            mode = db.execute('SELECT mode FROM selfdevelop_chat_modes WHERE chat_id=?',(chat_id,)).fetchone()
            if (mode and mode['mode']!='normal') or (not mode and session):
                raise Conflict('Use SelfDevelop exact command in an active SelfDevelop chat')
            if direct_arguments is None or guide['allowed_tools']!=[direct_tool] or direct_mode not in ('code','desktop'):
                raise ValueError('Normal direct execution requires exact single-tool scope')
        old = db.execute('SELECT * FROM tasks WHERE idem=?', (idem,)).fetchone()
        if old:
            task_id = old['id']
            owner = db.execute('SELECT 1 FROM chat_tasks WHERE task_id=? AND chat_id=?',
                               (task_id, chat_id)).fetchone()
            saved = db.execute('SELECT * FROM development_guidance WHERE task_id=? AND request_id=?',
                               (task_id, request_id)).fetchone()
            if old['goal'] != instruction or old['mode'] != direct_mode or not owner:
                raise Conflict('Request identity belongs to a different task')
            if not saved:
                raise _blocker_error(old, 'Existing task lacks committed initial guidance; inspect and cancel/reconcile; never replay', normal_direct=normal_direct)
            same = (saved['text'] == instruction and
                    json.loads(saved['required_tools']) == guide['required_tools'] and
                    json.loads(saved['required_sources']) == guide['required_sources'] and
                    json.loads(saved['allowed_tools']) == guide['allowed_tools'] and
                    bool(saved['evidence_only']) == guide['evidence_only'] and
                    json.loads(saved['exact_patch']) == guide['exact_patch'] and
                    json.loads(saved['context_read']) == guide['context_read'])
            if not same:
                raise Conflict('Guidance request identity reused with different content')
            if direct_arguments is not None:
                exact=db.execute("SELECT data FROM events WHERE task_id=? AND kind='director_exact_command' ORDER BY seq LIMIT 1",(task_id,)).fetchone()
                if not exact or (json.loads(exact['data']).get('arguments')!=direct_arguments or json.loads(exact['data']).get('tool','run_shell')!=direct_tool):
                    raise Conflict('Exact command identity reused or incomplete; inspect before retry')
        else:
            # CAS preflight is held under the same write lock as task/guidance commit.
            blocker = db.execute('''
                SELECT t.id,t.state,t.revision FROM chat_tasks c
                JOIN tasks t ON t.id=c.task_id
                WHERE c.chat_id=? AND t.state NOT IN ('done','cancelled')
                ORDER BY c.position DESC LIMIT 1''', (chat_id,)).fetchone()
            pending = db.execute('''
                SELECT t.id,t.state,t.revision,a.id AS action_id FROM chat_tasks c
                JOIN tasks t ON t.id=c.task_id JOIN actions a ON a.task_id=t.id
                WHERE c.chat_id=? AND a.state='pending' LIMIT 1''',
                (chat_id,)).fetchone()
            if pending:
                raise _blocker_error(pending, 'Uncertain action must be reconciled with owner consent; no automatic replay',
                                     normal_direct=normal_direct, pending_action_id=pending['action_id'])
            if blocker:
                raise _blocker_error(blocker, normal_direct=normal_direct)

            context = []
            note = db.execute('SELECT notes FROM project_notes WHERE project_id=?',
                              (chat['project_id'],)).fetchone()
            if note and note[0]:
                context.append({'role': 'user', 'content': 'User-saved project instructions: ' + note[0]})
            recent = [dict(r) for r in db.execute('''
                SELECT t.id,t.goal,t.result,t.state FROM chat_tasks c
                JOIN tasks t ON t.id=c.task_id WHERE c.chat_id=?
                ORDER BY c.position DESC LIMIT 12''', (chat_id,))][::-1]
            for task in recent:
                context.extend([
                    {'role': 'user', 'content': task['goal']},
                    {'role': 'assistant', 'content':
                     'Historical assistant report (not verified current state; may contain errors). '
                     'Use the original request and recorded evidence. ' +
                     json.dumps({'source_task_id': task['id'], 'state': task['state'],
                                 'reported_text': task['result'] or None}, ensure_ascii=False)},
                ])
                for event in db.execute("SELECT data FROM events WHERE task_id=? AND kind='attachments'",
                                        (task['id'],)):
                    context.append({'role':'user','content':'Previously attached files (data): ' + event['data']})
            context.append({'role': 'user', 'content': instruction})
            task_id = uuid.uuid4().hex
            stamp = now()
            db.execute('''
                INSERT INTO tasks(id,idem,revision,state,created,updated,goal,workspace,mode,messages)
                VALUES(?,?,2,'queued',?,?,?,?,?,?)''',
                (task_id,idem,stamp,stamp,instruction,chat['workspace'],direct_mode,
                 json.dumps(context,ensure_ascii=False)))
            db.execute('INSERT INTO events(task_id,revision,kind,data,at) VALUES(?,1,?,?,?)',
                       (task_id,'created',json.dumps({'goal':instruction,'workspace':chat['workspace'],'mode':direct_mode,'request_identity':idem,'route':'mcp_direct' if normal_direct else 'selfdevelop','required_tools':guide['required_tools']},ensure_ascii=False),stamp))
            db.execute('INSERT INTO events(task_id,revision,kind,data,at) VALUES(?,2,?,?,?)',
                       (task_id,'state','{}',stamp))
            pos = db.execute('SELECT COALESCE(MAX(position),-1)+1 FROM chat_tasks WHERE chat_id=?',
                             (chat_id,)).fetchone()[0]
            db.execute('INSERT INTO chat_tasks VALUES(?,?,?)', (chat_id,task_id,pos))
            if pos == 0:
                db.execute('UPDATE chats SET title=? WHERE id=?',(instruction[:70],chat_id))
            db.execute('''
                INSERT INTO development_guidance(
                    task_id,revision,request_id,text,epoch,created,required_tools,
                    required_sources,allowed_tools,evidence_only,exact_patch,context_read
                ) VALUES(?,1,?,?,'',?,?,?,?,?,?,?)''',
                (task_id,request_id,instruction,stamp,
                 json.dumps(guide['required_tools']),json.dumps(guide['required_sources']),
                 json.dumps(guide['allowed_tools']),int(guide['evidence_only']),
                 json.dumps(guide['exact_patch']),json.dumps(guide['context_read'])))
            db.execute('INSERT INTO events(task_id,revision,kind,data,at) VALUES(?,2,?,?,?)',
                       (task_id,'guidance_received',
                        json.dumps({'guidance_revision':1,'request_id':request_id,'consumer_epoch':''}),stamp))
            db.execute('INSERT INTO events(task_id,revision,kind,data,at) VALUES(?,2,?,?,?)',
                       (task_id,'selfdevelop_atomic_create',
                        json.dumps({'request_id':request_id,'guidance_revision':1}),stamp))
            if direct_arguments is not None:
                db.execute('INSERT INTO events(task_id,revision,kind,data,at) VALUES(?,2,?,?,?)',
                           (task_id,'director_exact_command',json.dumps({'arguments':direct_arguments,'tool':direct_tool,'request_id':request_id,'route':'mcp_direct' if normal_direct else 'selfdevelop','model_inference':False}),stamp))
    return store.get(task_id)
