import asyncio,sqlite3,time
from types import SimpleNamespace
import pytest
from hub.store import Store
from hub.conversations import Conversations
from hub.bridge_transcript import BridgeTranscript
from hub import mcp_gateway as gateway
from hub.mcp_locator import resolve
import hub.mcp_locator as locator

QUERY="Stage18 fixture unique exact search phrase"
MARKER="Stage18 fixture independently visible marker"
TITLE="Fixture chat title"
CID="11111111-1111-4111-8111-111111111111"
PID="g-p-"+"a"*32
KEY="b"*64
HWND=987
def observation(elements):
    return {"source":"Windows UI Automation","title":"ChatGPT","hwnd":HWND,
            "after":{"hwnd":HWND,"foreground_hwnd":HWND,"input_ready":True},
            "elements":elements}
def el(t,n,**kw):
    return {"type":t,"name":n,"bounds":{"left":500,"top":200},**kw}
@pytest.fixture
def case(tmp_path):
    store=Store(tmp_path/"hub.sqlite3")
    chats=Conversations(store)
    project=chats.project(str(tmp_path))["id"]
    chat=chats.create(project,mcp_session_key=KEY)["id"]
    log=BridgeTranscript(store)
    log.append(chat,"user","user_to_chatgpt",QUERY+" "+MARKER,key="mcp-message:fixture")
    cat=tmp_path/"catalog.db"
    with sqlite3.connect(cat) as db:
        db.execute("CREATE TABLE local_thread_catalog(thread_id TEXT,project_id TEXT,display_title TEXT,source_kind TEXT,missing_candidate INTEGER)")
        db.execute("INSERT INTO local_thread_catalog VALUES(?,?,?,?,0)",(CID,PID,TITLE,"chatgpt"))
    def evidence(tool,result):
        t=chats.submit(chat,"fixture "+tool,"inspect","fixture-"+str(time.time_ns()))
        a=store.begin_action(t["id"],tool,{})
        store.end_action(a,result)
        store.update(t["id"],state="done")
        store.event(t["id"],"review_decision",{"decision":"approve"})
        return t["id"]
    win=evidence("list_windows",{"windows":[{"hwnd":HWND,"process":"ChatGPT.exe"}]})
    search=evidence("window_inspect",observation([el("ComboBox","Command menu"),el("ListItem",TITLE+" ChatGPT Alt+1 "+QUERY)]))
    opened=evidence("window_inspect",observation([el("Document",TITLE),el("Image","Project: Fixture"),el("Button","Chat actions"),el("Text",MARKER)]))
    return store,chats,project,chat,cat,win,search,opened,evidence

def run(case,**overrides):
    store,_,_,chat,cat,w,s,o,_=case
    args=dict(store=store,chat_id=chat,session_key=KEY,window_task_id=w,search_task_id=s,opened_task_id=o,query=QUERY,opened_marker=MARKER,catalog_path=cat)
    args.update(overrides)
    return resolve(**args)

def test_exact_candidate_and_no_binding(case):
    r=run(case)
    assert r["status"]=="CONTENT_CORROBORATED_UNIQUE_CATALOG_CANDIDATE",r
    assert r["candidate"]["conversation_id"]==CID
    assert r["candidate"]["project_id"]==PID
    assert r["candidate"]["derived_direct_url"]=="https://chatgpt.com/c/"+CID
    assert not r["canonical_url_observed"] and not r["identity_bound"] and not r["authorization_granted"]
    assert BridgeTranscript(case[0]).remote(case[3]) is None

def test_reject_wrong_session_and_foreign_task(case):
    assert run(case,session_key="c"*64)["status"]=="SESSION_MISMATCH"
    assert run(case,search_task_id="d"*32)["status"]=="REVIEWED_EVIDENCE_REQUIRED"
    foreign=case[1].create(case[2],mcp_session_key="e"*64)["id"]
    assert run(case,chat_id=foreign,session_key="e"*64)["status"]=="REVIEWED_EVIDENCE_REQUIRED"

def test_reject_ambiguous_or_missing_content(case):
    assert run(case,query="Unmirrored distinctive search phrase")["status"]=="QUERY_NOT_MIRRORED"
    assert run(case,opened_marker="Unmirrored distinctive opened phrase")["status"]=="OPENED_MARKER_NOT_MIRRORED"
    with sqlite3.connect(case[4]) as db:
        db.execute("INSERT INTO local_thread_catalog VALUES(?,?,?,?,0)",("22222222-2222-4222-8222-222222222222",PID,TITLE,"chatgpt"))
    assert run(case)["status"]=="CATALOG_AMBIGUOUS"

def test_existing_binding_collision(case):
    foreign=case[1].create(case[2],mcp_session_key="f"*64)["id"]
    BridgeTranscript(case[0]).bind_mcp_url(foreign,"https://chatgpt.com/c/"+CID)
    assert run(case)["status"]=="LOCATOR_ALREADY_BOUND"

def test_gateway_uses_only_auth_metadata(case,monkeypatch):
    import hub.app as app
    monkeypatch.setattr(app,"store",case[0])
    monkeypatch.setattr(gateway,"_mcp_session_key",lambda ctx:KEY)
    original=locator.resolve
    monkeypatch.setattr(locator,"resolve",lambda *a,**k:original(*a,**k,catalog_path=case[4]))
    async def local(path,data=None,**kw):
        assert path=="/api/mcp/conversation-locator-test"
        assert data["mcp_session_key"]==KEY
        return await app.mcp_conversation_locator_test(app.MCPConversationLocatorTest(**data))
    monkeypatch.setattr(gateway,"local",local)
    r=asyncio.run(gateway.mcp_conversation_locator_test(case[3],case[5],case[6],case[7],QUERY,MARKER))
    assert r["candidate"]["conversation_id"]==CID
    monkeypatch.setattr(gateway,"_mcp_session_key",lambda ctx:None)
    r=asyncio.run(gateway.mcp_conversation_locator_test(case[3],case[5],case[6],case[7],QUERY,MARKER))
    assert r["status"]=="SESSION_REQUIRED"

def test_catalog_project_membership_disambiguates(case):
    with sqlite3.connect(case[4]) as db:
        db.execute("INSERT INTO local_thread_catalog VALUES(?,?,?,?,0)",
                   ("22222222-2222-4222-8222-222222222222",None,TITLE,"chatgpt"))
    result=run(case)
    assert result["status"]=="CONTENT_CORROBORATED_UNIQUE_CATALOG_CANDIDATE"
    assert result["candidate"]["conversation_id"]==CID
    assert not result["identity_bound"] and not result["canonical_url_observed"]

def test_catalog_project_mismatch_does_not_guess(case):
    with sqlite3.connect(case[4]) as db:
        db.execute("UPDATE local_thread_catalog SET project_id=NULL")
    assert run(case)["status"]=="CATALOG_PROJECT_MISMATCH"
