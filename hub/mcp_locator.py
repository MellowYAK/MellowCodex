"""Read-only, evidence-scoped desktop catalog locator diagnostic.

The catalog contains provider IDs, not a reliable current MCP session mapping.
Never grant authorization, bind a chat, or label a constructed URL canonical.
"""
import json
import re
import sqlite3
import time
import uuid
from contextlib import closing
from datetime import datetime
from pathlib import Path

_ID = re.compile(r"[a-f0-9]{32}")
_PROJECT = re.compile(r"g-p-[a-f0-9]{32}")
_SEARCH = re.compile(r"^(.*?) ChatGPT(?: Alt\+\d+)? (.+)$", re.S)
_MAX_AGE = 3600

def _result(status, **data):
    return {"status":status, "candidate":None, "canonical_url_observed":False,
            "url_navigation_tested":False, "identity_bound":False,
            "authorization_granted":False, "browser_used":False,
            "codex_cli_used":False, **data}

def _timestamp(value):
    return datetime.fromisoformat(value).timestamp()

def _text(value):
    return " ".join(str(value or "").split())

def _reviewed_action(db, chat_id, task_id, tool):
    row = db.execute(
        """SELECT t.state,a.created,a.args,a.result,a.id
           FROM tasks t JOIN chat_tasks c ON c.task_id=t.id
           JOIN actions a ON a.task_id=t.id
           WHERE c.chat_id=? AND t.id=? AND a.tool=? AND a.state='complete'""",
        (chat_id,task_id,tool)).fetchall()
    if len(row)!=1 or row[0][0]!="done":
        return None
    review=db.execute("SELECT data FROM events WHERE task_id=? AND kind='review_decision' ORDER BY seq DESC LIMIT 1",(task_id,)).fetchone()
    if not review or json.loads(review[0]).get("decision")!="approve":
        return None
    _,created,args,result,action_id=row[0]
    ts=_timestamp(created)
    if not 0<=time.time()-ts<=_MAX_AGE:
        return None
    data=json.loads(result or "{}")
    if not isinstance(data,dict) or data.get("error"):
        return None
    return ts,json.loads(args),data,action_id

def _same_window(result, hwnd):
    after=result.get("after") or {}
    return (result.get("source")=="Windows UI Automation"
            and result.get("title")=="ChatGPT"
            and result.get("hwnd")==hwnd and after.get("hwnd")==hwnd
            and after.get("foreground_hwnd")==hwnd and after.get("input_ready") is True)

def _observed_title(search, opened, query, marker):
    se=search.get("elements") or []
    oe=opened.get("elements") or []
    if not any(e.get("type")=="ComboBox" and e.get("name")=="Command menu" for e in se):
        return None
    hits=[]
    for e in se:
        if e.get("type")!="ListItem":continue
        m=_SEARCH.fullmatch(str(e.get("name") or ""))
        if m and query in _text(m[2]):
            hits.append(m[1].strip())
    # Search is exact-content based. Multiple results (including duplicate title)
    # are never resolved by latest timestamp or arbitrary row order.
    if len(hits)!=1 or not 1<=len(hits[0])<=512:return None
    title=hits[0]
    docs=[e.get("name") for e in oe if e.get("type")=="Document"]
    if docs!=[title] or not any(e.get("type")=="Button" and e.get("name")=="Chat actions" for e in oe):
        return None
    project_labels=[str(e.get("name")) for e in oe if e.get("type")=="Image" and str(e.get("name") or "").startswith("Project: ")]
    if len(project_labels)>1:return None
    # UIA may return whole text nodes or individual words. Restrict to actual
    # content below the header and to non-password text nodes.
    parts=[str(e.get("name") or "") for e in oe if e.get("type")=="Text"
           and not e.get("password") and (e.get("bounds") or {}).get("top",0)>100
           and (e.get("bounds") or {}).get("left",0)>250]
    if marker not in _text("".join(parts)) and marker not in _text(" ".join(parts)):
        return None
    return title,bool(project_labels)

def _catalog_candidate(path,title,has_project):
    path=Path(path)
    if not path.is_file():return _result("CATALOG_UNAVAILABLE")
    with closing(sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True,timeout=2)) as db:
        db.execute("PRAGMA query_only=ON")
        # The project badge is independent live UI evidence. Filter only on
        # project membership actually observed, before applying the row limit.
        # Multiple remaining rows are still ambiguous; never rank by recency.
        base="""SELECT DISTINCT thread_id,project_id FROM local_thread_catalog
                WHERE source_kind='chatgpt' AND display_title=? COLLATE BINARY
                  AND COALESCE(missing_candidate,0)=0"""
        membership=(
            " AND COALESCE(project_id,'')<>''" if has_project else
            " AND COALESCE(project_id,'')=''")
        rows=db.execute(base+membership+" LIMIT 2",(title,)).fetchall()
        if not rows:
            exists=db.execute(base+" LIMIT 1",(title,)).fetchone()
            return _result("CATALOG_PROJECT_MISMATCH" if exists else "CATALOG_NOT_FOUND")
    if len(rows)!=1:return _result("CATALOG_AMBIGUOUS")
    raw,project=rows[0]
    try:
        cid=str(uuid.UUID(raw))
        if cid!=raw.lower():raise ValueError("noncanonical UUID")
    except (ValueError,TypeError,AttributeError):
        return _result("CATALOG_INVALID_ID")
    if has_project:
        if not isinstance(project,str) or not _PROJECT.fullmatch(project):
            return _result("CATALOG_PROJECT_MISMATCH")
    elif project:
        return _result("CATALOG_PROJECT_MISMATCH")
    else:
        project=None
    return _result("CONTENT_CORROBORATED_UNIQUE_CATALOG_CANDIDATE",
        candidate={"conversation_id":cid,"project_id":project,
                   "derived_direct_url":"https://chatgpt.com/c/"+cid,
                   "derived_project_url":None},
        native_live_content_match=True,native_search_unique=True,catalog_unique=True)

def resolve(store,chat_id,session_key,window_task_id,search_task_id,opened_task_id,query,opened_marker=None,catalog_path=None):
    """Consume only recorded, reviewed evidence of the authenticated current chat."""
    ids=(chat_id,window_task_id,search_task_id,opened_task_id)
    if not all(isinstance(v,str) and _ID.fullmatch(v) for v in ids) or len(set(ids[1:]))!=3:
        return _result("INVALID_EVIDENCE_IDS")
    if not isinstance(session_key,str) or not re.fullmatch(r"[a-f0-9]{64}",session_key):
        return _result("SESSION_REQUIRED")
    q=_text(query); marker=_text(opened_marker if opened_marker is not None else query)
    if not 24<=len(q)<=240 or not 24<=len(marker)<=240:
        return _result("DISTINCTIVE_MARKER_REQUIRED")
    try:
        with store.connect() as db:
            if not db.execute("SELECT 1 FROM external_mcp_session_bindings WHERE chat_id=? AND session_key=?",(chat_id,session_key)).fetchone():
                return _result("SESSION_MISMATCH")
            w=_reviewed_action(db,chat_id,window_task_id,"list_windows")
            s=_reviewed_action(db,chat_id,search_task_id,"window_inspect")
            o=_reviewed_action(db,chat_id,opened_task_id,"window_inspect")
            if not w or not s or not o or not w[0]<=s[0]<o[0]:
                return _result("REVIEWED_EVIDENCE_REQUIRED")
            messages=db.execute("SELECT speaker,text,created FROM bridge_messages WHERE chat_id=? AND direction IN ('user_to_chatgpt','chatgpt_to_agent') AND created>=? ORDER BY created DESC LIMIT 50",(chat_id,time.time()-_MAX_AGE)).fetchall()
            if not any(r[0]=="user" and r[2]<=s[0] and q in _text(r[1]) for r in messages):
                return _result("QUERY_NOT_MIRRORED")
            if not any(r[2]<=o[0] and marker in _text(r[1]) for r in messages):
                return _result("OPENED_MARKER_NOT_MIRRORED")
            hwnd=s[2].get("hwnd")
            windows=[v for v in w[2].get("windows",[]) if v.get("hwnd")==hwnd and str(v.get("process","")).casefold()=="chatgpt.exe"]
            if type(hwnd) is not int or len(windows)!=1 or not _same_window(s[2],hwnd) or not _same_window(o[2],hwnd):
                return _result("NATIVE_WINDOW_MISMATCH")
            evidence=_observed_title(s[2],o[2],q,marker)
            if not evidence:return _result("NATIVE_CONTENT_MISMATCH")
            title,has_project=evidence
            # Fixed observed desktop catalog. Never open a caller-chosen path.
            path=catalog_path if catalog_path is not None else Path.home()/".codex"/"sqlite"/"codex.db"
            result=_catalog_candidate(path,title,has_project)
            c=result.get("candidate")
            if c:
                project=c["project_id"]
                if project:
                    prefixes=set()
                    for (url,) in db.execute("SELECT remote_url FROM bridge_chat_links WHERE remote_url LIKE ? LIMIT 100",
                                            ("https://chatgpt.com/g/"+project+"-%/c/%",)):
                        m=re.fullmatch(r"(https://chatgpt\.com/g/"+re.escape(project)+r"-[A-Za-z0-9_-]{1,128}/c/)[A-Za-z0-9_-]{1,128}",url)
                        if m:prefixes.add(m[1])
                    if len(prefixes)==1:
                        c["derived_project_url"]=next(iter(prefixes))+c["conversation_id"]
                # A candidate already bound to another local conversation must
                # not be suggested as the current chat.
                from .bridge_transcript import _linked_chat
                owner=_linked_chat(db,c["derived_direct_url"])
                if owner and owner!=chat_id:return _result("LOCATOR_ALREADY_BOUND")
                saved=db.execute("SELECT remote_url FROM bridge_chat_links WHERE chat_id=?",(chat_id,)).fetchone()
                if saved:
                    from .bridge_transcript import conversation_identity
                    if conversation_identity(saved[0])!=c["conversation_id"]:
                        return _result("SAVED_LOCATOR_CONFLICT")
                result.update(source="native_search_and_local_readonly_catalog",
                    local_chat_id=chat_id, title=title,
                    evidence_task_ids=list(ids[1:]),evidence_action_ids=[w[3],s[3],o[3]],
                    existing_locator_saved=bool(saved))
            return result
    except (sqlite3.Error,OSError,ValueError,TypeError,KeyError,AttributeError,OverflowError):
        return _result("EVIDENCE_OR_CATALOG_UNAVAILABLE")
