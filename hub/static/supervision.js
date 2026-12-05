/* Durable objective supervisor; UI and MCP share the same Hub state. */
(()=>{
  const trigger=el('button','פיקוח ביצוע');trigger.type='button';trigger.id='execution-supervision-open';
  document.querySelector('#sidebar').insertBefore(trigger,document.querySelector('#schedules'));
  const dialog=el('dialog');dialog.dir='rtl';dialog.id='execution-supervision-dialog';
  const body=el('section');const title=el('h2','פיקוח על ביצוע משימת־על');
  const close=el('button','סגור');close.onclick=()=>dialog.close();
  dialog.append(title,body,close);document.body.append(dialog);
  const field=(label,type,value)=>{const wrap=el('label',label),input=el('input');input.type=type;if(type==='checkbox')input.checked=!!value;else input.value=value??'';wrap.append(input);return {wrap,input}};
  const selectField=(label,rows)=>{const wrap=el('label',label),input=el('select');for(const [v,t] of rows){const o=el('option',t);o.value=v;input.append(o)}wrap.append(input);return {wrap,input}};
  const path=id=>'/chats/'+encodeURIComponent(id)+'/supervision';
  let opened=null;
  async function render(id){
    const v=await api(path(id));if(opened!==id||!dialog.open)return;
    body.replaceChildren();
    const s=v.state,plan=v.plan;
    body.append(el('p',s.state+' · '+(s.reason||'לא הוגדר יעד')),el('p','חיבור: '+(v.connection.url||'כתובת שיחה טרם נשמרה')));
    if(plan){
      body.append(el('h3','היעד המקורי'),el('p',plan.goal));
      const steps=el('ul');for(const step of plan.steps)steps.append(el('li',((s.verified_steps||[]).includes(step.id)?'✓ ':'○ ')+step.objective));body.append(steps);
      body.append(el('p','קריטריונים פתוחים: '+(s.missing_criteria||[]).join(', ')),el('p','משובים: '+s.total_feedback+'/'+s.max_feedback));
      if(s.pending_feedback)body.append(el('p','משוב ממתין לאימות מסירה. אין לשלוח שוב באופן אוטומטי.'));
    }
    const form=el('form');
    const fields={enabled:field('פיקוח פעיל','checkbox',s.enabled),automatic_feedback:field('אפשר משוב אוטומטי לשיחה המקושרת','checkbox',s.automatic_feedback),idle_seconds:field('השהיית חוסר פעילות (שניות)','number',s.idle_seconds||30),max_no_progress:field('משובים מרביים ללא התקדמות','number',s.max_no_progress||3),max_feedback:field('מגבלת משובים כוללת','number',s.max_feedback||20),remind_index:field('תזכורת לעדכון האינדקס הקיים','checkbox',s.remind_index??true),remind_checkpoint:field('תזכורת לעדכון נקודת המשך','checkbox',s.remind_checkpoint??true)};
    for(const [k,min,max] of [['idle_seconds',10,3600],['max_no_progress',1,10],['max_feedback',1,100]]){fields[k].input.min=min;fields[k].input.max=max;fields[k].input.required=true}
    if(!plan)fields.enabled.input.checked=true;
    if(s.state==='done')fields.enabled.input.disabled=true;
    for(const f of Object.values(fields))form.append(f.wrap);
    let request,anchor,criteria;
    if(!plan){
      body.append(el('p','ניתן להגדיר יעד גם באמצעות MCP. יש לבחור בקשה מקורית ומשימה קיימת ולהגדיר תנאי קבלה מבוססי תוצאות.'));
      request=selectField('בקשה מקורית',v.requests.map(r=>[r.id,r.text.slice(0,140)]));
      anchor=selectField('משימת עוגן',v.tasks.map(t=>[t.id,t.goal.slice(0,120)+' · '+t.state]));
      criteria=el('textarea');criteria.rows=9;criteria.required=true;
      criteria.placeholder='מערך JSON של steps ו-completion_criteria לפי חוזה V2; ניתן לבקש מהצ׳אט להכין דרך MCP.';
      form.append(request.wrap,anchor.wrap,el('label','תוכנית ותנאי קבלה (JSON)'),criteria);
    }
    const save=el('button',plan?'שמור הגדרות':'התחל פיקוח');save.type='submit';form.append(save);
    form.onsubmit=e=>{e.preventDefault();safe(async()=>{
      if(opened!==id||selected!==id)throw Error('השיחה שנבחרה השתנתה');
      const data=Object.fromEntries(Object.entries(fields).map(([k,f])=>[k,f.input.type==='checkbox'?f.input.checked:Number(f.input.value)]));
      if(data.automatic_feedback&&!s.automatic_feedback&&!confirm('לאפשר שליחת משוב אוטומטי מוגבל לכתובת השיחה השמורה, רק לאחר בקשת המשך מפורשת מהצ׳אט?'))return;
      if(plan){if(s.state==='done')delete data.enabled;await api(path(id)+'/settings',{expected_revision:s.revision,...data})}
      else{const raw=JSON.parse(criteria.value);const original=v.requests.find(r=>r.id===request.input.value);if(!original||!anchor.input.value)throw Error('נדרשות בקשה ומשימת עוגן');delete data.enabled;await api(path(id)+'/start',{request_message_id:original.id,plan:{...raw,task_id:anchor.input.value,goal:original.text,version:1},...data})}
      await render(id);toast('הגדרות הפיקוח נשמרו');
    })};
    body.append(form);
    body.append(button('רענן מצב',()=>safe(()=>render(id))));
  }
  trigger.onclick=()=>safe(async()=>{if(!selected){toast('בחר שיחה תחילה');return}opened=selected;dialog.showModal();await render(opened)});
})();
