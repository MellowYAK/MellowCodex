"""Confirmed advisory projection; no actual external send or authority."""
import json
import pytest
from hub.agent_runtime_v2 import supervisor_chatgpt as ext
from hub.agent_runtime_v2.supervisor_advisor import confirmed_external_annotation
from hub.store import Conflict
from test_supervisor_service import setup, reviewed


def accepted(tmp_path):
    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=ext.configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=ext.prepare_exchange(svc,chat,state["revision"])
    raw=json.dumps({"review_id":preview["review_id"],
        "context_digest":preview["context_digest"],"review":{
        "classification":"incomplete","explanation":"UNTRUSTED_REVIEW_PROSE",
        "next_step_id":"step2","evidence_action_ids":["unknown"]}})
    return svc,chat,log,preview,raw


def test_confirmed_review_only_and_no_outbound_prose(tmp_path):
    svc,chat,log,preview,raw=accepted(tmp_path)
    assert confirmed_external_annotation(svc,chat,preview["revision"]) is None
    with pytest.raises(ValueError):
        ext.import_exchange(svc,chat,preview["revision"],raw,False)
    accepted_review=ext.import_exchange(svc,chat,preview["revision"],raw,True)
    state=svc.read(chat)
    view=confirmed_external_annotation(svc,chat,state["revision"],inspection=True)
    assert view["explanation"]=="UNTRUSTED_REVIEW_PROSE"
    assert view["next_step_id"]=="step2"
    outbound=svc.feedback_review_packet(chat)
    projection=outbound["review_context"]["semantic_annotation"]
    assert projection["classification"]=="incomplete"
    assert projection["evidence_action_ids"]==[]
    assert "explanation" not in projection
    assert "next_step_id" not in projection
    assert "UNTRUSTED_REVIEW_PROSE" not in json.dumps(outbound)
    assert not state["recommend_send"] and state["total_feedback"]==0
    assert state["verified_steps"]==["step1"]
    with pytest.raises(Conflict):
        svc.reserve_feedback(state,"unapproved-reply")
    log.append(chat,"user","user_to_chatgpt","New evidence")
    assert confirmed_external_annotation(svc,chat,svc.read(chat)["revision"]) is None
    assert "semantic_annotation" not in svc.feedback_review_packet(chat)["review_context"]


def test_paused_review_does_not_project(tmp_path):
    svc,chat,log,preview,raw=accepted(tmp_path)
    ext.import_exchange(svc,chat,preview["revision"],raw,True)
    state=svc.configure(chat,svc.read(chat)["revision"],enabled=False)
    assert confirmed_external_annotation(svc,chat,state["revision"]) is None
    assert svc.feedback_review_packet(chat) is None
