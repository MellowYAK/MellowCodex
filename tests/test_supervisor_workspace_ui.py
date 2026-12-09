"""Browser integration of supervisor workspace. All responses are synthetic fixtures."""
import json, os
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[1]
@pytest.mark.parametrize("language",["en","he","ru"])
def test_workspace_navigation_and_permission_gates(language,tmp_path):
    locale=json.loads((ROOT/"hub/locales"/(language+".json")).read_text(encoding="utf-8"))
    t=lambda k:locale["supervision.workspace."+k]
    edge=Path(os.environ.get("ProgramFiles(x86)",r"C:\Program Files (x86)"))/"Microsoft/Edge/Application/msedge.exe"
    with sync_playwright() as p:
        args={"headless":True}
        if edge.is_file():args["executable_path"]=str(edge)
        browser=p.chromium.launch(**args)
        try:
            page=browser.new_page(viewport={"width":1440,"height":900})
            page.route("**/*",lambda route:route.abort())
            errors=[]
            page.on("pageerror",lambda error:errors.append(str(error)))
            page.set_content('<html lang="'+language+'"><body><aside id="sidebar"><button id="new-chat">New</button></aside><main><div class="workarea"><section class="chat-column">Chat</section><aside id="browser-panel">Browser</aside></div></main></body></html>')
            page.add_style_tag(path=ROOT/"hub/static/app.css")
            page.add_style_tag(path=ROOT/"hub/static/product.css")
            page.evaluate("""locale=>{
              window.el=(tag,value,cls)=>{const e=document.createElement(tag);if(value!==undefined)e.textContent=value;if(cls)e.className=cls;return e};
              window.safe=async fn=>{await fn()};window.button=(label,fn)=>{const b=el('button',label);b.type='button';b.onclick=()=>safe(fn);return b};window.toast=()=>{};window.selected='a';window.inventory={chats:[{id:'a',title:'First'},{id:'b',title:'Second'},{id:'c',title:'New fixture chat'}]};
              window.select=async id=>{window.selected=id};window.calls=[];window.confirm=()=>true;

              window.records=[{chat_id:'a',state:'paused',enabled:false,revision:7,reporting_stage:'inactive',worker_observation:{phase:'blocked',report_current:false,changed_at:1}},{chat_id:'b',state:'running',enabled:true,revision:8,reporting_stage:'review_preview',worker_observation:{phase:'report_observed',report_current:true,report_kind:'status_response',request_id:'fixture-receipt',reply_id:'fixture-status-reply'}}];
              records[1].chat_activity={worker:{chat_id:'b',remote_state:'idle',local_state:'no_active_task'},reviewer:{chat_id:'reviewer-fixture',remote_state:'generating',local_state:'no_active_task'}};
              records[1].reviewer_delivery={state:'awaiting_reply',user_id:'review-receipt-fixture'};
              records[1].mcp_workflow={state:'capability_missing',operation_id:'fixture-operation',reviewer_delivery:{state:'recipient_acknowledged',delivery_id:'fixture-out',sender_chat_id:'b',recipient_chat_id:'reviewer-fixture'},return_delivery:{state:'owner_confirmed_not_worker_acknowledged',delivery_id:'fixture-return',sender_chat_id:'reviewer-fixture',recipient_chat_id:'b'}};
              records[1].verified_steps=['step1'];records[1].missing_criteria_count=2;
              window.cons=[{chat_id:'a',url:'https://chatgpt.com/c/fixture-a',transport:'mcp',revision:7,status:'saved_target_not_bound',binding_matches:false,feedback_authorized:false},{chat_id:'b',url:'https://chatgpt.com/c/fixture-b',transport:'mcp',revision:8,status:'bound_target_present',binding_matches:true,feedback_authorized:true,last_status_advisory_receipt:'fixture-receipt'}];
              window.api=async(path,body)=>{
                calls.push([path,body||null]);
                if(path.startsWith('/context/catalog/'))return locale;
                if(path==='/execution-supervisors')return {supervisors:records};
                if(path==='/execution-supervisors/connections')return {status:'observed',observed_at:1,connections:cons};
                if(path.endsWith('/session'))return {supervisor_id:path.includes('/a/')?'supervisor-a':'supervisor-b',provider:path.includes('/b/')?'chatgpt':'local',revision:path.includes('/b/')?8:7};
                if(path.endsWith('/reviewer-candidates'))return {reviewers:[{chat_id:'reviewer-fixture',title:'Saved fixture',url:'https://chatgpt.com/c/reviewer-fixture'}]};
                if(path.endsWith('/reviewer-create'))return {execution_authorized:false};
                if(path==='/chats/c/supervision')return {state:{revision:0,state:'not_configured',enabled:false},connection:{},plan:null,requests:[{id:'request-c',text:'Read fixture'}],tasks:[{id:'task-c',goal:'Read fixture',state:'done'}]};
                if(path==='/chats/a/supervision/settings'){window.editedMax=body.max_feedback;return {ok:true}}
                if(path==='/chats/a/supervision')return {state:{revision:7,state:'paused',enabled:false,review_provider:'local',max_feedback:window.editedMax||20,total_feedback:0},connection:{url:'https://chatgpt.com/c/fixture-a',transport:'mcp'},plan:{goal:'Fixture objective',version:1,task_id:'fixture-task',steps:[{id:'step-1',objective:'Read fixture',dependencies:[]}]},requests:[],tasks:[]};
                throw Error('Unexpected route: '+path)
              };
            }""",locale)
            page.add_script_tag(path=ROOT/"hub/static/supervision.js")
            page.locator("#execution-supervision-open").click()
            host=page.locator("#supervisor-workspace")
            expect(host.locator("tbody tr")).to_have_count(2)
            expect(host).to_have_attribute("dir","rtl" if language=="he" else "ltr")
            expect(page.locator(".chat-column")).to_be_hidden()
            expect(page.locator("#browser-panel")).to_be_visible()
            expect(host.get_by_role("heading",name=t("title"))).to_be_visible()
            page.screenshot(path=tmp_path/"dashboard.png")
            search=host.get_by_role("searchbox")
            search.fill("Second")
            expect(host.locator("tbody tr")).to_have_count(1)
            expect(host.locator(".sv-row-select")).to_have_text("supervisor-b")
            search.fill("")
            host.get_by_role("button",name="supervisor-a",exact=True).click()
            host.get_by_role("button",name=t("details"),exact=True).click()
            expect(host.locator(".sv-warning code")).to_have_text("saved_target_not_bound")
            expect(host.get_by_role("button",name=t("send"),exact=True)).to_be_disabled()
            expect(host.get_by_role("button",name=t("bind"),exact=True)).to_be_disabled()
            expect(host.locator(".sv-worker").get_by_text(t("worker_blocked"),exact=True)).to_be_visible()
            page.screenshot(path=tmp_path/"diagnostics.png")
            host.get_by_role("button",name=t("refresh"),exact=True).click()
            expect(host.get_by_role("heading",name=t("details_title"))).to_be_visible()
            host.get_by_role("button",name=t("back"),exact=True).click()
            host.get_by_role("button",name="supervisor-b",exact=True).click()
            host.get_by_role("button",name=t("show_receipt"),exact=True).click()
            expect(host.locator(".sv-receipt-banner")).to_be_visible()
            expect(host.get_by_text("fixture-receipt",exact=True)).to_be_visible()
            expect(host.locator(".sv-worker").get_by_text(t("worker_status_received"),exact=True)).to_be_visible()
            expect(host.locator(".sv-worker").get_by_text("fixture-status-reply",exact=True)).to_be_visible()
            expect(host.locator(".sv-worker").get_by_text(t("workflow_review_preview"),exact=True)).to_be_visible()
            expect(host.locator('.sv-review-delivery').get_by_text(t('delivery_awaiting_reply'),exact=True)).to_be_visible()
            expect(host.locator('.sv-review-delivery').get_by_text('review-receipt-fixture',exact=True)).to_be_visible()
            workflow=host.locator('.sv-mcp-workflow')
            expect(workflow.get_by_text(t('mcp_capability_missing'),exact=True)).to_be_visible()
            expect(workflow.get_by_text(t('mcp_recipient_acknowledged'),exact=True)).to_be_visible()
            expect(workflow.get_by_text(t('mcp_owner_confirmed_not_worker_acknowledged'),exact=True)).to_be_visible()
            expect(workflow.get_by_text('fixture-out',exact=True)).to_be_visible()
            expect(workflow.get_by_text('fixture-return',exact=True)).to_be_visible()
            expect(workflow.get_by_text(t('mcp_boundary'),exact=True)).to_be_visible()
            page.screenshot(path=tmp_path/"receipt.png")
            assert page.evaluate("calls.every(c=>c[1]===null)")
            host.get_by_role("button",name=t("back"),exact=True).click()
            expect(host.locator('.sv-chat-activity').get_by_text(t('activity_remote_generating'),exact=True)).to_be_visible()
            expect(host.locator('.sv-chat-activity').get_by_text(t('activity_remote_idle'),exact=True)).to_be_visible()
            expect(host.locator('.sv-progress-record').get_by_text('2',exact=True)).to_be_visible()
            selection=host.locator('.sv-reviewer-selection')
            expect(selection.get_by_role('heading',name=t('reviewer_selection'))).to_be_visible()
            mode=selection.get_by_label(t('reviewer_selection'),exact=True)
            expect(mode).to_have_value('auto')
            selection.get_by_role('button',name=t('reviewer_apply'),exact=True).click()
            expect(selection.get_by_label(t('reviewer_selection'),exact=True)).to_be_enabled()
            mode.select_option('saved')
            expect(selection.get_by_label(t('reviewer_saved'),exact=True)).to_have_value('reviewer-fixture')
            selection.get_by_role('button',name=t('reviewer_apply'),exact=True).click()
            expect(selection.get_by_label(t('reviewer_selection'),exact=True)).to_be_enabled()
            mode.select_option('manual')
            selection.get_by_label(t('reviewer_target'),exact=True).fill('https://chatgpt.com/c/manual-fixture')
            selection.get_by_role('button',name=t('reviewer_apply'),exact=True).click()
            expect(selection.get_by_label(t('reviewer_selection'),exact=True)).to_be_enabled()
            assert page.evaluate("calls.filter(c=>c[0].endsWith('/reviewer-create')).map(c=>c[1].mode)")==['auto','saved','manual']
            assert page.evaluate("calls.filter(c=>c[0].endsWith('/reviewer-create')).map(c=>c[1].target)")==[None,'reviewer-fixture','https://chatgpt.com/c/manual-fixture']
            page.evaluate("calls=calls.filter(c=>!c[0].endsWith('/reviewer-create'))")
            page.evaluate("records[1].chat_activity.worker.remote_state='generating'")
            host.get_by_role('button',name=t('refresh'),exact=True).click()
            expect(host.get_by_role('button',name=t('send'),exact=True)).to_be_disabled()
            host.get_by_role("button",name=t("back"),exact=True).click()
            host.get_by_role("button",name="supervisor-a",exact=True).click()
            host.get_by_role("button",name=t("advanced"),exact=True).click()
            editor=page.locator("#execution-supervision-editor")
            expect(editor).to_be_visible()
            expect(host).to_be_hidden()
            expect(page.locator("#browser-panel")).to_be_visible()
            assert page.locator("dialog#execution-supervision-dialog").count()==0
            expect(editor).to_have_attribute("dir","rtl" if language=="he" else "ltr")
            expect(editor.get_by_role("heading",name=locale["supervision.editor.001"])).to_be_visible()
            limit=editor.get_by_label(locale["supervision.editor.140"],exact=True)
            limit.fill("23")
            if language=="en":
                page.wait_for_timeout(5200)
            expect(limit).to_have_value("23")
            page.evaluate("window.confirm=()=>false")
            editor.get_by_role("button",name=locale["supervision.editor.192"],exact=True).click()
            expect(limit).to_have_value("23")
            page.evaluate("window.confirm=()=>true")
            editor.get_by_role("button",name=locale["supervision.editor.188"],exact=True).click()
            expect(editor.get_by_label(locale["supervision.editor.140"],exact=True)).to_have_value("23")
            assert page.evaluate("calls.filter(c=>c[1]!==null).length")==1
            assert page.evaluate("calls.find(c=>c[1]!==null)[1].max_feedback")==23
            page.screenshot(path=tmp_path/"editor.png")
            editor.get_by_role("button",name=locale["supervision.editor.002"],exact=True).click()
            expect(host).to_be_visible()
            expect(editor).to_be_hidden()
            host.get_by_role("button",name=t("new"),exact=True).click()
            expect(host.locator("select")).to_have_value("c")
            host.get_by_role("button",name=t("advanced"),exact=True).click()
            expect(editor).to_be_visible()
            expect(editor.get_by_role("button",name=locale["supervision.editor.189"],exact=True)).to_be_visible()
            assert page.evaluate("calls.filter(c=>c[1]!==null).length")==1
            editor.get_by_role("button",name=locale["supervision.editor.002"],exact=True).click()
            expect(host).to_be_visible()
            host.get_by_role("button",name=t("back_chat"),exact=True).click()
            expect(host).to_be_hidden()
            expect(page.locator(".chat-column")).to_be_visible()
            assert errors==[]
        finally:
            browser.close()
