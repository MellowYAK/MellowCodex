/* Durable objective supervisor; UI and MCP share the same Hub state. */
(()=>{
  let editorStrings={},editorLang='en';
  const tr=i=>editorStrings['supervision.editor.'+String(i).padStart(3,'0')]||'';
  const localeSnapshot=JSON.parse(document.getElementById('supervisor-workspace-catalog')?.textContent||'{}');
  const uiLanguage=()=>{const l=(document.documentElement.lang||'en').split('-')[0];return ['he','ru','en'].includes(l)?l:'en'};
  const trigger=el('button',localeSnapshot[uiLanguage()]?.['supervision.workspace.nav']||'');trigger.type='button';
  trigger.readLocale=async l=>{const data=localeSnapshot[l];if(data?.['supervision.workspace.nav']&&data?.['supervision.editor.001'])return data;return await api('/context/catalog/'+l)};trigger.id='execution-supervision-open';
  // shell.js moves schedules into a nested details menu before this script.
  // Anchor to the stable visible new-chat button, not the moved descendant.
  const sidebar=document.getElementById('sidebar'),newChat=document.getElementById('new-chat');
  if(newChat&&newChat.parentElement===sidebar)newChat.after(trigger);
  else if(sidebar)sidebar.prepend(trigger);
  else throw Error('Supervisor sidebar unavailable');
  const editorPage=el('section');editorPage.hidden=true;editorPage.className='sv-workspace sv-editor';editorPage.id='execution-supervision-editor';
  const body=el('section',undefined,'sv-editor-body');const title=el('h1');
  const close=el('button');close.type='button';close.onclick=()=>closeEditor(true);
  const heading=el('div',undefined,'sv-heading');heading.append(title,close);editorPage.append(heading,body);const workarea=document.querySelector('.workarea'),chatColumn=workarea?.querySelector('.chat-column');if(chatColumn)workarea.insertBefore(editorPage,chatColumn);else document.body.append(editorPage);
  const field=(label,type,value)=>{const wrap=el('label',label),input=el('input');input.type=type;if(type==='checkbox')input.checked=!!value;else input.value=value??'';wrap.append(input);return {wrap,input}};
  const selectField=(label,rows)=>{const wrap=el('label',label),input=el('select');for(const [v,t] of rows){const o=el('option',t);o.value=v;input.append(o)}wrap.append(input);return {wrap,input}};
  const path=id=>'/chats/'+encodeURIComponent(id)+'/supervision';
  let opened=null,dirty=false,newPlan=false;
  function closeEditor(back=false){
    if(editorPage.hidden)return true;
    if(dirty&&!confirm(tr(107)))return false;
    editorPage.hidden=true;opened=null;dirty=false;newPlan=false;
    if(chatColumn){chatColumn.hidden=false;chatColumn.style.removeProperty('display')}
    trigger.classList.remove('sv-nav-active');trigger.setAttribute('aria-pressed','false');
    if(back)safe(()=>trigger.showDashboard?.());
    return true
  }
  trigger.editorOpen=()=>!editorPage.hidden;trigger.closeEditor=closeEditor;
  for(const id of ['new-chat','chats','projects'])document.getElementById(id)?.addEventListener('click',e=>{
    if(id==='projects'&&!e.target.closest('.project-chat'))return;
    if(!closeEditor(false)){e.preventDefault();e.stopImmediatePropagation()}
  },true);
  async function render(id){
    const v=await api(path(id));if(opened!==id||selected!==id||editorPage.hidden)return;
    body.replaceChildren();
    const s=v.state,plan=newPlan?null:v.plan;
    const terminal=['done','cancelled','deleted'].includes(s.state);
    const connection=v.connection||{};
    const lifecycle=el('section');
    lifecycle.append(el('h3',tr(3)),
      el('p',(s.enabled?tr(4):tr(5))+' · '+(s.state||tr(6))+' · '+(s.reason||'')),
      el('p',tr(7)+(connection.url||tr(8))),
      el('p',tr(9)+(connection.feedback_connection||connection.state||connection.status||(connection.url?tr(10):tr(11)))),
      el('p',tr(12)));
    if(plan){
      lifecycle.append(el('p',tr(23)+(s.review_provider==='chatgpt'?tr(24):tr(25))),
        el('p',tr(26)+(s.automatic_feedback?tr(27):tr(28))),
        el('p',tr(29)+(s.total_feedback||0)+' / '+s.max_feedback));
      const delivery=s.pending_feedback?tr(30):
        s.last_feedback_receipt?tr(31):tr(32);
      lifecycle.append(el('p',tr(33)+delivery));
      if(s.last_feedback_at)lifecycle.append(el('p',tr(34)+new Date(s.last_feedback_at*1000).toLocaleString()));
      if(s.last_error)lifecycle.append(el('p',tr(35)+s.last_error));
      if(!terminal){
        const toggle=button(s.enabled?tr(36):tr(37),()=>safe(async()=>{
          if(opened!==id||selected!==id||!lifecycle.isConnected)throw Error(tr(14));
          if(dirty&&!confirm(tr(38)))return;
          if(!s.enabled&&!confirm(tr(39)))return;
          await api(path(id)+'/lifecycle',{expected_revision:s.revision,operation:s.enabled?'pause':'resume',user_confirmed:true});
          dirty=false;await render(id);
        }));
        if(!s.enabled&&s.pending_feedback)toggle.disabled=true;
        lifecycle.append(toggle);
      }
    }
    if(plan&&s.state!=='deleted'){
      for(const [operation,label] of [['cancel',tr(40)],['delete',tr(41)]]){
        if(operation==='cancel'&&terminal)continue;
        const control=button(label,()=>safe(async()=>{
          if(opened!==id||selected!==id||!lifecycle.isConnected)throw Error(tr(14));
          if(!confirm(label+tr(42)))return;
          await api(path(id)+'/lifecycle',{expected_revision:s.revision,operation,user_confirmed:true});
          dirty=false;await render(id);
        }));
        control.disabled=!!s.pending_feedback;
        lifecycle.append(control);
      }
    }
    body.append(lifecycle);
    if(plan){
      body.append(el('h3',tr(50)),el('p',plan.goal));
      const steps=el('ul');for(const step of plan.steps)steps.append(el('li',((s.verified_steps||[]).includes(step.id)?'✓ ':'○ ')+step.objective));body.append(steps);
      body.append(el('p',tr(51)+(s.missing_criteria||[]).join(', ')),el('p',tr(52)+s.total_feedback+'/'+s.max_feedback));
      if(s.pending_feedback)body.append(el('p',tr(53)));
      if(s.guidance)body.append(el('h3',tr(54)),el('p',s.guidance));
      if(terminal){
        body.append(button(tr(55),()=>safe(async()=>{newPlan=true;dirty=true;await render(id)})));
        return;
      }
      const editor=el('section');
      editor.append(el('h2',tr(56)));
      const draft=JSON.parse(JSON.stringify(plan));
      draft.version+=1;
      for(const step of draft.steps)step.plan_version=draft.version;
      const edits=el('section');
      const drawSteps=()=>{
        edits.replaceChildren();
        for(const step of draft.steps){
          const line=el('section');
          const objective=field(tr(57)+step.id,'text',step.objective);
          objective.input.oninput=()=>{step.objective=objective.input.value;dirty=true};
          const remove=button(tr(58)+step.id,()=>{
            if(draft.steps.length<=1)return;
            if(!confirm(tr(59)))return;
            draft.steps=draft.steps.filter(x=>x.id!==step.id);
            for(const other of draft.steps)other.dependencies=other.dependencies.filter(x=>x!==step.id);
            dirty=true;drawSteps();
          });
          remove.disabled=draft.steps.length<=1||!!s.pending_feedback;
          objective.input.disabled=!!s.pending_feedback;
          line.append(objective.wrap,remove);edits.append(line);
        }
      };
      drawSteps();
      const saveEdit=button(tr(60),()=>safe(async()=>{
        if(opened!==id||selected!==id||!editor.isConnected)throw Error(tr(14));
        if(!confirm(tr(61)))return;
        await api(path(id)+'/plan-edit',{expected_revision:s.revision,plan:draft,user_confirmed:true});
        dirty=false;await render(id);
      }));
      saveEdit.disabled=!!s.pending_feedback;
      editor.append(edits,saveEdit,el('p',tr(62)));
      body.append(editor);
      const provider=s.review_provider||'local';
      const providerPanel=el('section');
      providerPanel.append(el('h3',tr(63)));
      const providerChoice=selectField(tr(64),[['local',tr(25)],['chatgpt',tr(65)]]);
      providerChoice.input.value=provider;
      const rolePrompt=el('textarea');rolePrompt.rows=2;rolePrompt.maxLength=1200;
      rolePrompt.value=s.review_role_prompt||'';rolePrompt.placeholder=tr(66);
      providerPanel.append(providerChoice.wrap,rolePrompt);
      const saveProvider=button(tr(67),()=>safe(async()=>{
        if(opened!==id||selected!==id)throw Error(tr(68));
        await api(path(id)+'/provider',{expected_revision:s.revision,provider:providerChoice.input.value,role_prompt:rolePrompt.value});
        dirty=false;await render(id);
      }));
      providerPanel.append(saveProvider);
      providerPanel.addEventListener('input',()=>{dirty=true});
      if(!s.enabled||s.pending_feedback){providerChoice.input.disabled=true;rolePrompt.disabled=true;saveProvider.disabled=true}
      if(provider==='chatgpt'){
        providerPanel.append(el('p',tr(69)));
        const preview=el('textarea');preview.rows=7;preview.readOnly=true;
        const reply=el('textarea');reply.rows=5;reply.placeholder=tr(70);
        const confirmReview=field(tr(71),'checkbox',false);
        let exchange=null;
        const prepare=button(tr(72),()=>safe(async()=>{
          if(dirty&&!exchange)throw Error(tr(73));
          const current=await api(path(id));
          exchange=await api(path(id)+'/external-preview',{expected_revision:current.state.revision});
          preview.value=exchange.prompt;reply.value='';confirmReview.input.checked=false;dirty=true;
          preview.setAttribute('aria-label',exchange.disclosure_notice||tr(74));
        }));
        const copy=button(tr(75),()=>safe(async()=>{
          if(!exchange)throw Error(tr(76));
          await navigator.clipboard.writeText(preview.value);
          toast(tr(77));
        }));
        const submit=button(tr(78),()=>safe(async()=>{
          if(!exchange||!confirmReview.input.checked)throw Error(tr(79));
          const current=await api(path(id));
          await api(path(id)+'/external-import',{expected_revision:current.state.revision,reply_text:reply.value,user_confirmed:true});
          dirty=false;await render(id);
        }));
        providerPanel.append(prepare,preview,copy,reply,confirmReview.wrap,submit);
        const recipient=field(tr(281),'text',s.external_review_pending?.mcp_handoff?.reviewer_chat_id||'');
        recipient.input.maxLength=32;recipient.input.autocomplete='off';
        providerPanel.append(recipient.wrap,el('p',tr(282)));
        const invite=el('textarea');invite.rows=4;invite.readOnly=true;
        invite.placeholder=tr(80);
        const approveHandoff=button(tr(81),()=>safe(async()=>{
          if(!exchange)throw Error(tr(82));
          if(opened!==id||selected!==id)throw Error(tr(83));
          const reviewer=recipient.input.value.trim();
          if(!/^[a-f0-9]{32}$/.test(reviewer)||reviewer===id)throw Error(tr(283));
          if(!confirm(tr(84)+'\n'+tr(281)+': '+reviewer))return;
          const current=await api(path(id));
          const grant=await api(path(id)+'/external-mcp-approve',{expected_revision:current.state.revision,review_id:exchange.review_id,context_digest:exchange.context_digest,reviewer_chat_id:reviewer,user_confirmed:true});
          const args={chat_id:id,review_id:grant.review_id,context_digest:grant.context_digest,reviewer_chat_id:reviewer,invitation_token:grant.invitation_token};
          invite.value=tr(284)+'\nexecution_supervisor_external_mcp_fetch '+JSON.stringify(args)+'\nexecution_supervisor_external_mcp_submit '+JSON.stringify(args)+'\n'+tr(285);
          dirty=true;
        }));
        const copyInvite=button(tr(85),()=>safe(async()=>{
          if(!invite.value)throw Error(tr(86));
          await navigator.clipboard.writeText(invite.value);
          toast(tr(87));
        }));
        providerPanel.append(el('p',tr(88)),approveHandoff,invite,copyInvite);
        const returned=s.external_review_pending?.mcp_submission;
        if(returned){
          const returnedBox=el('section');
          returnedBox.append(el('h3',tr(89)),
            el('p',tr(90)),
            el('p',tr(91)+new Date(returned.received_at*1000).toLocaleString()));
          const inspected=el('pre',JSON.stringify(returned.reply?.review||{},null,2));
          inspected.style.whiteSpace='pre-wrap';inspected.style.overflowWrap='anywhere';
          returnedBox.append(inspected);
          const confirmReturned=button(tr(92),()=>safe(async()=>{
            if(opened!==id||selected!==id||!returnedBox.isConnected)throw Error(tr(14));
            if(!confirm(tr(93)))return;
            confirmReturned.disabled=true;
            try{
              await api(path(id)+'/external-mcp-confirm',{expected_revision:s.revision,submission_id:returned.submission_id,user_confirmed:true});
              dirty=false;await render(id);
            }finally{if(confirmReturned.isConnected)confirmReturned.disabled=false}
          }));
          if(!s.enabled||s.pending_feedback)confirmReturned.disabled=true;
          returnedBox.append(confirmReturned,el('p',tr(94)));
          providerPanel.append(returnedBox);
          prepare.disabled=true;approveHandoff.disabled=true;submit.disabled=true;
        }
        if(s.external_review_pending?.mcp_handoff){
          const expires=new Date(s.external_review_pending.mcp_handoff.expires_at*1000);
          providerPanel.append(el('p',tr(95)+expires.toLocaleTimeString()+tr(96)));
        }
        if(!s.enabled||s.pending_feedback)approveHandoff.disabled=true;
        const apiModel=field(tr(97),'text','gpt-4.1-mini');
        const apiReview=button(tr(98),()=>safe(async()=>{
          if(!exchange)throw Error(tr(99));
          if(!confirm(tr(100)))return;
          const current=await api(path(id));
          apiReview.disabled=true;
          try{
            await api(path(id)+'/external-api-review',{expected_revision:current.state.revision,review_id:exchange.review_id,context_digest:exchange.context_digest,model:apiModel.input.value,user_confirmed:true});
            dirty=false;await render(id);
          }finally{apiReview.disabled=false}
        }));
        providerPanel.append(apiModel.wrap,apiReview);
        if(!s.enabled||s.pending_feedback||returned)apiReview.disabled=true;
        if(s.external_review_history?.length){
          const history=el('section');history.append(el('h3',tr(101)+s.external_review_history.length+')'));
          for(const entry of [...s.external_review_history].reverse()){
            const item=el('section');
            item.append(el('p',(entry.recorded_at?new Date(entry.recorded_at*1000).toLocaleString():tr(102))+' · '+(entry.source||tr(103))),
              el('p',entry.classification||''),el('p',entry.explanation||''));
            if(entry.evidence_action_ids?.length)item.append(el('p',tr(104)+entry.evidence_action_ids.join(', ')));
            item.append(el('p',tr(105)));
            history.append(item);
          }
          providerPanel.append(history);
        }
        providerPanel.append(button(tr(106),()=>safe(async()=>{
          if(opened!==id||selected!==id)throw Error(tr(14));
          if(dirty&&!confirm(tr(107)))return;
          dirty=false;await render(id);
        })));
        if(!s.enabled||s.pending_feedback){prepare.disabled=true;submit.disabled=true}
      }
      body.append(providerPanel);
      const semantic=v.semantic_review;
      const reviewBox=el('section');
      function showSemantic(result){
        reviewBox.replaceChildren();
        if(!result)return;
        const data=result.review||{};
        reviewBox.append(el('h3',data.source==='approved_mcp_handoff'?tr(108):data.source==='openai_api_review'?tr(109):data.provider==='chatgpt'?tr(110):tr(111)),el('p',result.current?tr(112):tr(113)),
          el('p',data.classification||''),el('p',data.explanation||''));
        if(result.current&&data.next_step_id){
          const nextStep=plan.steps.find(x=>x.id===data.next_step_id);
          if(nextStep)reviewBox.append(el('p',tr(114)+nextStep.objective));
        }
        if(data.evidence_action_ids?.length)reviewBox.append(el('p',tr(115)+data.evidence_action_ids.join(', ')));
      }
      // For external reviews the integrator exposes the stricter current
      // S2 projection. Do not claim current evidence from a historical entry.
      if(provider==='chatgpt'&&semantic){
        const projection=v.confirmed_external_annotation;
        showSemantic(projection?.current?{current:true,review:{...semantic.review,...projection}}:{...semantic,current:false});
      }else showSemantic(semantic);
      body.append(reviewBox);
      if(s.automatic_review){
        const attempt=s.semantic_review_attempt;
        body.append(el('p',tr(116)+(attempt?attempt.status+' · '+attempt.count+'/20':tr(117))));
      }
      if(s.automatic_feedback&&s.feedback_url!==v.connection.url){
        body.append(el('p',tr(118)));
      }
      if(provider==='local'&&s.enabled&&!s.pending_feedback){
        const assessButton=button(tr(119),()=>safe(async()=>{
          if(dirty){toast(tr(120));return}
          assessButton.disabled=true;dirty=true;
          const controls=Array.from(form.querySelectorAll('input,select,textarea,button')).map(node=>[node,node.disabled]);
          for(const [node] of controls)node.disabled=true;
          try{
            const result=await api(path(id)+'/review',{expected_revision:s.revision});
            if(opened!==id||editorPage.hidden||!reviewBox.isConnected)return;
            dirty=false;await render(id);
            if(!result.revision&&opened===id&&!editorPage.hidden)toast(result.review?.explanation||tr(121));
          }finally{assessButton.disabled=false;for(const [node,disabled] of controls)node.disabled=disabled;if(reviewBox.isConnected)dirty=false}
        }));body.append(assessButton);
      }
      const review=s.review_context;
      if(review){
        body.append(el('h3',tr(122)));
        const next=el('ul');
        for(const step of review.ready_steps||[])next.append(el('li',step.objective));
        for(const c of review.remaining_acceptance||[])next.append(el('li',c.step_id+': '+c.description));
        body.append(next);
        if(review.repeated_read_evidence)body.append(el('p',tr(123)+review.repeated_read_evidence.consecutive_redundant_reads));
        if(review.scope_review_candidates?.length)body.append(el('p',tr(124)+review.scope_review_candidates.length+tr(125)));
        if(review.reply_review){
          const observed=review.reply_review;
          body.append(el('p',tr(126)+observed.classification));
          if(observed.excerpt){
            body.append(el('h3',observed.historical?tr(127):tr(128)),
              el('p',observed.excerpt),
              el('p',tr(129)));
          }
        }
        if(review.local_activity){
          const activity=review.local_activity;
          body.append(el('p',tr(130)+new Date(activity.last_observed_at*1000).toLocaleString()));
          if(activity.idle_threshold_reached)body.append(el('p',tr(131)));
        }
        const failed=(review.recent_actions||[]).filter(a=>a.reported_failure);
        if(failed.length)body.append(el('p',tr(132)+failed.length));
        if(review.verified_evidence?.length)body.append(el('p',tr(133)+review.verified_evidence.length));
        if(review.advisory)body.append(el('p',review.advisory.classification+' · '+review.advisory.message));
        if(review.continuity_due?.length){
          const docs=el('ul');for(const item of review.continuity_due)docs.append(el('li',item.description));body.append(el('h3',tr(134)),docs);
        }
      }
    }
    const form=el('form',undefined,'sv-panel sv-editor-form');form.addEventListener('input',()=>{dirty=true});
    const fields={enabled:field(tr(135),'checkbox',s.enabled),automatic_feedback:field(tr(136),'checkbox',s.automatic_feedback),automatic_review:field(tr(137),'checkbox',s.automatic_review??false),idle_seconds:field(tr(138),'number',s.idle_seconds||30),max_no_progress:field(tr(139),'number',s.max_no_progress||3),max_feedback:field(tr(140),'number',s.max_feedback||20),remind_index:field(tr(141),'checkbox',s.remind_index??true),remind_checkpoint:field(tr(142),'checkbox',s.remind_checkpoint??true)};
    for(const [k,min,max] of [['idle_seconds',10,3600],['max_no_progress',1,10],['max_feedback',1,100]]){fields[k].input.min=min;fields[k].input.max=max;fields[k].input.required=true}
    if(s.review_provider==='chatgpt'){fields.automatic_review.input.checked=false;fields.automatic_review.input.disabled=true;}
    if(!plan)fields.enabled.input.checked=true;
    if(plan&&s.state==='done')fields.enabled.input.disabled=true;
    if(!plan){fields.automatic_feedback.input.checked=false;fields.automatic_review.input.checked=false;}
    for(const f of Object.values(fields))form.append(f.wrap);
    const initialSettings=Object.fromEntries(Object.entries(fields).map(([k,f])=>[k,f.input.type==='checkbox'?f.input.checked:Number(f.input.value)]));
    let request,anchor,readPlan;
    if(!plan){
      body.append(el('p',tr(143)));
      const availableRequests=v.requests.filter(r=>!newPlan||r.created>s.request_created);
      const availableTasks=v.tasks.filter(t=>!newPlan||t.id!==s.task_id);
      request=selectField(tr(144),availableRequests.map(r=>[r.id,r.text.slice(0,140)]));
      anchor=selectField(tr(145),availableTasks.map(t=>[t.id,t.goal.slice(0,120)+' · '+t.state]));
      const preview=el('p'),draftStatus=el('p');
      const constraints=el('textarea');constraints.rows=3;constraints.placeholder=tr(146);
      const stepsHost=el('section'),finalHost=el('section');
      const rows=[],finals=[];
      const action=(label,fn)=>{const b=el('button',label);b.type='button';b.onclick=()=>{dirty=true;fn()};return b};
      const valueField=(label,placeholder)=>{const f=field(label,'text','');f.input.placeholder=placeholder;return f};
      function criterion(host,items){
        const node=el('fieldset');
        const description=valueField(tr(147),tr(148));
        const tool=valueField(tr(149),tr(194));
        const key=valueField(tr(150),tr(195));
        const value=valueField(tr(151),tr(152));
        const type=selectField(tr(153),[['text',tr(154)],['json',tr(155)]]);
        const kind=selectField(tr(156),[['',tr(157)],['index',tr(158)],['checkpoint',tr(159)]]);
        const record={description,tool,key,value,type,kind,node};
        const remove=action(tr(160),()=>{items.splice(items.indexOf(record),1);node.remove()});
        node.append(description.wrap,tool.wrap,key.wrap,value.wrap,type.wrap,kind.wrap,remove);
        items.push(record);host.append(node);return record;
      }
      function step(text=''){
        if(rows.length>=40)throw Error(tr(161));
        const node=el('fieldset'),objective=valueField(tr(162),tr(163));
        objective.input.value=text;
        const host=el('section'),items=[],record={node,objective,items};
        rows.push(record);
        node.append(objective.wrap,host,action(tr(164),()=>criterion(host,items)),
          action(tr(165),()=>{rows.splice(rows.indexOf(record),1);node.remove()}));
        stepsHost.append(node);criterion(host,items);return {record,host};
      }
      function draft(){
        const original=availableRequests.find(r=>r.id===request.input.value);
        if(!original){preview.textContent=tr(166);return}
        if(rows.length&&!confirm(tr(167)))return;
        preview.textContent=original.text;
        stepsHost.replaceChildren();rows.length=0;
        const marked=original.text.split(/\r?\n/).map(line=>line.match(/^\s*(?:\d+[.)]|[-*•])\s+(.+)\s*$/)).filter(Boolean).map(m=>m[1]);
        // Preserve original wording; do not invent subgoals or tool evidence.
        const objectives=marked.length>1?marked:[original.text.trim()];
        for(const text of objectives.slice(0,40))step(text.slice(0,2400));
        if(objectives.length>40)preview.textContent+=tr(168);
      }
      function fillCriterion(c,data){
        c.description.input.value=data.description||'';c.tool.input.value=data.tool||'';
        c.key.input.value=data.result_field||'';c.value.input.value=data.expected_json||'';
        c.type.input.value='json';c.kind.input.value=data.continuity_kind||'';
      }
      async function semanticDraft(){
        if(!request.input.value||!anchor.input.value)throw Error(tr(169));
        if(rows.length&&!confirm(tr(167)))return;
        const requestId=request.input.value,anchorId=anchor.input.value;
        draftStatus.textContent=tr(170);
        const before=JSON.stringify([constraints.value,...Array.from(form.querySelectorAll('input,select,textarea')).map(e=>e.type==='checkbox'?e.checked:e.value)]);
        let proposal;
        try{proposal=await api(path(id)+'/draft',{request_message_id:requestId,anchor_task_id:anchorId})}
        catch(error){draftStatus.textContent=tr(171);throw error}
        const after=JSON.stringify([constraints.value,...Array.from(form.querySelectorAll('input,select,textarea')).map(e=>e.type==='checkbox'?e.checked:e.value)]);
        if(opened!==id||editorPage.hidden||!form.isConnected||requestId!==request.input.value||anchorId!==anchor.input.value||before!==after)return;
        if(!proposal.review_required||proposal.registered!==false||proposal.executed!==false)throw Error(tr(172));
        const data=proposal.draft;
        stepsHost.replaceChildren();finalHost.replaceChildren();rows.length=0;finals.length=0;
        constraints.value=(data.constraints||[]).join('\n');
        for(const proposed of data.steps||[]){
          const {record,host}=step(proposed.objective);
          if(proposed.acceptance?.length){
            fillCriterion(record.items[0],proposed.acceptance[0]);
            for(const c of proposed.acceptance.slice(1))fillCriterion(criterion(host,record.items),c);
          }
        }
        for(const c of data.completion_criteria||[])fillCriterion(criterion(finalHost,finals),c);
        if(!finals.length)criterion(finalHost,finals);
        draftStatus.textContent=tr(173)+(proposal.model||tr(25))+tr(174)+(data.notes||[]).join(' · ');
        dirty=true;
      }
      function serialize(items,prefix){
        if(!items.length)throw Error(tr(175));
        return items.map((c,i)=>{
          const description=c.description.input.value.trim(),tool=c.tool.input.value.trim(),key=c.key.input.value.trim();
          if(!description||!tool||!key)throw Error(tr(176));
          if(['exit_code','verified','status','success','ok'].includes(key))throw Error(tr(177));
          if(!c.value.input.value.trim())throw Error(tr(178));
          const value=c.type.input.value==='json'?JSON.parse(c.value.input.value):c.value.input.value;
          const expected={tool,result_equals:{[key]:value}};
          if(c.kind.input.value)expected.continuity_kind=c.kind.input.value;
          return {id:prefix+'-'+(i+1),description,verifier_type:'custom',expected};
        });
      }
      readPlan=()=>{
        const original=availableRequests.find(r=>r.id===request.input.value);
        if(!original||!anchor.input.value||!rows.length)throw Error(tr(179));
        const steps=rows.map((r,i)=>{
          const objective=r.objective.input.value.trim();if(!objective)throw Error(tr(180));
          return {id:'step-'+(i+1),plan_version:1,objective,dependencies:i?['step-'+i]:[],acceptance:serialize(r.items,'accept-'+(i+1))};
        });
        return {request_message_id:original.id,plan:{task_id:anchor.input.value,goal:original.text,version:1,constraints:constraints.value.split(/\r?\n/).map(x=>x.trim()).filter(Boolean),steps,completion_criteria:serialize(finals,'final')}};
      };
      request.input.onchange=()=>{const original=availableRequests.find(r=>r.id===request.input.value);preview.textContent=original?.text||''};
      request.input.onchange();
      const aiDraft=action(tr(181),()=>safe(async()=>{aiDraft.disabled=true;try{await semanticDraft()}finally{aiDraft.disabled=false}}));
      form.append(request.wrap,anchor.wrap,preview,el('label',tr(182)),constraints,action(tr(183),draft),aiDraft,draftStatus,stepsHost,action(tr(184),()=>step()),el('h3',tr(185)),finalHost,action(tr(186),()=>criterion(finalHost,finals)));
      criterion(finalHost,finals);
      if(newPlan)form.append(action(tr(187),()=>{newPlan=false;dirty=false;safe(()=>render(id))}));
    }
    const save=el('button',plan?tr(188):tr(189));save.type='submit';form.append(save);
    form.onsubmit=e=>{e.preventDefault();safe(async()=>{
      if(opened!==id||selected!==id)throw Error(tr(68));
      const data=Object.fromEntries(Object.entries(fields).map(([k,f])=>[k,f.input.type==='checkbox'?f.input.checked:Number(f.input.value)]));
      if(data.automatic_feedback&&(!plan||!s.automatic_feedback)&&!confirm(tr(190)))return;
      if(plan){
        if(s.state==='done')delete data.enabled;
        const changed=Object.fromEntries(Object.entries(data).filter(([k,value])=>value!==initialSettings[k]));
        if(Object.keys(changed).length)await api(path(id)+'/settings',{expected_revision:s.revision,...changed});
      }
      else{const proposed=readPlan();delete data.enabled;await api(path(id)+'/start',{...proposed,...data});newPlan=false}
      dirty=false;await render(id);toast(tr(191));
    })};
    body.append(form);
    body.append(button(tr(192),()=>safe(async()=>{if(dirty&&!confirm(tr(107)))return;dirty=false;await render(id)})));
  }
  trigger.onclick=()=>safe(async()=>{
    const id=selected;
    editorLang=uiLanguage();editorStrings=await trigger.readLocale(editorLang);
    if(!id||selected!==id){toast(tr(193));return}
    opened=id;dirty=false;newPlan=false;editorPage.dir=editorLang==='he'?'rtl':'ltr';title.textContent=tr(1);close.textContent=tr(2);
    editorPage.hidden=false;if(chatColumn){chatColumn.hidden=true;chatColumn.style.display='none'}
    trigger.classList.add('sv-nav-active');trigger.setAttribute('aria-pressed','true');
    try{await render(id)}catch(e){closeEditor(false);throw e}
  });
})();

/* Local owner workspace. Read-only observations do not grant authority. */
(()=>{
 const trigger=document.getElementById('execution-supervision-open'),area=document.querySelector('.workarea'),chatColumn=area?.querySelector('.chat-column');
 if(!trigger||!area||!chatColumn)return;
 const openEditor=trigger.onclick,host=el('section',undefined,'sv-workspace');host.id='supervisor-workspace';host.hidden=true;area.insertBefore(host,chatColumn);
 let strings={},lang='en',items=[],chosen=null,view='list',filter='all',query='',busy=false,generation=0,observation=null,error='',receiptOverride=null;
 const t=k=>strings['supervision.workspace.'+k]||k;
 const node=(tag,key,cls)=>el(tag,t(key),cls);
 const btn=(k,fn,cls='',disabled=false)=>{const b=node('button',k,cls);b.type='button';b.disabled=disabled;b.onclick=()=>safe(fn);return b};
 const val=v=>v===null||v===undefined||v===''?'—':String(v);
 const field=(k,v)=>{const x=el('div',undefined,'sv-field');x.append(node('small',k),el('div',val(v),'sv-value'));return x};
 const chip=(k,tone)=>node('span',k,'sv-chip '+tone);
 const stateLabel=r=>({done:'state_done',cancelled:'state_cancelled',deleted:'state_deleted',paused:'state_paused',running:'state_running',working:'workflow_working',waiting_user:'workflow_blocked',waiting:'state_waiting'}[r.state]||(r.enabled?'active':'state_unknown'));
 const blocked=r=>!!r.connection&&(!r.connection.binding_matches||!r.connection.feedback_authorized);
 const allowed=r=>!!r&&r.enabled&&r.connection?.transport==='mcp'&&r.connection?.binding_matches&&r.connection?.feedback_authorized&&r.revision===r.connection.revision&&!r.pending_feedback&&!['generating','blocked'].includes(r.worker_observation?.phase)&&!['task_requires_attention','unreconciled_action','active_execution','worker_boundary_blocked'].includes(r.reason)&&(!r.chat_activity?.worker||(r.chat_activity.worker.remote_state==='idle'&&r.chat_activity.worker.local_state==='no_active_task'))&&!['working','blocked','awaiting_status','awaiting_reviewer','review_confirmation'].includes(r.reporting_stage);
 const receipt=r=>r?.connection?.last_status_advisory_receipt||null;
 const workerKey=r=>{const w=r?.worker_observation;return w?.phase==='report_observed'?(w.report_current?'worker_report_observed':'worker_report_stale'):({generating:'worker_generating',blocked:'worker_blocked',report_unconfirmed:'worker_report_unconfirmed'}[w?.phase]||'worker_unknown')};
 const workerTone=r=>workerKey(r)==='worker_report_observed'?'good':workerKey(r)==='worker_unknown'?'neutral':'warn';
 const enumText=(prefix,value)=>strings['supervision.workspace.'+prefix+value]?t(prefix+value):t('activity_unknown');
 function activityPanel(r){
   const p=panel();p.classList.add('sv-chat-activity');p.append(node('h2','activity_both'),node('p','worker_observation_note','sv-muted'));
   const g=el('div',undefined,'sv-grid');
   for(const role of ['worker','reviewer']){
     const a=r.chat_activity?.[role]||{},x=el('div');x.append(node('h3','activity_'+role),field('activity_browser',enumText('activity_remote_',a.remote_state)),field('activity_mcp',enumText('activity_local_',a.local_state)));
     if(a.chat_id)x.append(field('chat_id',a.chat_id));
     if(a.changed_at)x.append(field('worker_changed',new Date(a.changed_at*1000).toLocaleString(lang)));
     g.append(x)
   }
   p.append(g);return p
 }
 function reviewerSelection(r){
 const p=panel(),session=r.session||{},record=session.reviewer_session||{};p.classList.add('sv-reviewer-selection');
 p.append(node('h2','reviewer_selection'));
 if(record.reviewer_chat_id)p.append(field('chat_id',record.reviewer_chat_id),field('reviewer_target',record.reviewer_url||'-'),chip(session.reviewer_session_observed?'reviewer_ready':'reviewer_attention',session.reviewer_session_observed?'good':'warn'));
 if(!r.connection?.url)p.append(node('p','reviewer_pending_worker','sv-muted'));
 if(session.provider!=='chatgpt'){p.append(node('p','reviewer_provider_note','sv-muted'));return p}
 const mode=el('select'),saved=el('select'),manual=el('input');manual.type='text';manual.placeholder=t('reviewer_target');manual.setAttribute('aria-label',t('reviewer_target'));mode.setAttribute('aria-label',t('reviewer_selection'));saved.setAttribute('aria-label',t('reviewer_saved'));
 for(const [value,key] of [['auto','reviewer_auto'],['saved','reviewer_saved'],['manual','reviewer_manual']]){const option=node('option',key);option.value=value;mode.append(option)}
 for(const candidate of r.reviewerCandidates||[]){const option=el('option');option.value=candidate.chat_id;option.textContent=candidate.title+' | '+candidate.url;saved.append(option)}
 if(!saved.options.length){const option=node('option','reviewer_none');option.value='';saved.append(option)}
 const run=async observe=>{
   if(busy||!r.enabled)return;
   if(!observe&&!confirm(t('reviewer_confirm')))return;
   const selection=mode.value,target=selection==='saved'?saved.value:selection==='manual'?manual.value.trim():null;
   const seq=++generation;busy=true;error='';render();
   try{
     const fresh=await api(route(r.chat_id)+'/session');if(seq!==generation)return;
     if(fresh.revision!==session.revision)throw Error(t('changed_during_observation'));
     const requestId='reviewer-'+Date.now()+'-'+Math.random().toString(36).slice(2);
     const result=await api(route(r.chat_id)+(observe?'/reviewer-observe':'/reviewer-create'),observe?{}:{expected_revision:fresh.revision,request_id:requestId,user_confirmed:true,mode:selection,target});
     if(seq!==generation)return;
     if(result.execution_authorized!==false)throw Error(t('pending'));
     await load();
   }catch(e){if(seq===generation){error=String(e.message||e);busy=false;render()}}
 };
 const apply=btn('reviewer_apply',()=>run(false));const sync=()=>{saved.hidden=mode.value!=='saved';manual.hidden=mode.value!=='manual';apply.disabled=busy||!r.enabled||(mode.value==='saved'&&!saved.value)||(mode.value==='manual'&&!manual.value.trim())};
 mode.addEventListener('change',sync);saved.addEventListener('change',sync);manual.addEventListener('input',sync);
 p.append(mode,saved,manual,apply);if(record.reviewer_chat_id&&!session.reviewer_session_observed)p.append(btn('reviewer_observe',()=>run(true)));sync();return p
}
function reviewPanel(r){
   const p=panel(),d=r.reviewer_delivery||{};p.classList.add('sv-review-delivery');p.append(node('h2','review_delivery'),field('review_delivery_state',enumText('delivery_',d.state)));
   if(d.user_id)p.append(field('review_receipt',d.user_id));
   if(d.reply_id)p.append(field('review_reply',d.reply_id));
   if(d.submission_id)p.append(field('review_submission',d.submission_id));
   p.append(node('p','review_delivery_note','sv-muted'));
   const m=r.session?.mcp_workflow||r.mcp_workflow;
   if(m){
     const box=el('div',undefined,'sv-mcp-workflow');
     const state=value=>strings['supervision.workspace.mcp_'+value]?t('mcp_'+value):t('mcp_unknown');
     box.append(node('h3','mcp_workflow'),field('mcp_state',state(m.state)));
     if(m.operation_id)box.append(field('mcp_operation',m.operation_id));
     for(const [label,d] of [['mcp_outbound',m.reviewer_delivery],['mcp_return',m.return_delivery]]){
       if(!d)continue;
       box.append(node('h4',label),field('mcp_state',state(d.state)));
       if(d.delivery_id)box.append(field('mcp_delivery_id',d.delivery_id));
       if(d.sender_chat_id)box.append(field('mcp_sender',d.sender_chat_id));
       if(d.recipient_chat_id)box.append(field('mcp_recipient',d.recipient_chat_id));
     }
     if(m.state==='capability_missing')box.append(node('p','mcp_missing_context','sv-muted'));
     box.append(node('p','mcp_boundary','sv-muted'));p.append(box);
   }
   return p
 }
 function progressPanel(r){
   const p=panel(),c=r.completion_record;p.classList.add('sv-progress-record');p.append(node('h2','progress_evidence'),field('progress_verified',(r.verified_steps||[]).length),field('progress_missing',r.missing_criteria_count));
   if(c&&r.state==='done'&&!r.enabled){p.append(chip('workflow_verified','good'),field('progress_completed_at',c.verified_at?new Date(c.verified_at*1000).toLocaleString(lang):null));if(c.worker_reply_id)p.append(field('worker_reply_id',c.worker_reply_id));if(c.review_submission_id)p.append(field('review_submission',c.review_submission_id))}
   return p
 }
 function workerPanel(r){
   const p=panel(),w=r?.worker_observation||{};p.classList.add('sv-worker');
   p.append(node('h2','worker_activity'),chip(workerKey(r),workerTone(r)),node('p','worker_observation_note','sv-muted'));
   if(r?.reporting_stage)p.append(field('workflow_next',enumText('workflow_',r.reporting_stage)));
   if(w.changed_at)p.append(field('worker_changed',new Date(w.changed_at*1000).toLocaleString(lang)));
   if(w.reply_id)p.append(field('worker_reply_id',w.reply_id));
   if(receipt(r))p.append(field('worker_status_response',t(w.report_kind==='status_response'&&w.request_id===receipt(r)?'worker_status_received':'worker_status_waiting')));
   return p
 }
 const current=()=>items.find(r=>r.chat_id===chosen);
 const route=id=>'/chats/'+encodeURIComponent(id)+'/supervision';
 const actions=(...buttons)=>{const x=el('div',undefined,'sv-actions');x.append(...buttons);return x};
 const panel=()=>el('section',undefined,'sv-panel');
 const title=(k,sub,a)=>{const h=el('div',undefined,'sv-heading'),x=el('div');x.append(node('h1',k),node('p',sub));h.append(x,a);return h};
 function close(){generation++;host.hidden=true;busy=false;chatColumn.hidden=false;chatColumn.style.removeProperty('display');trigger.classList.remove('sv-nav-active');trigger.setAttribute('aria-pressed','false')}
 async function advanced(id){if(!id){toast(t('choose_chat'));return}if(selected!==id)await select(id);close();await openEditor()}
 async function load(){
   const seq=++generation;busy=true;error='';render();
   try{
     const [list,connections]=await Promise.all([api('/execution-supervisors'),api('/execution-supervisors/connections')]);if(seq!==generation)return;
     observation=connections;const by=new Map((connections.connections||[]).map(r=>[r.chat_id,r]));
     const next=await Promise.all((list.supervisors||[]).map(async r=>{let session=null,reviewerCandidates=[];try{session=await api(route(r.chat_id)+'/session');if(r.enabled&&session?.provider==='chatgpt'){const result=await api(route(r.chat_id)+'/reviewer-candidates');reviewerCandidates=result.reviewers||[]}}catch{}return {...r,connection:by.get(r.chat_id)||null,session,reviewerCandidates,name:inventory?.chats?.find(c=>c.id===r.chat_id)?.title||''}}));
     if(seq!==generation)return;items=next;
     if(!items.some(r=>r.chat_id===chosen))chosen=items.find(r=>r.chat_id===selected)?.chat_id||items[0]?.chat_id||null;
   }catch(e){if(seq===generation)error=String(e.message||e)}
   finally{if(seq===generation){busy=false;render()}}
 }
 async function ownerAction(kind,r){
   if(busy||!r?.connection?.url)return;
   const send=kind==='status-advisory';if(send&&!allowed(r))return;
   if(!confirm(t(send?'send_confirm':'bind_confirm')))return;
   const seq=++generation;busy=true;error='';render();
   try{
     const fresh=await api(route(r.chat_id)),con=fresh.connection||{},s=fresh.state||{};
     if(seq!==generation)return;
     if(con.url!==r.connection.url||s.revision!==r.connection.revision)throw Error(t('changed_during_observation'));
     const result=await api(route(r.chat_id)+'/'+kind,{expected_revision:s.revision,expected_url:con.url,user_confirmed:true});
     if(seq!==generation)return;
     if(send){if(result.sent!==true||!result.receipt||result.advisory_only!==true||result.automatic_continuation!==false)throw Error(t('pending'));receiptOverride={chat_id:r.chat_id,id:result.receipt};view='receipt'}
     else if(result.binding_verified!==true||result.url!==con.url||result.remote_sent!==false)throw Error(t('not_bound'));
     await load();
   }catch(e){if(seq===generation){error=String(e.message||e);busy=false;render()}}
 }
 async function statusRequests(r,continuation=false){
   if(busy||!r?.connection?.url)return;
   const enabled=continuation?!r.automatic_continuation:!r.automatic_status_requests;
   if(!confirm(t(enabled?(continuation?'simple_continue_confirm':'auto_status_confirm'):'auto_status_disable_confirm')))return;
   const seq=++generation;busy=true;error='';render();
   try{
     const fresh=await api(route(r.chat_id)),con=fresh.connection||{},s=fresh.state||{};
     if(seq!==generation)return;
     if(con.url!==r.connection.url||s.revision!==r.revision)throw Error(t('changed_during_observation'));
     const result=enabled&&r.supervision_mode==='simple'
       ?await api(route(r.chat_id)+'/simple-activate',{expected_revision:s.revision,expected_url:con.url,continue_remaining:continuation,user_confirmed:true})
       :await api(route(r.chat_id)+'/status-requests',{expected_revision:s.revision,expected_url:con.url,enabled,continue_remaining:continuation&&enabled,user_confirmed:true});
     if(seq!==generation)return;
     if(result.remote_sent!==false||result.continuation_authorized!==(continuation&&enabled)||result.automatic_status_requests!==enabled)throw Error(t('pending'));
     await load();
   }catch(e){if(seq===generation){error=String(e.message||e);busy=false;render()}}
 }
 function summary(r){
   const p=panel();p.append(node('h2','selected'));const g=el('div',undefined,'sv-grid'),a=el('div'),b=el('div',undefined,'sv-checks');
   a.append(field(r.session?.supervisor_id?'id':'chat_id',r.session?.supervisor_id||r.chat_id),field('target',r.connection?.url),field('lifecycle',t(stateLabel(r))));
   b.append(chip(r.connection?.url?'saved':'no_saved_url',r.connection?.url?'good':'warn'),chip(r.connection?.feedback_authorized?'authorized':'unauthorized',r.connection?.feedback_authorized?'good':'warn'),chip(r.connection?.binding_matches?'bound':'not_bound',r.connection?.binding_matches?'good':'warn'));
   b.append(chip(workerKey(r),workerTone(r)));g.append(a,b);p.append(g,actions(btn('details',()=>{view='details';render()},'sv-primary',busy),btn('show_receipt',()=>{view='receipt';render()},'',busy||!receipt(r)),btn('advanced',()=>advanced(r.chat_id),'',busy||r.supervision_mode==='simple')));return p
 }

 function listView(){
   host.append(title('title','subtitle',actions(btn('new',()=>{view='new';render()},'sv-primary',busy),btn('back_chat',close))));
   const stats=el('div',undefined,'sv-stats');
   for(const [k,count,tone] of [['all',items.length,'blue'],['active',items.filter(r=>r.enabled).length,'good'],['paused',items.filter(r=>r.state==='paused').length,'warn'],['blocked',items.filter(blocked).length,'bad']]){
     const b=btn(k,()=>{filter=k;render()},'sv-stat '+tone+(filter===k?' selected':''));b.append(el('strong',String(count)));b.setAttribute('aria-pressed',String(filter===k));stats.append(b)
   }
   host.append(stats);
   const p=panel(),bar=el('div',undefined,'sv-toolbar'),search=el('input');search.type='search';search.placeholder=t('search');search.setAttribute('aria-label',t('search'));search.value=query;search.oninput=()=>{query=search.value;paintRows()};
   bar.append(search,btn('refresh',()=>load(),'',busy));p.append(bar);
   const scroll=el('div',undefined,'sv-table-scroll'),table=el('table',undefined,'sv-table'),head=el('thead'),tr=el('tr'),tb=el('tbody');
   for(const k of ['id','target','connection','permission','ready','lifecycle','receipt'])tr.append(node('th',k));head.append(tr);table.append(head,tb);scroll.append(table);p.append(scroll);host.append(p);
   const selectedPanel=el('div');host.append(selectedPanel);
   function paintRows(){
     tb.replaceChildren();selectedPanel.replaceChildren();
     const q=query.toLowerCase(),shown=items.filter(r=>(filter==='all'||filter==='active'&&r.enabled||filter==='paused'&&r.state==='paused'||filter==='blocked'&&blocked(r))&&[r.name,r.chat_id,r.session?.supervisor_id,r.connection?.url].some(x=>String(x||'').toLowerCase().includes(q)));
     if(!shown.some(r=>r.chat_id===chosen))chosen=shown[0]?.chat_id||null;
     for(const r of shown){
       const row=el('tr');row.className=(r.chat_id===chosen?'selected ':'')+(blocked(r)?'issue':'');
       const id=el('td'),b=el('button',r.session?.supervisor_id||r.chat_id,'sv-row-select');b.type='button';b.title=r.session?.supervisor_id||r.chat_id;b.setAttribute('aria-pressed',String(r.chat_id===chosen));b.onclick=()=>{chosen=r.chat_id;paintRows()};id.append(b);if(r.name)id.append(el('small',r.name,'sv-row-name'));
       const cells=[id,...Array.from({length:6},()=>el('td'))];
       const target=el('span',val(r.connection?.url),'sv-url');target.dir='ltr';target.title=val(r.connection?.url);cells[1].append(target);
       cells[2].append(chip(r.connection?.binding_matches?'bound':r.connection?.url?'saved':'no_saved_url',r.connection?.binding_matches?'good':'warn'));
       cells[3].append(chip(r.connection?.feedback_authorized?'authorized':'unauthorized',r.connection?.feedback_authorized?'good':'warn'));
       cells[4].append(chip(allowed(r)?'ready':'not_ready',allowed(r)?'good':'warn'));
       cells[5].append(chip(stateLabel(r),r.enabled?'good':'neutral'));cells[6].append(chip(receipt(r)?'yes':'no',receipt(r)?'good':'neutral'));row.append(...cells);row.onclick=e=>{if(e.target.closest('button'))return;chosen=r.chat_id;paintRows()};tb.append(row)
     }
     if(!shown.length){const row=el('tr'),cell=node('td','empty');cell.colSpan=7;row.append(cell);tb.append(row)}
     const r=current();if(r)selectedPanel.append(summary(r))
   }
   paintRows();
 }

 async function simpleCreate(id){
   if(!id)return;
   const data=await api(route(id)),p=panel(),request=el('select'),task=el('select'),deliver=el('textarea'),guide=el('textarea'),poll=el('input'),idle=el('input');
   host.replaceChildren();host.append(title('simple_mode','simple_description',actions(btn('back',()=>{view='new';render()}))));
   for(const r of data.requests||[]){const o=el('option',r.text.slice(0,240));o.value=r.id;request.append(o)}
   for(const r of data.tasks||[]){const o=el('option',r.goal.slice(0,240));o.value=r.id;task.append(o)}
   const label=(key,input)=>{const l=node('label',key);l.append(input);return l};
   poll.type=idle.type='number';poll.min=5;poll.max=300;poll.value=15;idle.min=10;idle.max=3600;idle.value=120;
   deliver.placeholder=t('simple_deliverable_hint');guide.maxLength=900;
   p.append(label('simple_original',request),label('simple_task',task),label('simple_deliverables',deliver),label('simple_guidance',guide),label('simple_poll',poll),label('simple_idle',idle));
   const checks=questionInputs(p,['completion','remaining','blockers','evidence','scope','loops']);
   p.append(btn('new',()=>safe(async()=>{
     if(!request.value)return;
     await api(route(id)+'/provision',{supervision_mode:'simple',request_message_id:request.value,anchor_task_id:task.value||null,deliverables:deliver.value.split(/\r?\n/).map(v=>v.trim()).filter(Boolean),guidance:guide.value,poll_interval_seconds:Number(poll.value),idle_seconds:Number(idle.value),status_questions:checks(),user_confirmed:true});
     chosen=id;view='details';await load()
   }),'sv-primary',!request.options.length));host.append(p)
 }
 function questionInputs(p,values){
   const inputs=[];p.append(node('h3','simple_questions'));
   for(const k of ['completion','remaining','blockers','evidence','scope','loops']){
     const l=node('label','simple_question_'+k),i=el('input');i.type='checkbox';i.checked=values.includes(k);l.prepend(i);p.append(l);inputs.push([k,i])
   }
   return ()=>inputs.filter(([k,i])=>i.checked).map(([k])=>k)
 }
 function simplePanel(r){
   const d=r.simple||r.session?.simple||{},p=panel(),report=d.report?.report||{};
   p.append(node('h2','simple_mode'),field('simple_original',d.goal),field('simple_report',report.status?t('simple_status_'+report.status):t('simple_no_report')));
   if(d.last_reply)p.append(field('simple_last_reply',new Date(d.last_reply.observed_at*1000).toLocaleString(lang)),field('simple_reply_kind',t('simple_reply_'+d.last_reply.status)));
   if(d.report)p.append(field('simple_last_report',new Date(d.report.observed_at*1000).toLocaleString(lang)));
   if(d.last_progress_at)p.append(field('simple_progress',new Date(d.last_progress_at*1000).toLocaleString(lang)));
   p.append(node('h3','simple_deliverables'));
   for(const item of d.deliverables||[]){const row=el('div',undefined,'sv-log-row');row.append(el('span',item.text),chip('simple_item_'+item.reported,item.reported==='completed'?'good':'warn'),chip(item.verified?'simple_verified':'simple_unverified',item.verified?'good':'neutral'));p.append(row)}
   if(d.completion_conflict)p.append(node('p','simple_conflict','sv-warning'));
   if(d.unassociated_report)p.append(node('p','simple_unassociated','sv-warning'));
   if(report.blockers?.length)p.append(field('blocker',report.blockers.join('\n')));
   if(d.repeated_action_ids?.length)p.append(field('simple_repeated',d.repeated_action_ids.map(x=>x.join(', ')).join('\n')));
   if(d.unmatched_evidence_ids?.length)p.append(field('simple_unmatched',d.unmatched_evidence_ids.join(', ')));
   if(d.status_receipt)p.append(field('receipt_id',d.status_receipt));
   if(d.last_delivery)p.append(field('simple_last_delivery',d.last_delivery.text),field('observed',new Date(d.last_delivery.sent_at*1000).toLocaleString(lang)),chip(d.delivery_response?'simple_delivery_answered':'simple_delivery_sent',d.delivery_response?'good':'warn'));
   p.append(field('chat_id',r.chat_id),field('target',r.connection?.url),chip(r.automatic_continuation?'simple_continue_on':'simple_continue_off',r.automatic_continuation?'good':'neutral'),btn(r.automatic_continuation?'simple_continue_off':'simple_continue_on',()=>statusRequests(r,true),'',busy||!r.enabled||!r.connection?.url||r.connection?.transport!=='mcp'));
   const poll=el('input'),idle=el('input'),guide=el('textarea');
   poll.type=idle.type='number';poll.min=5;poll.max=300;poll.value=d.poll_interval_seconds||15;idle.min=10;idle.max=3600;idle.value=d.idle_seconds||120;guide.value=d.guidance||'';guide.maxLength=900;
   for(const [key,input] of [['simple_poll',poll],['simple_idle',idle],['simple_guidance',guide]]){const l=node('label',key);l.append(input);p.append(l)}
   const checks=questionInputs(p,d.status_questions||[]);
   p.append(actions(btn('simple_save',()=>safe(async()=>{await api(route(r.chat_id)+'/settings',{expected_revision:r.revision,poll_interval_seconds:Number(poll.value),idle_seconds:Number(idle.value),simple_guidance:guide.value,status_questions:checks()});await load()}),'sv-primary',busy||['done','cancelled','deleted'].includes(r.state)),
     btn(r.enabled?'simple_pause':'simple_resume',()=>safe(async()=>{await api(route(r.chat_id)+'/lifecycle',{expected_revision:r.revision,operation:r.enabled?'pause':'resume',user_confirmed:true});await load()}),'',busy||['done','cancelled','deleted'].includes(r.state)),
     btn('simple_stop',()=>safe(async()=>{if(!confirm(t('simple_stop_confirm')))return;await api(route(r.chat_id)+'/lifecycle',{expected_revision:r.revision,operation:'cancel',user_confirmed:true});await load()}),'',busy||['done','cancelled','deleted'].includes(r.state)),
     btn(r.connection?.feedback_authorized?'simple_feedback_off':'simple_feedback_on',()=>safe(async()=>{if(!confirm(t('simple_feedback_confirm')))return;await api(route(r.chat_id)+'/settings',{expected_revision:r.revision,automatic_feedback:!r.connection?.feedback_authorized});await load()}),'',busy||!r.enabled||!r.connection?.url)));
   return p
 }

 function newView(){
   host.append(title('new','choose_chat',actions(btn('back',()=>{view='list';render()}),btn('back_chat',close))));
   const p=panel(),choose=el('select'),label=node('label','choose_chat');label.append(choose);
   const available=(inventory?.chats||[]).filter(c=>!c.archived&&!items.some(r=>r.chat_id===c.id&&!['done','cancelled','deleted'].includes(r.state)));
   for(const chat of available){const option=el('option',chat.title||chat.id);option.value=chat.id;choose.append(option)}
   if(available.some(c=>c.id===selected))choose.value=selected;
   choose.disabled=!available.length;
   p.append(label,actions(btn('simple_mode',()=>safe(()=>simpleCreate(choose.value)),'sv-primary',busy||!available.length),btn('advanced',()=>advanced(choose.value),'',busy||!available.length)));
   if(!available.length)p.append(node('p','empty'));
   host.append(p)
 }
 function detailView(r){
   host.append(title('details_title','details_subtitle',actions(btn('back',()=>{view='list';render()},'',busy),btn('back_chat',close))));
   if(!r){host.append(node('p','empty'));return}
   const identifiers=panel();identifiers.classList.add('sv-grid');identifiers.append(field(r.session?.supervisor_id?'id':'chat_id',r.session?.supervisor_id||r.chat_id),field('target',r.connection?.url));host.append(identifiers);if(r.supervision_mode==='simple')host.append(simplePanel(r),workerPanel(r),activityPanel(r));else host.append(reviewerSelection(r),workerPanel(r),activityPanel(r),reviewPanel(r),progressPanel(r));
   const con=r.connection||{},p=panel();p.append(node('h2','flow'));
   const identity=r.session?.worker_identity;
   if(r.supervision_mode==='simple'&&!con.binding_matches&&(con.url||identity?.candidate_url)){
     const url=con.url||identity.candidate_url;
     p.append(btn('simple_identity_confirm',async()=>{
       if(!confirm(t('simple_identity_confirm')+'\n'+url))return;
       const fresh=await api(route(r.chat_id)+'/session');
       if(fresh.revision!==r.revision||(fresh.worker_chat_url||fresh.worker_identity?.candidate_url)!==url)
         throw Error(t('changed_during_observation'));
       const result=await api(route(r.chat_id)+'/worker-connect',{
         request_id:'connect-'+r.chat_id+'-'+fresh.objective_id+'-'+fresh.plan_version,
         expected_revision:fresh.revision,expected_url:url,user_confirmed:true});
       if(result.binding_verified!==true||result.remote_sent!==false)
         throw Error(t('not_bound')+' ('+String(result.state||'observation_required')+')');
       await load();
     },'sv-primary',busy||!r.enabled||r.pending_feedback));
   }
   if(r.supervision_mode==='simple'&&!con.url){
     const activate=async(url,tabId,continuation)=>{
       if(!confirm(t(continuation?'simple_continue_confirm':'auto_status_confirm')+'\n'+url))return;
       const fresh=await api(route(r.chat_id));
       if(fresh.state?.revision!==r.revision)throw Error(t('changed_during_observation'));
       const result=await api(route(r.chat_id)+'/simple-activate',{expected_revision:r.revision,expected_url:url,expected_target_id:tabId||null,continue_remaining:continuation,user_confirmed:true});
       if(!result.activation_granted)throw Error(t('not_bound')+' ('+String(result.state)+')');
       await load();
     };
     if(identity?.candidate_url){
       p.append(node('p','simple_identity_candidate_note','sv-warning'),field('target',identity.candidate_url),
         btn('auto_status_enable',()=>activate(identity.candidate_url,null,false),'',busy||!r.enabled),
         btn('simple_continue_on',()=>activate(identity.candidate_url,null,true),'sv-primary',busy||!r.enabled));
     }else{
       p.append(node('p','simple_identity_missing','sv-warning'));
       const choices=el('div');
       p.append(btn('simple_select_worker_tab',async()=>{
         const result=await api('/chats/'+encodeURIComponent(r.chat_id)+'/connection/tabs');
         choices.replaceChildren();
         const selectTab=el('select');
         for(const item of result.items||[]){const option=el('option',(item.title||'')+' | '+item.url);option.value=item.id;selectTab.append(option)}
         if(!selectTab.options.length){choices.append(node('p','simple_no_worker_tabs'));return;}
         const chosen=()=>result.items.find(item=>item.id===selectTab.value);
         choices.append(selectTab,actions(
           btn('auto_status_enable',()=>{const item=chosen();if(item)return activate(item.url,item.id,false)}),
           btn('simple_continue_on',()=>{const item=chosen();if(item)return activate(item.url,item.id,true)},'sv-primary')));
       },'',busy||!r.enabled),choices);
     }
   }
   const steps=el('div',undefined,'sv-steps'),states=[['saved',!!con.url],['authorized',!!con.feedback_authorized],['bound',!!con.binding_matches],['ready',allowed(r)]];
   states.forEach(([k,ok],i)=>{const x=el('div',undefined,'sv-step '+(ok?'good':i===2?'warn':'neutral'));x.append(el('strong',String(i+1)),node('div',k),node('small',ok?'yes':'no'));steps.append(x)});p.append(steps);
   if(!con.binding_matches){const warning=el('div',undefined,'sv-warning'),status=con.status==='not_observed'?(observation?.status||con.status):(con.status||'not_observed');warning.append(node('h3','blocker'),el('code',status),node('p',strings['supervision.workspace.'+status]?status:'not_observed'));p.append(warning)}
   if(r.pending_feedback)p.append(node('p','pending','sv-warning'));
   p.append(actions(btn('bind',()=>ownerAction('feedback-bind',r),'sv-primary',busy||!r.enabled||con.transport!=='mcp'||!con.url||r.pending_feedback),btn('refresh',()=>load(),'',busy),btn('send',()=>ownerAction('status-advisory',r),'sv-primary',busy||!!error||!allowed(r))),node('p','request_note','sv-muted'));
   p.append(chip(r.automatic_status_requests?'auto_status_on':'auto_status_off',r.automatic_status_requests?'good':'neutral'),
     btn(r.automatic_status_requests?'auto_status_disable':'auto_status_enable',()=>statusRequests(r),'',busy||!con.url||(!r.automatic_status_requests&&(!r.enabled||con.transport!=='mcp'||(r.supervision_mode!=='simple'&&!con.feedback_authorized)))),node('p','auto_status_note','sv-muted'));host.append(p);
   const bottom=el('div',undefined,'sv-grid'),log=panel(),help=panel();log.append(node('h2','log'));states.forEach(([k,ok])=>{const row=el('div',undefined,'sv-log-row');row.append(node('span',k),chip(ok?'yes':'no',ok?'good':'neutral'));log.append(row)});log.append(field('observed',observation?.observed_at?new Date(observation.observed_at*1000).toLocaleString(lang):null));
   help.append(node('h2','next'),node('p',!con.binding_matches?'next_open':'request_note'),node('p','next_owner'),btn('advanced',()=>advanced(r.chat_id),'',busy||r.supervision_mode==='simple'),btn('show_receipt',()=>{view='receipt';render()},'',busy||!receipt(r)));bottom.append(log,help);host.append(bottom)
 }

 function receiptView(r){
   host.append(title('receipt_title','status_only',actions(btn('back',()=>{view='details';render()},'',busy),btn('refresh',()=>load(),'',busy),btn('back_chat',close))));
   const id=(receiptOverride?.chat_id===r?.chat_id?receiptOverride.id:null)||receipt(r);
   if(!id){const p=panel();p.append(node('p','no_receipt'));host.append(p);return}
   const banner=el('div',undefined,'sv-receipt-banner');banner.append(node('h2','receipt_title'),node('p','receipt_subtitle'));host.append(banner);
   const g=el('div',undefined,'sv-grid'),log=panel(),p=panel();p.append(node('h2','receipt'),field('receipt_id',id),field(r.session?.supervisor_id?'id':'chat_id',r.session?.supervisor_id||r.chat_id),field('target',r.connection?.url),node('p','receipt_time_unknown','sv-muted'));
   log.append(node('h2','log'));for(const [k,ok] of [['saved',!!r.connection?.url],['authorized',!!r.connection?.feedback_authorized],['bound',!!r.connection?.binding_matches],['receipt',true]]){const row=el('div',undefined,'sv-log-row');row.append(node('span',k),chip(ok?'yes':'no',ok?'good':'neutral'));log.append(row)}
   g.append(p,log);host.append(g,workerPanel(r),reviewPanel(r));
   const note=panel();note.append(node('h2','status_only'),node('p','request_note'));host.append(note)
 }
 function render(){
   if(host.hidden)return;host.replaceChildren();host.dir=lang==='he'?'rtl':'ltr';
   if(view==='list')listView();else if(view==='new')newView();else if(view==='receipt')receiptView(current());else detailView(current());
   if(busy){const e=node('p','loading','sv-notice');e.setAttribute('role','status');host.prepend(e)}
   if(error){const e=el('div',undefined,'sv-warning');e.setAttribute('role','alert');e.append(node('strong','error'),el('p',error),btn('refresh',()=>load(),'',busy));host.prepend(e)}
 }
 async function catalog(){lang=(document.documentElement.lang||'en').split('-')[0];if(!['he','ru','en'].includes(lang))lang='en';strings=await trigger.readLocale(lang);trigger.textContent=t('nav')}
 trigger.showDashboard=async()=>{await catalog();host.hidden=false;chatColumn.hidden=true;chatColumn.style.display='none';trigger.classList.add('sv-nav-active');trigger.setAttribute('aria-pressed','true');view='list';await load()};
 trigger.onclick=()=>safe(async()=>{if(trigger.editorOpen?.()){trigger.closeEditor(true);return}if(!host.hidden){close();return}await trigger.showDashboard()});
 document.getElementById('new-chat')?.addEventListener('click',close);
 document.getElementById('chats')?.addEventListener('click',close);
 document.getElementById('projects')?.addEventListener('click',e=>{if(e.target.closest('.project-chat'))close()});
 catalog().catch(()=>{});
})();
