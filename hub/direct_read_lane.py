"""Bounded direct file observation while the ordinary executor is occupied.

This lane is deliberately not a general read-only shell classifier.
All normal tool scope, owner policy, workspace and audit checks still apply.
"""
import asyncio
import json

from .config import STATE
from .store import Conflict
from .development.commands import command_actions, command_receipt
from .delegation import Delegation

READS = frozenset(('read_file', 'list_files'))


def eligible(store, task_id):
    task = store.get(task_id)
    event = store.latest_event(task_id, 'director_exact_command')
    if task['mode'] != 'desktop' or not event:
        return False
    data = event['data']
    args = data.get('arguments')
    return (data.get('route') == 'mcp_direct' and data.get('model_inference') is False
            and data.get('tool') in READS and isinstance(args, dict)
            and not args.get('ref'))


async def run_read(engine, task_id):
    store = engine.store
    task = store.get(task_id)
    if task['state'] != 'queued':
        return
    if (STATE/'control-plane-admission.json').exists():
        store.update(task_id, expected=task['revision'], state='paused',
                     result='Control-plane update in progress; task preserved for explicit resume.')
        return
    if not eligible(store, task_id):
        store.update(task_id, expected=task['revision'], state='paused',
                     result='Direct read authorization changed; refresh task scope.')
        return
    try:
        Delegation(store).guard(task_id)
        task = store.update(task_id, expected=task['revision'], state='running')
    except Conflict as exc:
        current = store.get(task_id)
        if current['state'] == 'queued':
            store.update(task_id, expected=current['revision'], state='paused', result=str(exc))
        return
    event, actions = command_actions(store, task_id)
    name, args = event['data']['tool'], event['data']['arguments']
    try:
        if not actions:
            aid = store.begin_action(task_id, name, args)
            store.event(task_id, 'tool_start', {'action_id':aid,'name':name,'args':args,
                                               'execution_lane':'direct_read'})
            try:
                result = await engine.runner.execute(task, name, args, action_id=aid)
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                result = {'error':str(exc) or type(exc).__name__, 'exception_type':type(exc).__name__}
            store.end_action(aid, result)
            store.event(task_id, 'tool_result', {'action_id':aid,'name':name,'result':result})
        # A pre-existing pending action is never replayed.
        if store.get(task_id)['state'] != 'running':
            return
        receipt = command_receipt(store, task_id)
        if receipt['execution_succeeded']:
            store.event(task_id, 'verification', {'checks':engine.verify(task),
                'evidence':engine.evidence(task), 'scope':'direct read only; director review required'})
        current = store.get(task_id)
        if current['state'] == 'running':
            store.update(task_id, expected=current['revision'],
                         state='waiting_review' if receipt['execution_succeeded'] else 'waiting_user',
                         result=json.dumps(receipt, ensure_ascii=False))
            await engine.checkpoint(task_id)
    except asyncio.CancelledError:
        # Keep the durable action record; the ordinary recovery policy decides
        # whether any pending observation can be reconciled.
        await engine.checkpoint(task_id)
        raise
    except Exception as exc:
        current = store.get(task_id)
        if current['state'] == 'running':
            store.update(task_id, expected=current['revision'], state='waiting_user',
                         result='Direct read requires diagnosis: '+type(exc).__name__)
