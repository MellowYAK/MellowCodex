"""Shared browser configuration is independent; actual reservation stays exclusive."""
from copy import deepcopy
import time

import pytest

from hub.store import Conflict
from test_supervisor_service import setup, reviewed, remote


def test_independent_opt_in_and_exclusive_pending_delivery(tmp_path):
    store,chats,a,log,svc,anchor_a,plan_a,_,_=setup(tmp_path,True)
    folder=tmp_path/"second-project"
    folder.mkdir()
    b=chats.create(chats.project(str(folder))["id"])["id"]
    url_b="https://chatgpt.com/c/fixture-b"
    goal_b="Independently verify B"
    log.configure(b,"mcp",url=url_b)
    log.append(b,"user","user_to_chatgpt",goal_b,key="original-b")
    request_b=log.list(b)[0]["id"]
    anchor_b=chats.submit(b,"First B effect","inspect","fixture-b-first")
    plan_b=deepcopy(plan_a)
    plan_b.update(task_id=anchor_b["id"],goal=goal_b)
    svc.start(b,plan_b,request_b,automatic_feedback=True)
    assert set(svc.active())=={a,b}
    assert svc.read(a)["automatic_feedback"] and svc.read(b)["automatic_feedback"]
    assert not svc.feedback_delivery_pending()
    reviewed(store,anchor_a,"A")
    reviewed(store,anchor_b,"A")
    now=time.time()
    page_a=remote(plan_a)
    page_b=remote(plan_b,goal=goal_b,url=url_b)
    svc.evaluate(a,page_a,now=now)
    svc.evaluate(b,page_b,now=now)
    ready_a=svc.evaluate(a,page_a,now=now+31)
    ready_b=svc.evaluate(b,page_b,now=now+31)
    assert ready_a["recommend_send"] and ready_b["recommend_send"]
    reserved=svc.reserve_feedback(ready_a,"reply-1")
    assert reserved["pending_feedback"] and svc.feedback_delivery_pending()
    with pytest.raises(Conflict):svc.reserve_feedback(ready_b,"reply-1")
    assert svc.read(b)==ready_b
    uncertain=svc.delivery(a,error=RuntimeError("fixture missing receipt"))
    assert not uncertain["enabled"] and uncertain["pending_feedback"]
    with pytest.raises(Conflict):svc.reserve_feedback(ready_b,"reply-1")
    assert svc.read(b)==ready_b
    assert svc.feedback_delivery_pending()
    # Simulate the receipt only inside the isolated fixture. No real send.
    svc.delivery(a,receipt={"sent":True,"pending":{"user_id":"fixture-a-receipt"}})
    assert not svc.feedback_delivery_pending()
    assert svc.reserve_feedback(ready_b,"reply-1")["pending_feedback"]
