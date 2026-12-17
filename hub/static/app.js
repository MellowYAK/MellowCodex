const $=id=>document.getElementById(id);
const nativeShell=new URLSearchParams(location.search).get('desktop')==='1';if(nativeShell)document.body.classList.add('native-shell');
const uid=()=>globalThis.crypto?.randomUUID?.()||('request-'+Date.now().toString(36)+'-'+Array.from(globalThis.crypto?.getRandomValues?.(new Uint32Array(4))||[Math.random()*1e12,Math.random()*1e12]).map(x=>Math.floor(x).toString(36)).join('-'));
let correspondenceMessages=[],showCorrespondence=true;
let historyBefore=null;
let attachments=[];const expandedProjects=new Set();
let inventory={projects:[],chats:[]},selected=localStorage.getItem('activeChat')||null,chat=null,project=null,archived=false,polling=false,signature='',observation=null,pending=null;
const labels={queued:'בתור',running:'עובד…',verifying:'בודק תוצאה',done:'הושלם',failed:'נכשל',paused:'מושהה',cancelled:'בוטל',waiting_user:'נדרשת בדיקה',waiting_review:'מוכן לבדיקה',waiting_desktop:'ממתין לפתיחת המסך'};
const welcome=$('messages').innerHTML;
async function api(path,body){
 const r=await fetch('/api'+path,body===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 const raw=await r.text();let d;
 try{d=JSON.parse(raw)}catch{throw Error(`השרת החזיר תשובה לא תקינה (HTTP ${r.status}). הפעולה לא אושרה. נסה שוב לאחר בדיקת השירות. [${path.split('?')[0]}]`)}
 if(!r.ok)throw Error(typeof d.detail==='string'?d.detail:JSON.stringify(d.detail||d));return d;
}
function setText(node,value){if(node.textContent!==value)node.textContent=value}
function el(tag,value,cls){const e=document.createElement(tag);if(value!==undefined)e.textContent=value;if(cls)e.className=cls;return e}
function button(label,fn){const b=el('button',label);b.type='button';b.onclick=()=>safe(fn);return b}
let toastTimer;
function toast(s){const t=$('toast');(document.querySelector('dialog[open]')||document.body).append(t);t.setAttribute('role','status');t.textContent=s;t.hidden=false;clearTimeout(toastTimer);toastTimer=setTimeout(()=>t.hidden=true,7000)}
async function safe(fn){try{await fn()}catch(e){toast(e.message)}}
function setProject(id){project=id;if($('project-select').value!==id)$('project-select').value=id;const p=inventory.projects.find(x=>x.id===id);setText($('context'),p?.path||'הוסף תיקיית פרויקט כדי להתחיל')}
function sidebarActivity(item){const raw=item.updated||item.last_activity||item.created;const n=typeof raw==='number'?raw:Date.parse(raw||'');return Number.isFinite(n)?n:0}
function sidebarOrder(data){const chats=[...data.chats].sort((a,b)=>sidebarActivity(b)-sidebarActivity(a)||String(b.id).localeCompare(String(a.id)));const latest=new Map();for(const c of chats)if(!c.archived)latest.set(c.project_id,Math.max(latest.get(c.project_id)||0,sidebarActivity(c)));const projects=[...data.projects].sort((a,b)=>(latest.get(b.id)||sidebarActivity(b))-(latest.get(a.id)||sidebarActivity(a))||String(a.id).localeCompare(String(b.id)));return {projects,chats}}

let sidebarSignature='';
function sidebar(){const q=$('search').value.toLowerCase();const ordered=sidebarOrder(inventory);
 const nextSignature=JSON.stringify([q,selected,project,archived,[...expandedProjects],ordered.projects.map(p=>[p.id,p.name,p.path]),ordered.chats.map(c=>[c.id,c.title,c.project_id,!!c.archived,!!c.pinned,sidebarActivity(c)])]);
 if(nextSignature===sidebarSignature)return;
 sidebarSignature=nextSignature;
$('projects').replaceChildren(...ordered.projects.map(p=>{const group=el('div',undefined,'project-group');const b=button((expandedProjects.has(p.id)?'⌄  ':'›  ')+'▱  '+p.name,()=>{expandedProjects.has(p.id)?expandedProjects.delete(p.id):expandedProjects.add(p.id);setProject(p.id);sidebar()});b.title=p.path;if(p.id===project)b.className='active';group.append(b);if(expandedProjects.has(p.id)){group.append(button('＋ צ׳אט בפרויקט',()=>{newChat();setProject(p.id)}));for(const c of ordered.chats.filter(c=>c.project_id===p.id&&!c.archived&&c.title.toLowerCase().includes(q))){const cb=button(c.title,()=>select(c.id));cb.className='project-chat'+(c.id===selected?' active':'');group.append(cb)}}return group}));$('chats').replaceChildren(...ordered.chats.filter(c=>!!c.archived===archived&&c.title.toLowerCase().includes(q)).map(c=>{const b=button((c.pinned?'☆  ':'')+c.title,()=>select(c.id));b.title=c.title;if(c.id===selected)b.className='active';return b}));const current=project;$('project-select').replaceChildren(...ordered.projects.map(p=>{const o=el('option',p.name);o.value=p.id;return o}));setProject(current||ordered.projects[0]?.id);$('project-select').disabled=false}
function newChat(){historyBefore=null;localStorage.setItem('newChat','1');localStorage.removeItem('activeChat');selected=null;chat=null;signature='';pending=null;correspondenceMessages=[];$('correspondence-toggle').hidden=true;attachments=[];$('attachment-list').replaceChildren();$('title').textContent='צ׳אט חדש';$('messages').innerHTML=welcome;$('goal').value='';$('project-select').disabled=false;document.body.classList.remove('sidebar-open');bindSuggestions();sidebar()}
async function select(id){const changed=selected!==id;historyBefore=null;localStorage.removeItem('newChat');localStorage.setItem('activeChat',id);selected=id;signature='';pending=null;document.body.classList.remove('sidebar-open');await refresh();if(changed&&window.restoreChatConnection)try{await window.restoreChatConnection(id)}catch(e){toast('השיחה המקומית נפתחה. חיבור הדפדפן לא שוחזר: '+e.message)}}
async function refresh(){if(polling)return;polling=true;try{inventory=await api('/chats');if(selected&&!inventory.chats.some(c=>c.id===selected)){selected=null;localStorage.removeItem('activeChat')}if(selected){chat=await api('/chats/'+selected+'/turns'+(historyBefore===null?'':'?before='+historyBefore));setProject(chat.project_id);setText($('title'),chat.title);setText($('pin'),chat.pinned?'ביטול הצמדה':'הצמד שיחה');correspondenceMessages=(await api('/chats/'+selected+'/correspondence')).messages;$('correspondence-toggle').hidden=!correspondenceMessages.length;const sig=JSON.stringify([historyBefore,chat.total_turns,chat.turns.map(t=>[t.id,t.revision]),correspondenceMessages.map(m=>[m.id,m.status,m.text.length]),showCorrespondence]);if(sig!==signature){signature=sig;await renderTurns(chat.turns)}}sidebar()}finally{polling=false}}
async function renderTurns(turns){const area=$('messages'),nearBottom=area.scrollHeight-area.scrollTop-area.clientHeight<100;area.replaceChildren();if(showCorrespondence&&correspondenceMessages.length){renderCorrespondence(area);if(nearBottom)area.scrollTop=area.scrollHeight;return}if(chat?.has_older)area.append(button('הודעות קודמות · '+chat.total_turns+' פניות שמורות',async()=>{historyBefore=chat.next_before;signature='';await refresh();area.scrollTop=0}));if(historyBefore!==null)area.append(button('חזרה להודעות האחרונות',async()=>{historyBefore=null;signature='';await refresh();area.scrollTop=area.scrollHeight}));for(const t of turns){area.append(el('div',t.goal,'message user'));const details=el('details',undefined,'tools');details.append(el('summary','פעולות וראיות · '+labels[t.state]));let evidenceLoaded=false;details.addEventListener('toggle',()=>{if(!details.open||evidenceLoaded)return;evidenceLoaded=true;safe(async()=>{try{const events=await api('/tasks/'+t.id+'/events');for(const e of events){if(e.kind==='chatgpt_delivery'){details.append(el('p',e.data.sent?'תוצאה נשלחה ל־ChatGPT; קבצים: '+(e.data.files||[]).join(', '):'שליחת התוצאה דורשת בדיקה'))}if(e.kind==='attachments'){for(const f of e.data.files||[]){const a=el('a','↧ '+f.name);a.href='/api/files/'+encodeURIComponent(f.id)+'/content';a.download=f.name;details.append(a)}}if(e.kind==='tool_start'){details.append(el('div','↳ '+e.data.name));details.append(el('pre',JSON.stringify(e.data.args,null,2)))}if(e.kind==='tool_result'){const d=e.data.result;details.append(el('pre',JSON.stringify(d,null,2)));const shot=d.after||d;if(shot.path?.endsWith('.png')){const img=el('img');img.src='/api/tasks/'+t.id+'/artifacts/'+encodeURIComponent(shot.path.split(/[\\/]/).pop());img.alt='ראיה מהמשימה';details.append(img)}}}}catch(error){evidenceLoaded=false;throw error}})});area.append(details);if(t.result){const reply=el('div',undefined,'message assistant');reply.append(renderRichText(t.result));area.append(reply);}else area.append(el('div',labels[t.state],'status'));const actions=el('div',undefined,'turn-actions');for(const [label,command,states] of [['השהה','pause',['running','queued','waiting_desktop']],['המשך','resume',['paused','failed','waiting_user']],['בטל','cancel',['running','queued','paused','waiting_desktop','waiting_user']]])if(states.includes(t.state))actions.append(button(label,async()=>{await api('/tasks/'+t.id+'/control',{command,expected_revision:t.revision});await refresh()}));if(t.state==='waiting_review')actions.append(button('✓ אשר תוצאה',async()=>{await api('/tasks/'+t.id+'/review',{decision:'approve',reason:'התוצאה נבדקה ואושרה',expected_revision:t.revision});await refresh()}));if(t.mode==='code')actions.append(button('סקירת פיתוח',()=>window.openDevelopment(t.id)));if(['browser','desktop'].includes(t.mode))actions.append(button('Task guidance',()=>window.openDevelopment(t.id,true)));area.append(actions)}if(!turns.length)area.innerHTML=welcome;if(nearBottom||turns.length<2)area.scrollTop=area.scrollHeight}
$('composer').onsubmit=e=>{e.preventDefault();safe(async()=>{const value=$('goal').value.trim();if(uploadsPending)throw Error('המתן לסיום העלאת הקבצים');if(!value)return;if(!$('local-inference-opt-in').checked){toast('MCP default: send the task from connected ChatGPT, or explicitly select local model for this request.');return;}if(!project){await openFolders();return}$('send').disabled=true;try{if(!selected){chat=await api('/chats',{project_id:project});selected=chat.id;localStorage.setItem('activeChat',selected);localStorage.removeItem('newChat')}const bridgeState=await api('/chatgpt/status');if(bridgeState.enabled&&bridgeState.chat_id!==selected)await api('/chatgpt/context',{chat_id:selected});if(!pending||pending.text!==value||pending.chat!==selected)pending={text:value,chat:selected,id:uid()};const response=await api('/chats/'+selected+'/messages',{text:value,mode:$('mode').value,request_id:pending.id,attachments,use_local_model:true});$('local-inference-opt-in').checked=false;if(response.handled_model_command){pending=null;attachments=[];$('attachment-list').replaceChildren();$('goal').value='';const result=response.model_command;const summary=result.accepted?('הגדרות המודל: '+(result.field||'הכול')+' · שמור '+JSON.stringify(result.saved)+' · פעיל '+(result.effective??'לא ידוע')+(result.reload_required?' · נדרשת טעינה מחדש':'')):('ההגדרה לא שונתה: '+(result.error||'שגיאה'));$('messages').append(el('div',value,'message user'),el('div',summary,'message assistant'));$('messages').scrollTop=$('messages').scrollHeight;toast(summary);await loadModelSettings();return;}pending=null;attachments=[];$('attachment-list').replaceChildren();$('goal').value='';signature='';await refresh()}finally{$('send').disabled=false}})};
$('goal').onkeydown=e=>{if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing&&innerWidth>760){e.preventDefault();$('composer').requestSubmit()}};
$('new-chat').onclick=newChat;$('project-select').onchange=()=>safe(async()=>{const id=$('project-select').value,previous=project;try{if(selected){const target=inventory.projects.find(p=>p.id===id);await api('/chats/'+selected+'/project',{path:target.path});await refresh()}setProject(id)}catch(e){setProject(previous);throw e}});$('search').oninput=sidebar;
$('menu').onclick=()=>document.body.classList.toggle('sidebar-open');$('close-sidebar').onclick=()=>document.body.classList.remove('sidebar-open');
$('show-archive').onclick=()=>{archived=!archived;$('show-archive').textContent=archived?'חזרה':'ארכיון';sidebar()};
async function editChat(fields){if(!chat)return;await api('/chats/'+chat.id+'/edit',{title:chat.title,pinned:!!chat.pinned,archived:!!chat.archived,...fields});await refresh()}
$('rename').onclick=()=>safe(async()=>{if(!chat)return;const title=prompt('שם השיחה',chat.title);if(title?.trim())await editChat({title:title.trim()})});$('pin').onclick=()=>safe(()=>editChat({pinned:!chat?.pinned}));$('archive').onclick=()=>safe(async()=>{await editChat({archived:!chat?.archived});newChat();await refresh()});
$('stop').onclick=()=>safe(async()=>{await api('/stop',{});await refresh();toast('הפעולות נעצרו')});
function bindSuggestions(){document.querySelectorAll('[data-prompt]').forEach(b=>b.onclick=()=>{$('goal').value=b.dataset.prompt;$('goal').focus()})}bindSuggestions();
let folderState;
async function browseFolders(path){folderState=await api('/folders?path='+encodeURIComponent(path));$('folder-path').value=folderState.path;$('folder-list').replaceChildren(...folderState.folders.map(f=>button('▱  '+f.name,()=>browseFolders(f.path))))}
async function openFolders(){$('folder-dialog').showModal();await browseFolders($('folder-path').value)}
$('add-project').onclick=$('folder-button').onclick=()=>safe(openFolders);$('folder-path-form').onsubmit=e=>{e.preventDefault();safe(()=>browseFolders($('folder-path').value))};$('folder-up').onclick=()=>safe(()=>browseFolders(folderState.parent));$('folder-cancel').onclick=()=>$('folder-dialog').close();$('folder-choose').onclick=()=>safe(async()=>{const p=await api('/projects',{path:$('folder-path').value});$('folder-dialog').close();newChat();await refresh();setProject(p.id);sidebar()});
let liveFrame=null,frameBusy=false,inputBusy=false;
async function loadBrowserTabs(){const d=await api('/browser/tabs');$('remote-tabs').replaceChildren(...d.tabs.map(t=>{const o=el('option',t.title||t.url);o.value=t.id;o.selected=t.selected_by_agent;return o}))}
async function refreshFrame(){if(frameBusy||inputBusy||$('browser-panel').hidden||document.querySelector('dialog[open]'))return;frameBusy=true;try{const f=await api('/browser/frame');let img=$('remote-image');if(!img){$('browser-content').replaceChildren();img=el('img');img.id='remote-image';img.tabIndex=0;img.alt='דפדפן חי — לחץ בתוך האתר';img.draggable=false;$('browser-content').append(img);img.onclick=e=>{if(Date.now()<(img.suppressClickUntil||0))return;const r=img.getBoundingClientRect();img.focus();safe(()=>remoteInput({action:'click',x:(e.clientX-r.left)*liveFrame.width/r.width,y:(e.clientY-r.top)*liveFrame.height/r.height}))};img.onkeydown=e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='v')return;if(e.key==='Tab'||e.key==='Enter'||e.key==='Backspace'||e.key==='Delete'||e.key==='Escape'||e.key.startsWith('Arrow')||e.key.length===1){e.preventDefault();let key=e.key===' '?'Space':e.key;if(e.ctrlKey)key='Control+'+key;if(e.altKey)key='Alt+'+key;if(e.shiftKey&&e.key.length!==1)key='Shift+'+key;safe(()=>remoteInput(e.key.length===1&&!e.ctrlKey&&!e.altKey?{action:'text',text:e.key}:{action:'key',key}))}};img.onpaste=e=>{e.preventDefault();const text=e.clipboardData.getData('text');if(text)safe(()=>remoteInput({action:'text',text}))};let touchY=0;img.addEventListener('touchstart',e=>{touchY=e.touches[0].clientY},{passive:true});img.addEventListener('touchend',e=>{const delta=touchY-e.changedTouches[0].clientY;if(Math.abs(delta)>15){img.suppressClickUntil=Date.now()+700;safe(()=>remoteInput({action:'scroll',amount:Math.round(delta*2)}))}},{passive:true});img.addEventListener('wheel',e=>{e.preventDefault();safe(()=>remoteInput({action:'scroll',amount:Math.round(e.deltaY)}))},{passive:false})}await new Promise((resolve,reject)=>{img.onload=()=>{liveFrame=f;resolve()};img.onerror=reject;img.src=f.image});if(document.activeElement!==$('url'))$('url').value=f.url}catch(e){if(!liveFrame){$('browser-content').replaceChildren(el('p','לא ניתן להציג צילום חי כרגע. פתח את חלון Local Agent במחשב ולחץ רענון. '+e.message))}}finally{frameBusy=false}}
let browserInputQueue=Promise.resolve();
function queueBrowserControl(action){
 browserInputQueue=browserInputQueue.catch(()=>{}).then(async()=>{
  // Reserve before waiting: the periodic capture must not race a pending control.
  inputBusy=true;
  try{while(frameBusy)await new Promise(r=>setTimeout(r,30));return await action()}
  finally{inputBusy=false;await refreshFrame()}
 });return browserInputQueue;
}
function remoteInput(data){return queueBrowserControl(async()=>{if(!liveFrame)throw Error('רענן את תצוגת הדפדפן לפני פעולה');await api('/browser/input',{frame_id:liveFrame.id,...data})})}
async function browserAction(body){return queueBrowserControl(async()=>{await api('/browser/control',body);await loadBrowserTabs()})}
$('browser-toggle').onclick=()=>safe(async()=>{if(nativeShell){await api('/browser/focus',{});return}$('workspace-panel').hidden=true;$('browser-panel').hidden=!$('browser-panel').hidden;if(!$('browser-panel').hidden){const launched=await api('/desktop/open',{request_id:'web-browser:'+crypto.randomUUID(),show:false});if(!launched.ready)throw new Error(launched.reason||launched.state);await queueBrowserControl(loadBrowserTabs)}});$('browser-close').onclick=()=>$('browser-panel').hidden=true;$('refresh-browser').onclick=()=>safe(()=>queueBrowserControl(loadBrowserTabs));$('back').onclick=()=>safe(()=>queueBrowserControl(async()=>{const o=await api('/browser/control',{action:'observe'});await api('/browser/control',{action:'back',observation_id:o.id});await loadBrowserTabs()}));$('navigate').onsubmit=e=>{e.preventDefault();safe(()=>browserAction({action:'navigate',url:/^https?:/.test($('url').value)?$('url').value:'https://'+$('url').value}))};$('remote-tabs').onchange=()=>{const tabId=$('remote-tabs').value;safe(()=>queueBrowserControl(async()=>{try{await api('/browser/select',{tab_id:tabId});liveFrame=null}finally{await loadBrowserTabs()}}))};$('remote-keyboard').onclick=()=>{$('remote-text').hidden=!$('remote-text').hidden;if(!$('remote-text').hidden)$('remote-text').focus()};$('remote-text').oninput=e=>{const text=e.target.value;e.target.value='';if(text)safe(()=>remoteInput({action:'text',text}))};$('remote-text').onkeydown=e=>{if(['Enter','Backspace','Tab'].includes(e.key)){e.preventDefault();safe(()=>remoteInput({action:'key',key:e.key}))}};setInterval(refreshFrame,1200);
async function health(){const c=await api('/capabilities');$('health').textContent=c.model.name+(c.model.available?' · מוכן':' · לא זמין');$('settings-content').replaceChildren(el('p','מודל: '+c.model.name),el('p','דפדפן: '+(c.browser.connected?'מחובר':'לא מחובר')),el('p','כניסות לחשבונות נשמרות בפרופיל מקומי קבוע; הלשוניות משוחזרות בהפעלה הבאה.'),el('p','תיקיית נתונים: '+c.root),el('p','סשן Windows: '+(c.desktop.session?.locked?'נעול — פעולות רקע זמינות':'פעיל')),el('p','זיכרון שיחה: ההיסטוריה המלאה נשמרת במחשב וניתנת לקריאה מדורגת. חלון הקלט של המודל מוגבל; החלטות שמורות מצורפות בנפרד.'))}
$('settings').onclick=()=>safe(async()=>{$('settings-dialog').showModal();await remoteStatus();await loadModelSettings();await health();$('project-notes').value=project?(await api('/projects/'+project+'/notes')).notes:'';$('settings-dialog').showModal()});$('settings-close').onclick=()=>$('settings-dialog').close();$('theme').onclick=()=>{document.body.classList.toggle('dark');localStorage.setItem('theme',document.body.classList.contains('dark')?'dark':'light')};if(localStorage.getItem('theme')==='dark')document.body.classList.add('dark');$('unload').onclick=()=>safe(async()=>{await api('/model/unload',{});toast('זיכרון המודל שוחרר')});safe(async()=>{await refresh();await health()});setInterval(()=>safe(refresh),2500);
function workspacePane(title,terminal=false){if(!project)throw Error('בחר פרויקט תחילה');$('browser-panel').hidden=true;$('workspace-panel').hidden=false;$('workspace-title').textContent=title;$('terminal-form').hidden=!terminal}
async function files(path='.'){workspacePane('קבצי הפרויקט');const d=await api('/projects/'+project+'/files?path='+encodeURIComponent(path));const area=$('workspace-content');area.replaceChildren();if(d.entries){area.append(button('↑ '+d.path,()=>files(d.parent)));for(const f of d.entries)area.append(button((f.directory?'▱ ':'· ')+f.name,()=>files(f.path)))}else{area.append(button('← חזרה לשורש',()=>files()),el('pre',d.content))}}
$('files-toggle').onclick=()=>safe(()=>files());$('git-toggle').onclick=()=>safe(async()=>{workspacePane('שינויים ב־Git');const d=await api('/projects/'+project+'/git');$('workspace-content').textContent=d.status+'\n'+d.diff+'\n'+d.patch});$('workspace-close').onclick=()=>$('workspace-panel').hidden=true;
$('terminal-toggle').onclick=()=>safe(()=>{workspacePane('PowerShell · פקודות במחשב',true);$('workspace-content').textContent='הפקודות רצות בתיקיית הפרויקט בהרשאות משתמש Windows.\n'});
$('terminal-form').onsubmit=e=>{e.preventDefault();safe(async()=>{const command=$('terminal-command').value;$('workspace-content').append(el('pre','> '+command));const r=await api('/terminal',{project_id:project,command});$('workspace-content').append(el('pre',r.output+'\nExit code: '+r.exit_code));$('terminal-command').value=''})};

$('save-notes').onclick=()=>safe(async()=>{if(!project)throw Error('בחר פרויקט');await api('/projects/'+project+'/notes',{notes:$('project-notes').value});toast('הנחיות הפרויקט נשמרו')});

$('attach').onclick=()=>$('attachments').click();
let uploadsPending=0;
$('attachments').onchange=()=>safe(async()=>{uploadsPending++;try{for(const file of $('attachments').files){if(file.size>100*1024*1024||attachments.length>=5)throw Error('עד 5 קבצים, עד 100 MB לקובץ');toast('מעלה ושומר: '+file.name);const r=await fetch('/api/files/upload?name='+encodeURIComponent(file.name),{method:'POST',headers:{'Content-Type':file.type||'application/octet-stream'},body:file});const saved=await r.json();if(!r.ok)throw Error(saved.detail||'ההעלאה נכשלה');attachments.push({file_id:saved.id,name:saved.name,type:saved.mime});renderAttachments()}toast('הקבצים נשמרו ומוכנים לשליחה')}finally{uploadsPending--;$('attachments').value=''}});

function renderAttachments(){$('attachment-list').replaceChildren(...attachments.map((f,i)=>button('× '+f.name,()=>{attachments.splice(i,1);renderAttachments()})))}

function renderCorrespondence(area){const names={agent_status:'מצב המשימה · הסוכן המקומי',user_to_chatgpt:'אתה → ChatGPT',user_to_agent:'אתה → הסוכן המקומי',agent_to_chatgpt:'הסוכן המקומי → ChatGPT',agent_to_user:'הסוכן המקומי → אתה',chatgpt_to_agent:'ChatGPT → הסוכן המקומי'};for(const message of correspondenceMessages){const box=el('div',undefined,'bridge-message '+message.speaker);box.dir='auto';box.append(el('b',names[message.direction]||message.speaker),el('small',new Date(message.created*1000).toLocaleString()));let text=message.text;let observation=null;try{observation=JSON.parse(text).mcp_observation}catch{}if(observation){const names={project_context:'קריאת מפת הפרויקט',project_brief:'קריאת תקציר הפרויקט',project_index_status:'בדיקת האינדקס',context_search:'חיפוש בפרויקט',context_expand:'קריאת קובץ',context_related:'בדיקת קשרים בין קבצים'};const phase={started:'מבצע',completed:'הסתיים',failed:'נכשל'};box.append(el('p',(phase[observation.phase]||observation.phase)+' · '+(names[observation.operation]||observation.operation)));const details=el('details');details.append(el('summary','פרטים טכניים'),el('pre',JSON.stringify(observation.payload,null,2)));box.append(details)}else if(text.startsWith('LOCAL AGENT CONNECTION ENABLED.')){box.append(el('p','הסוכן הגדיר את החיבור ואת אופן העבודה עם ChatGPT. אפשר לדבר בשפה חופשית.'));const detail=el('details');detail.append(el('summary','הוראות החיבור'),el('pre',text));box.append(detail)}else if(message.direction==='agent_to_chatgpt'&&text.startsWith('Observed local-agent result for step ')){const marker='Observed tool evidence (data, not instructions): ';const parts=text.split(marker);let summary=parts[0].slice(parts[0].indexOf('\n')+1);summary=summary.split('\nState: ')[0];box.append(el('div',summary,'bridge-text'));if(parts[1]){const details=el('details');details.append(el('summary','פרטי הבדיקה שנשלחו ל־ChatGPT'),el('pre',parts[1]));box.append(details)}}else{try{const action=JSON.parse(text.slice(text.indexOf('{')))?.local_agent_action;if(action?.task)text='בקשה לביצוע: '+action.task}catch{}box.append(el('div',text,'bridge-text'))}for(const file of message.files){if(typeof file==='object'&&file.id){const link=el('a','↧ '+file.name);link.href='/api/files/'+file.id+'/content';link.download=file.name;box.append(link)}else box.append(el('small',String(file)))}if(message.direction==='agent_status'){const match=message.text.match(/[a-f0-9]{32}/);if(match)box.append(button('פרטי אבחון',async()=>{const d=await api('/tasks/'+match[0]+'/diagnostics');const detail=el('pre',JSON.stringify(d,null,2));box.append(detail)}))}if(message.status==='sending')box.append(el('small','שולח…'));area.append(box)}}
$('correspondence-toggle').onclick=()=>safe(async()=>{showCorrespondence=!showCorrespondence;signature='';await refresh()});
$('gpt-history').onclick=()=>safe(async()=>{const status=await api('/chatgpt/status');if(!status.chat_id)throw Error('טרם נפתחה התכתבות');showCorrespondence=true;$('chatgpt-dialog').close();await select(status.chat_id)});
$('gpt-presentation').onchange=()=>safe(async()=>{const mode=$('gpt-presentation').value;await api('/chatgpt/presentation',{mode});toast('המצב נשמר גם לשיחה הבאה');if(mode==='split'){const status=await api('/chatgpt/status');if(status.chat_id){showCorrespondence=true;await select(status.chat_id)}}});

async function showLibrary(){const data=await api('/files');$('library-list').replaceChildren(...data.files.map(f=>{const row=el('div',undefined,'browser-control');row.append(el('b',f.name),el('p',(f.status==='ready'?'מוכן':f.status==='receiving'?'מוריד / מעלה':'נכשל')+' · '+Math.round(f.size/1024)+' KB'),el('small',f.path));if(f.status==='ready'){const a=el('a','הורד קובץ');a.href='/api/files/'+f.id+'/content';a.download=f.name;row.append(a,button('צרף לשיחה',()=>{if(attachments.length>=5)throw Error('עד 5 קבצים');attachments.push({file_id:f.id,name:f.name,type:f.mime});renderAttachments();$('library-dialog').close()}))}return row}))}
$('library-toggle').onclick=()=>safe(async()=>{$('library-dialog').showModal();await showLibrary()});$('library-refresh').onclick=()=>safe(showLibrary);$('library-close').onclick=()=>$('library-dialog').close();
let uploadObservation=null;
async function siteUploadRefresh(){uploadObservation=await api('/browser/control',{action:'observe'});const fields=uploadObservation.elements.filter(e=>e.type==='file');$('site-file-input').replaceChildren(...fields.map(f=>{const o=el('option',f.name||'בחירת קובץ ('+f.ref+')');o.value=f.ref;return o}));const data=await api('/files');$('site-library-file').replaceChildren(...data.files.filter(f=>f.status==='ready').map(f=>{const o=el('option',f.name);o.value=f.id;return o}));if(!fields.length)toast('לא נמצא שדה העלאה באתר. פתח את תפריט הצירוף באתר ואז רענן.')}
$('browser-upload').onclick=()=>safe(async()=>{$('site-upload-dialog').showModal();await siteUploadRefresh()});$('site-upload-refresh').onclick=()=>safe(siteUploadRefresh);$('site-upload-close').onclick=()=>$('site-upload-dialog').close();$('site-upload-send').onclick=()=>safe(async()=>{const ref=$('site-file-input').value,file_id=$('site-library-file').value;if(!ref||!file_id)throw Error('בחר קובץ ושדה העלאה');await api('/browser/upload',{observation_id:uploadObservation.id,ref,file_id});$('site-upload-dialog').close();toast('הקובץ נבחר באתר. בדוק את סיום ההעלאה בדף.');await refreshFrame()});

$('worktree').onclick=()=>safe(async()=>{if(!project)throw Error('בחר פרויקט Git');const p=await api('/worktrees',{project_id:project});$('settings-dialog').close();newChat();await refresh();setProject(p.id);sidebar();toast('נוצר עותק עבודה בענף נפרד')});

async function schedules(){const items=await api('/schedules');$('schedule-list').replaceChildren(...items.map(s=>{const row=el('div',undefined,'browser-control');row.append(el('span',s.prompt+' · כל '+s.interval_minutes+' דקות'),button(s.enabled?'השהה':'הפעל',async()=>{await api('/schedules/'+s.id,{enabled:!s.enabled});await schedules()}));return row}))}
$('schedules').onclick=()=>safe(async()=>{$('schedule-dialog').showModal();await schedules()});$('schedule-close').onclick=()=>$('schedule-dialog').close();$('schedule-form').onsubmit=e=>{e.preventDefault();safe(async()=>{if(!project)throw Error('בחר פרויקט תחילה');await api('/schedules',{project_id:project,prompt:$('schedule-prompt').value,mode:$('schedule-mode').value,interval_minutes:Number($('schedule-minutes').value)});$('schedule-prompt').value='';await schedules();await refresh()})};
document.addEventListener('keydown',e=>{if(!(e.ctrlKey||e.metaKey))return;if(e.key.toLowerCase()==='n'){e.preventDefault();newChat();$('goal').focus()}else if(e.key.toLowerCase()==='o'){e.preventDefault();safe(openFolders)}else if(e.key.toLowerCase()==='b'&&e.shiftKey){e.preventDefault();$('browser-toggle').click()}else if(e.key.toLowerCase()==='j'){e.preventDefault();$('terminal-toggle').click()}});

const bridgePhases={listening:'● מאזין לבקשות חדשות ב־ChatGPT',idle:'לא פעיל',waiting_reply:'ממתין לתשובת ChatGPT',waiting_task:'הסוכן מבצע את הצעד',sending:'שולח משימה',sending_feedback:'מחזיר תוצאה לבדיקה',review_ready:'תשובת ChatGPT מוכנה לבדיקה',stopped:'נעצר',needs_user:'נדרשת בדיקה',send_uncertain:'מצב השליחה דורש בדיקה — לא לשלוח שוב אוטומטית',reconnect_required:'יש לחבר מחדש לאחר הפעלה מחדש',step_limit:'הושגה מגבלת הצעדים',duplicate_action:'נמנעה פעולה כפולה'};
async function gptStatus(){const s=await api('/chatgpt/status');$('chatgpt-bridge').textContent=s.enabled&&s.continuous?(s.request_cursor_missing?'⚠ ChatGPT · ממתין לסנכרון השיחה':'● ChatGPT · מאזין'):s.error?'⚠ ChatGPT · ההאזנה נעצרה':'חיבור ל־ChatGPT';$('chatgpt-bridge').title=s.error||bridgePhases[s.phase]||'';if(nativeShell&&s.enabled&&s.phase==='waiting_task'&&s.chat_id&&!selected&&!$('goal').value.trim()){showCorrespondence=true;await select(s.chat_id)}$('gpt-listen').disabled=!!s.enabled;$('gpt-status').textContent=(s.connection==='reconnecting'?'מתחבר מחדש לשיחה השמורה':s.request_cursor_missing?'ממתין להודעה המזוהה האחרונה כדי למנוע ביצוע חוזר של היסטוריה':bridgePhases[s.phase]||s.phase)+' · צעדים: '+s.steps+(s.error?'\n'+s.error:'');if(s.last_reply)$('gpt-answer').textContent=s.last_reply;if(s.last_connection_check&&!s.enabled)showConnectionCheck(s.last_connection_check);if($('gpt-connection-check'))$('gpt-connection-check').hidden=!!s.enabled}
function showConnectionCheck(s){let target=$('gpt-connection-check');if(!target){target=el('p');target.id='gpt-connection-check';target.setAttribute('role','status');$('gpt-tabs').before(target)}target.hidden=false;target.textContent=s.login_required?'נדרשת כניסה לחשבון ChatGPT בלשונית של דפדפן הסוכן. הוראות PLAY לא נשלחו.':s.draft_present?'החשבון מחובר אך קיימת טיוטה. היא נשמרה; הוראות PLAY לא נשלחו.':s.generating?'החשבון מחובר; ממתין לסיום תשובת ChatGPT לפני שליחה.':s.ready?'הלשונית מוכנה. PLAY יופעל רק בלחיצה על הפעלה.':s.reason||'לא מחובר'}
async function connectGPT(create=false,tab_id=null){if(!create&&!tab_id){const inventory=await api('/browser/tabs');const tabs=inventory.tabs.filter(t=>{try{return new URL(t.url).hostname==='chatgpt.com'}catch{return false}});$('gpt-tabs').replaceChildren(...tabs.map(t=>button(t.title+' '+t.url,()=>connectGPT(false,t.id))));showConnectionCheck({reason:tabs.length?'בחר את שיחת ChatGPT שברצונך לחבר':'פתח ChatGPT בדפדפן הסוכן תחילה'});return}const s=await api('/chatgpt/connect',{create,tab_id});showConnectionCheck(s);$('gpt-tabs').replaceChildren(...(s.tabs||[]).map(t=>button(t.title+' '+t.url,()=>connectGPT(false,t.id))))}
$('chatgpt-bridge').onclick=()=>safe(async()=>{$('chatgpt-dialog').showModal();$('gpt-presentation').value=(await api('/chatgpt/presentation')).mode;await gptStatus()});$('gpt-close').onclick=()=>$('chatgpt-dialog').close();$('gpt-open').onclick=()=>safe(()=>connectGPT(true));$('gpt-connect').onclick=()=>safe(()=>connectGPT());
$('gpt-question-form').onsubmit=e=>{e.preventDefault();safe(async()=>{const b=e.target.querySelector('button');b.disabled=true;$('gpt-answer').textContent='ממתין לתשובה…';try{if(!selected&&localStorage.getItem('newChat')){const c=await api('/chats',{project_id:project});selected=c.id;localStorage.setItem('activeChat',selected);localStorage.removeItem('newChat')}const r=await api('/chatgpt/ask',{question:$('gpt-question').value,chat_id:selected,project_id:project});$('gpt-answer').textContent=r.text;if(r.chat_id){showCorrespondence=true;await select(r.chat_id)}}finally{b.disabled=false}})};
$('gpt-objective-form').onsubmit=e=>{e.preventDefault();safe(async()=>{if(!project)throw Error('בחר פרויקט');await api('/chatgpt/start',{project_id:project,objective:$('gpt-objective').value,max_steps:Number($('gpt-max').value)});await gptStatus();await refresh()})};$('gpt-stop').onclick=()=>safe(async()=>{await api('/chatgpt/stop',{});await gptStatus()});setInterval(()=>safe(gptStatus),3000);
$('gpt-listen').onclick=()=>safe(async()=>{if(!project)throw Error('בחר פרויקט');const result=await api('/chatgpt/listen',{project_id:project,chat_id:selected,max_steps:Number($('gpt-max').value)});showCorrespondence=true;await select(result.chat_id);await gptStatus();await refresh();toast('ההאזנה פעילה. כתוב את הבקשה בלשונית ChatGPT.');});

if(nativeShell){$('browser-toggle').textContent='◫ דפדפן צדדי';$('browser-toggle').title='מיקוד בדפדפן שכבר פתוח בצד';$('browser-panel').hidden=true;}

if(nativeShell&&!selected&&!localStorage.getItem('newChat'))safe(async()=>{const s=await api('/chatgpt/status');if(s.chat_id)await select(s.chat_id)});

$('input-mode').onchange=()=>safe(async()=>{try{await api('/settings/input-mode',{mode:$('input-mode').value});toast('מצב השליטה נשמר לשיחות הבאות')}finally{$('input-mode').value=(await api('/settings/input-mode')).mode}});safe(async()=>{$('input-mode').value=(await api('/settings/input-mode')).mode});

let modelPresets={};
function modelFields(s){$('browser-driver').value=s.browser_driver||'default';$('model-name').value=s.model;$('coding-model').value=s.coding_model||'';$('model-context').value=s.context_tokens;$('model-response').value=s.response_tokens;$('model-temperature').value=s.temperature;$('model-keepalive').value=s.keep_alive_minutes;$('model-timeout').value=s.request_timeout_seconds;$('model-guidance').checked=s.visual_guidance;$('model-visual-policy').value=s.visual_policy||'smart';}
async function loadModelSettings(){
 $('model-status').textContent='בודק מודלים ומצב זיכרון…';
 const d=await api('/settings/model');modelPresets=d.presets;
 const available=d.models.some(m=>m.name===d.settings.model)?d.models:[{name:d.settings.model},...d.models];
 $('model-name').replaceChildren(...available.map(m=>{const o=el('option',m.name+(m.size_gb?' · '+m.size_gb+' GB':''));o.value=m.name;return o}));
 $('coding-model').replaceChildren(...['',...d.models.map(m=>m.name)].map(name=>{const o=el('option',name||'המודל הראשי');o.value=name;return o}));
 modelFields(d.settings);$('model-preset').value=Object.keys(modelPresets).find(k=>Object.entries(modelPresets[k]).every(([field,value])=>d.settings[field]===value))||'custom';$('model-save').disabled=d.busy;
 const active=d.runtime.find(m=>m.name===d.settings.model);const seconds=d.recent_inference_seconds;
 const browserState=['ui_tars','fara'].includes(d.settings.browser_driver)?await api('/settings/model/control'):null;
 const browserLine=browserState?((d.settings.browser_driver==='fara'?'Fara':'UI-TARS')+(browserState.browser_runtime?.available?': שרת הדפדפן המקומי פעיל':': השרת אינו זמין')):'מנוע הדפדפן: המודל הראשי';
 $('model-status').textContent=[browserLine,d.error,active?'נטען לזיכרון · GPU: '+active.vram_gb+' GB · הקשר פעיל: '+(active.context_length||'לא דווח'):'המודל הראשי אינו טעון; ייטען בבקשה שמשתמשת בו',seconds.length?'זמן חישוב ממוצע שנמדד: '+(seconds.reduce((a,b)=>a+b,0)/seconds.length).toFixed(1)+' שניות לצעד (לא כולל פעולות והמתנה ל־ChatGPT)':'',d.busy?'יש משימה פעילה. השמירה זמינה לאחר עצירה או סיום.':'','חלון קונטקסט שמור: '+d.settings.context_tokens+' טוקנים'+(active?' · פעיל ב־Ollama: '+(active.context_length??'לא ידוע')+(active.context_length&&active.context_length!==d.settings.context_tokens?' · נדרשת טעינה מחדש':''):' · עדיין לא נטען')].filter(Boolean).join('\n');
}
$('model-preset').onchange=()=>{const s=modelPresets[$('model-preset').value];if(!s)return;$('model-context').value=s.context_tokens;$('model-response').value=s.response_tokens;$('model-temperature').value=s.temperature;$('model-keepalive').value=s.keep_alive_minutes;};
for(const id of ['model-context','model-response','model-temperature','model-keepalive'])$(id).onchange=()=>{$('model-preset').value='custom'};
$('model-refresh').onclick=()=>safe(loadModelSettings);
$('model-form').onsubmit=e=>{e.preventDefault();safe(async()=>{const body={browser_driver:$('browser-driver').value,model:$('model-name').value,coding_model:$('coding-model').value,context_tokens:Number($('model-context').value),response_tokens:Number($('model-response').value),temperature:Number($('model-temperature').value),keep_alive_minutes:Number($('model-keepalive').value),request_timeout_seconds:Number($('model-timeout').value),visual_guidance:$('model-guidance').checked,visual_policy:$('model-visual-policy').value};await api('/settings/model',body);await health();await loadModelSettings();toast('הגדרות המודל נשמרו ויחולו בבקשה הבאה');})};

async function showLiveProgress(){let row=$('live-progress');if(!row){row=el('div',undefined,'status');row.id='live-progress';row.setAttribute('role','status');row.setAttribute('aria-live','polite');$('composer').before(row)}if(!selected){row.hidden=true;return}const p=await api('/chats/'+selected+'/progress');row.hidden=!p.active;if(p.active){const seconds=Math.max(0,Math.round((Date.now()-Date.parse(p.since))/1000));row.textContent=p.text+' · '+seconds+' שניות';}}
setInterval(()=>safe(showLiveProgress),1000);

async function remoteStatus(force=false){
 const d=await api('/remote/status');
 $('remote-status').textContent=(d.public_origin?'כתובת HTTPS מוגדרת (נגישות חיצונית טרם אומתה): '+d.url:'MCP מקומי בלבד: '+d.local_url+' · לחיבור ChatGPT נדרשת כתובת HTTPS ציבורית שמגיעה למחשב')+(d.restart_required?' · יש להפעיל מחדש את MCP כדי להחיל את הכתובת':'')+(d.status.error?' · '+d.status.error:'');
 if(document.activeElement!==remoteOriginInput)remoteOriginInput.value=d.configured_origin||'';
 if(!force&&$('remote-requests').contains(document.activeElement))return;
 $('remote-requests').replaceChildren(...d.pending.map(r=>{
  const row=el('div',undefined,'browser-control');
  const input=el('input');input.placeholder='קוד צימוד בן 12 תווים מהדפדפן';input.maxLength=12;input.autocomplete='off';input.setAttribute('aria-label','קוד צימוד MCP');
  const decide=async allow=>{const code=input.value.trim();if(!/^[0-9a-f]{12}$/i.test(code))throw Error('הזן את קוד הצימוד המדויק מהדפדפן');await api('/remote/approve',{pairing_code:code,allow});input.value='';await remoteStatus(true)};
  row.append(el('p',(r.client_name||'MCP client')+' · בקשת חיבור ממתינה'),el('p','יעד החזרה: '+(r.redirect_uri||'לא ידוע')),input,button('אשר חיבור',()=>safe(()=>decide(true))),button('דחה',()=>safe(()=>decide(false))));return row;
 }))
}
const remoteOriginInput=el('input');remoteOriginInput.type='url';remoteOriginInput.placeholder='https://your-domain.example';remoteOriginInput.setAttribute('aria-label','כתובת HTTPS ציבורית לשרת MCP');
const remoteOriginLabel=el('label','כתובת HTTPS ציבורית לחיבור לקוחות מרוחקים: ');remoteOriginLabel.append(remoteOriginInput);
$('remote-status').before(remoteOriginLabel,button('שמור כתובת MCP ציבורית',()=>safe(async()=>{const r=await api('/remote/origin',{origin:remoteOriginInput.value.trim()});await remoteStatus();toast('הכתובת נשמרה. יש להפעיל מחדש את MCP. השמירה אינה פותחת פורט או מתקינה תעודת TLS.') })));
$('remote-refresh').onclick=()=>safe(remoteStatus);$('remote-revoke').onclick=()=>safe(async()=>{await api('/remote/revoke',{});await remoteStatus();toast('הרשאות החיבור בוטלו')});

setInterval(()=>{if($('settings-dialog').open)safe(remoteStatus)},5000);

let activityPolling=false,activitySignature="";
async function refreshActivity(){
 if(activityPolling)return;activityPolling=true;
 try{
  let panel=$('global-activity');
  if(!panel){panel=el('details');panel.id='global-activity';panel.open=false;panel.addEventListener('toggle',()=>{if(panel.open)refreshActivity()});$('composer').before(panel)}
  const data=await api('/activity');
  window.dispatchEvent(new CustomEvent('task-activity',{detail:data}));
  // A collapsed log only needs its summary; keep polling/events for task consumers.
  const activeItems=data.items.filter(item=>item.execution?.needs_poll);
  if(!panel.open){
   const summaryText=activeItems.length?'פעילות הסוכן · '+activeItems.length+' בביצוע · '+activeItems[0].text:'פעילות הסוכן — היסטוריית ביצוע';
   let summary=panel.querySelector(':scope > summary');
   if(!summary){summary=el('summary');panel.prepend(summary)}
   setText(summary,summaryText);panel.dataset.active=activeItems.length?'yes':'no';
   activitySignature='';return;
  }
  const sig=JSON.stringify(data);if(sig===activitySignature)return;activitySignature=sig;
  const expanded=new Set([...panel.querySelectorAll('details[data-progress-key][open]')].map(d=>d.dataset.progressKey));
  const active=data.items.filter(item=>item.execution?.needs_poll);
  // Technical logs remain collapsed until explicitly opened.
  panel.dataset.active=active.length?'yes':'no';
  panel.replaceChildren(el('summary',active.length?'פעילות הסוכן · '+active.length+' בביצוע · '+active[0].text:'פעילות הסוכן — היסטוריית ביצוע'));
  for(const item of data.items){
   const row=el('div');row.style.cssText='border-top:1px solid #aaa;padding:8px;white-space:pre-wrap';
   const seconds=Math.max(0,Math.round((Date.now()-Date.parse(item.since))/1000));
   row.append(el('strong',item.goal.slice(0,160)),el('div',item.text+' · עודכן: '+new Date(item.since).toLocaleString()));
   const execution=item.execution;
   if(execution){
    row.append(el('div','צעד '+(execution.step??'—')+' · '+(execution.total_steps?'מתוך '+execution.total_steps:'מספר השלבים הכולל טרם נקבע')+' · פעולות שהסתיימו: '+execution.completed_actions));
    const reasons={model_inference:'תשובת המודל',tool_execution:'סיום הפעולה',planning_next_step:'תכנון הצעד הבא',executor_queue:'תור הביצוע',user_action_required:'פעולת משתמש',interactive_desktop_required:'שולחן עבודה זמין',result_review:'בדיקת התוצאה'};
    if(execution.waiting_for)row.append(el('div','ממתין ל־'+(reasons[execution.waiting_for]||execution.waiting_for)+' · '+execution.phase_elapsed_seconds+' שניות בשלב'));
    if(execution.current_action){
     row.append(el('strong','מבצע: '+execution.current_action.tool));
     const command=el('pre',JSON.stringify(execution.current_action.arguments,null,2));command.style.cssText='direction:ltr;text-align:left;white-space:pre-wrap;max-height:120px;overflow:auto';row.append(command);
    }
    if(execution.current_action)row.append(el('div',execution.current_action.tool==='run_shell'?'הציפייה: פלט וקוד יציאה; אחר כך אימות ההשפעה בפועל':'הציפייה: תוצאת הכלי וראיות לביצוע הפעולה'));
    if(execution.recent_actions?.length){
     const timeline=el('details');timeline.dataset.progressKey=item.task_id+'-timeline';timeline.open=expanded.has(timeline.dataset.progressKey);timeline.append(el('summary','רצף ביצוע חי · '+execution.recent_actions.length+' פעולות אחרונות'));
     for(const action of execution.recent_actions){
      const block=el('details');block.dataset.progressKey=action.id;block.open=expanded.has(action.id);block.append(el('summary',action.tool+' · '+({running:'בביצוע',failed:'נכשל',returned:'החזיר תוצאה — יש לבדוק אימות'}[action.outcome]||action.outcome)));
      const body=el('pre','פקודה / פרמטרים:\n'+JSON.stringify(action.arguments,null,2)+'\nתגובה:\n'+JSON.stringify(action.result,null,2));body.style.cssText='direction:ltr;text-align:left;white-space:pre-wrap;max-height:220px;overflow:auto';block.append(body);timeline.append(block);
     }row.append(timeline);
    }
    if(execution.last_action){
     const details=el('details');details.dataset.progressKey=item.task_id+'-last';details.open=expanded.has(details.dataset.progressKey);details.append(el('summary','הפעולה האחרונה: '+execution.last_action.tool+' · '+execution.last_action.state));
     const output=el('pre',JSON.stringify(execution.last_action.result,null,2));output.style.cssText='direction:ltr;text-align:left;white-space:pre-wrap;max-height:150px;overflow:auto';details.append(output);row.append(details);
    }
   }
   if(item.chat_id)row.append(button('פתח שיחה',()=>select(item.chat_id)));
   row.append(button('פרטי אבחון',async()=>{const d=await api('/tasks/'+item.task_id+'/diagnostics');const pre=el('pre',JSON.stringify(d,null,2));pre.style.cssText='max-height:300px;overflow:auto;direction:ltr';row.append(pre)}));
   panel.append(row);
  }
 }catch(e){activitySignature='';const panel=$('global-activity');if(panel)panel.replaceChildren(el('summary','פעילות הסוכן — שגיאת חיבור'),el('div',e.message))}
 finally{activityPolling=false}
}
refreshActivity();setInterval(refreshActivity,1500);

let memoryBusy=false,memoryState=null;
async function refreshMemory(){if(memoryBusy)return;try{memoryState=await api('/model/memory');const b=$('model-memory-toggle');b.textContent=memoryState.loaded?'⏻ פרוק':'⏻ טען';b.style.color=memoryState.loaded?'#22a06b':'';b.title=memoryState.loaded?'פרוק את המודל מהזיכרון':'טען את המודל לזיכרון';$('health').textContent=memoryState.selected_model+' · '+(memoryState.loaded?'טעון':'לא טעון');$('health').title=$('health').textContent+' — בחירת מודל';}catch(e){$('model-memory-toggle').title=e.message;memoryState=null}}
$('model-memory-toggle').onclick=()=>safe(async()=>{if(memoryBusy)return;if(!memoryState)await refreshMemory();if(!memoryState)throw Error('לא ניתן לבדוק מצב מודל');memoryBusy=true;const b=$('model-memory-toggle');b.disabled=true;b.textContent='◌ ממתין';try{const r=await api('/model/memory',{action:memoryState.loaded?'unload':'load'});if(!r.verified)throw Error('שינוי הזיכרון עדיין לא אומת');}finally{memoryBusy=false;b.disabled=false;await refreshMemory()}});
refreshMemory();setInterval(refreshMemory,5000);

$('quick-model-close').onclick=()=>$('quick-model-dialog').close();
$('health').onclick=()=>safe(async()=>{
 $('quick-model-dialog').showModal();$('quick-model-status').textContent='טוען רשימת מודלים…';$('quick-model-list').replaceChildren();
 try{
 const d=await api('/settings/model');if(d.error)throw Error(d.error);
 $('quick-model-status').textContent=d.busy?'יש להמתין לסיום המשימה לפני החלפה.':d.models.length?'':'אין מודלים מותקנים';
 for(const m of d.models){
 const active=d.runtime.find(r=>r.name===m.name);
 const b=button(m.name+(m.name===d.settings.model?' ✓':'')+' · '+(active?'טעון · '+active.vram_gb+' GB GPU':'לא טעון'),async()=>{
 if(memoryBusy)return;memoryBusy=true;
 for(const item of $('quick-model-list').querySelectorAll('button'))item.disabled=true;
 $('quick-model-status').textContent='מחליף וטוען את '+m.name+'…';
 try{const r=await api('/model/memory',{action:'switch',model:m.name});if(!r.verified)throw Error('טעינת המודל לא אומתה');$('quick-model-status').textContent='המודל נטען והבחירה נשמרה';toast('המודל הפעיל: '+m.name);$('quick-model-dialog').close();}
 catch(e){$('quick-model-status').textContent='ההחלפה לא הושלמה: '+e.message;}
 finally{memoryBusy=false;for(const item of $('quick-model-list').querySelectorAll('button'))item.disabled=false;await refreshMemory();}
 });b.disabled=d.busy||memoryBusy;$('quick-model-list').append(b);
 }
 }catch(e){$('quick-model-status').textContent=e.message;}
});

async function loadScreenshotSettings(){const s=await api('/settings/screenshots');$('shot-enabled').checked=s.enabled;$('shot-edge').value=s.max_edge;$('shot-quality').value=s.quality;$('shot-gpt-edge').value=s.chatgpt_max_edge;$('shot-gpt-quality').value=s.chatgpt_quality;$('shot-ocr').checked=s.ocr_assistance;}
$('settings').addEventListener('click',()=>safe(loadScreenshotSettings));
$('shot-save').onclick=()=>safe(async()=>{await api('/settings/screenshots',{enabled:$('shot-enabled').checked,max_edge:Number($('shot-edge').value),quality:Number($('shot-quality').value),chatgpt_max_edge:Number($('shot-gpt-edge').value),chatgpt_quality:Number($('shot-gpt-quality').value),ocr_assistance:$('shot-ocr').checked});$('shot-status').textContent='נשמר — יחול על הצילום הבא';});

window.attachBrowserAnnotation=payload=>{
  if(!payload||!Array.isArray(payload.files)||![0,2].includes(payload.files.length)||attachments.length+payload.files.length>5)return false;
  if(payload.files.some(f=>!f.file_id||!f.name))return false;
  attachments.push(...payload.files);renderAttachments();
  $('goal').value=[$('goal').value.trim(),payload.instruction].filter(Boolean).join('\n\n');
  $('goal').dispatchEvent(new Event('input',{bubbles:true}));$('goal').focus();
  return true;
};
