"""Explicit, local, tool-free V2 plan drafting. No dispatch or registration."""
from __future__ import annotations

import json
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from ..store import Conflict
from ..task_lifecycle import bound


class DraftCriterion(BaseModel):
    model_config = ConfigDict(extra="forbid")
    description: str = Field(min_length=1, max_length=800)
    tool: str = Field(default="", max_length=100)
    result_field: str = Field(default="", max_length=100)
    expected_json: str = Field(default="", max_length=4000)
    continuity_kind: Literal["", "index", "checkpoint"] = ""


class DraftStep(BaseModel):
    model_config = ConfigDict(extra="forbid")
    objective: str = Field(min_length=1, max_length=2400)
    acceptance: list[DraftCriterion] = Field(default_factory=list, max_length=12)


class PlanDraft(BaseModel):
    model_config = ConfigDict(extra="forbid")
    constraints: list[str] = Field(default_factory=list, max_length=30)
    steps: list[DraftStep] = Field(min_length=1, max_length=40)
    completion_criteria: list[DraftCriterion] = Field(default_factory=list, max_length=12)
    notes: list[str] = Field(default_factory=list, max_length=20)


def source(service, chat_id, request_id, anchor_task_id):
    state = service.read(chat_id)
    anchor = bound(service.store, chat_id, anchor_task_id)
    with service.store.connect() as db:
        request = db.execute("SELECT id,text,created FROM bridge_messages WHERE chat_id=? AND id=? AND speaker='user'",
                             (chat_id, request_id)).fetchone()
    if not request:
        raise ValueError("Choose the exact saved original request")
    if not 1 <= len(request["text"]) <= 16000:
        raise ValueError("Original request must fit the V2 plan goal")
    if state["revision"] and (state.get("state") != "done" or state.get("pending_feedback")):
        raise Conflict("The existing objective is unfinished; no replacement draft")
    if state["revision"] and (request["created"] <= state["request_created"] or anchor_task_id == state["task_id"]):
        raise Conflict("Choose a new request and anchor for the next objective")
    if service.plans.read_current(anchor_task_id):
        raise Conflict("The anchor already has a saved plan")
    return {"goal":request["text"],"revision":state["revision"],"anchor_revision":anchor["revision"]}


async def draft_plan(engine, service, chat_id, request_id, anchor_task_id):
    """One explicit request through the existing Engine and resource limits."""
    initial = source(service, chat_id, request_id, anchor_task_id)
    if engine.lock.locked() or any(not job.done() for job in engine.jobs.values()):
        raise Conflict("The agent is working; draft generation is not admitted")
    from ..tools import CATALOG
    from ..model_settings import load_settings
    names = sorted({t["function"]["name"] for t in CATALOG if t.get("function",{}).get("name")})
    if not load_settings().inference_enabled:
        raise Conflict("Local inference is disabled. Use the manual editor or caller-generated MCP plan.")
    async with engine.lock:
        if any(not job.done() for job in engine.jobs.values()):
            raise Conflict("A task started; draft generation is not admitted")
        if source(service, chat_id, request_id, anchor_task_id) != initial:
            raise Conflict("The selected request or anchor changed")
        messages = [
            {"role":"system","content":"Prepare a proposed ordered V2 plan for human review only. "
             "Do not perform actions, call tools, claim observations, grant permissions or change the original request. "
             "Preserve the user's constraints. Break the goal into meaningful ordered deliverables. "
             "For each deliverable propose concrete expected results, not evidence of success. "
             "If a tool, exact result field or value is unknown, leave its draft field empty and explain in notes. "
             "Never invent a tool or mark an unobserved effect as verified. "
             "expected_json must be a JSON-encoded expected value, not observed data. "
             "Use the user's language and return only the draft schema."},
            {"role":"user","content":json.dumps({"original_request":initial["goal"],"available_tool_names":names},ensure_ascii=False)}
        ]
        message, metrics = await engine.chat(messages, [], think=False, response_tokens=4096,
                                             output_schema=PlanDraft.model_json_schema(), task_id=None)
        if message.get("tool_calls"):
            raise ValueError("Draft must be tool-free")
        proposal = PlanDraft.model_validate_json(message.get("content",""))
        if source(service, chat_id, request_id, anchor_task_id) != initial:
            raise Conflict("The request or anchor changed while drafting; discard this proposal")
    # Unknown tools/invalid expected values remain editable blanks, never facts.
    data = proposal.model_dump(mode="json")
    for group in [step["acceptance"] for step in data["steps"]]+[data["completion_criteria"]]:
        for criterion in group:
            if criterion["tool"] not in names:
                criterion["tool"] = ""
            if criterion["result_field"] in ("exit_code","verified","status","success","ok"):
                criterion["result_field"] = ""
            try:
                json.loads(criterion["expected_json"])
            except (ValueError, TypeError):
                criterion["expected_json"] = ""
    return {"request_message_id":request_id,"anchor_task_id":anchor_task_id,
            "original_goal":initial["goal"],"draft":data,"model":metrics.get("model"),
            "review_required":True,"registered":False,"executed":False}
