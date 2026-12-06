"""S1 return exchange fixtures; original acceptance files are unchanged."""
import json
import pytest
from hub.store import Conflict
from hub.agent_runtime_v2 import supervisor_chatgpt as ext
from test_supervisor_service import setup, reviewed


def prepared(tmp_path):
    store,chats,chat,log,svc,anchor,plan,state,request=setup(tmp_path)
    reviewed(store,anchor,"A")
    state=svc.evaluate(chat)
    state=ext.configure_provider(svc,chat,state["revision"],"chatgpt")
    preview=ext.prepare_exchange(svc,chat,state["revision"])
    grant=ext.approve_mcp_handoff(svc,chat,preview["revision"],preview["review_id"],
                                  preview["context_digest"],True)
    return svc,chat,log,preview,grant


def reply(preview, explanation="Second effect missing"):
    return json.dumps({"review_id":preview["review_id"],
        "context_digest":preview["context_digest"],
        "review":{"classification":"incomplete","explanation":explanation,
                  "next_step_id":"step2","evidence_action_ids":["unknown"]}})


def test_s1_return_requires_confirmation_and_is_idempotent(tmp_path):
    svc,chat,log,preview,grant=prepared(tmp_path)
    args=(svc,chat,preview["review_id"],preview["context_digest"])
    assert ext.fetch_mcp_handoff(*args)["prompt"]==preview["prompt"]
    draft=ext.submit_mcp_handoff(*args,reply(preview))
    assert draft["state"]=="awaiting_human_confirmation"
    assert not draft["reviewer_identity_verified"]
    assert ext.read_mcp_submission(svc,chat)==draft
    assert ext.submit_mcp_handoff(*args,reply(preview))==draft
    assert not svc.read(chat).get("semantic_review")
    with pytest.raises(Conflict):
        ext.submit_mcp_handoff(*args,reply(preview,"different"))
    with pytest.raises(ValueError):
        ext.confirm_mcp_submission(svc,chat,draft["revision"],draft["submission_id"],False)
    with pytest.raises(Conflict):
        ext.import_exchange(svc,chat,draft["revision"],reply(preview),True)
    result=ext.confirm_mcp_submission(svc,chat,draft["revision"],draft["submission_id"],True)
    assert result["review"]["source"]=="approved_mcp_handoff"
    assert result["review"]["submission_id"]==draft["submission_id"]
    assert result["review"]["evidence_action_ids"]==[]
    assert svc.read(chat)["verified_steps"]==["step1"]
    assert svc.read(chat)["external_review_pending"] is None
    assert not result["remote_sent"]
    with pytest.raises(Conflict):
        ext.confirm_mcp_submission(svc,chat,result["revision"],draft["submission_id"],True)


def test_s1_return_rejects_expired_or_changed_evidence(tmp_path,monkeypatch):
    svc,chat,log,preview,grant=prepared(tmp_path)
    args=(svc,chat,preview["review_id"],preview["context_digest"])
    original=ext.time.time
    monkeypatch.setattr(ext.time,"time",lambda:grant["expires_at"]+1)
    with pytest.raises(Conflict):
        ext.submit_mcp_handoff(*args,reply(preview))
    monkeypatch.setattr(ext.time,"time",original)
    draft=ext.submit_mcp_handoff(*args,reply(preview))
    log.append(chat,"user","user_to_chatgpt","New evidence in the same objective")
    with pytest.raises(Conflict):
        ext.confirm_mcp_submission(svc,chat,svc.read(chat)["revision"],draft["submission_id"],True)
