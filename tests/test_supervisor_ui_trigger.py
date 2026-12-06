"""UI regression: shell moves the schedules button before supervisor initializes."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

def test_supervisor_visible_after_shell_moves_schedules():
    script=(Path(__file__).resolve().parents[1]/"hub/static/supervision.js").read_text(encoding="utf-8")
    edge=Path(os.environ.get("ProgramFiles(x86)",r"C:\\Program Files (x86)"))/"Microsoft/Edge/Application/msedge.exe"
    with sync_playwright() as p:
        options={"headless":True}
        if edge.is_file():options["executable_path"]=str(edge)
        browser=p.chromium.launch(**options)
        try:
            page=browser.new_page()
            page.route("**/*",lambda route:route.abort())
            errors=[]
            page.on("pageerror",lambda error:errors.append(str(error)))
            page.set_content('<aside id="sidebar"><button id="new-chat">New</button><details><summary>Tools</summary><button id="schedules">Schedules</button></details></aside>')
            page.evaluate("window.el=(tag,value)=>{const e=document.createElement(tag);if(value!==undefined)e.textContent=value;return e}")
            page.add_script_tag(content=script)
            trigger=page.locator("#execution-supervision-open")
            assert trigger.count()==1 and trigger.is_visible()
            assert page.locator("#new-chat + #execution-supervision-open").count()==1
            assert page.locator("#execution-supervision-dialog").count()==1
            assert trigger.evaluate("(e)=>typeof e.onclick==='function'")
            assert errors==[]
        finally:
            browser.close()
