/* Durable objective supervisor; UI and MCP share the same Hub state. */
(()=>{
  const trigger=el('button','פיקוח ביצוע');trigger.type='button';trigger.id='execution-supervision-open';
  // shell.js moves schedules into a nested details menu before this script.
  // Anchor to the stable visible new-chat button, not the moved descendant.
  const sidebar=document.getElementById('sidebar'),newChat=document.getElementById('new-chat');
  if(newChat&&newChat.parentElement===sidebar)newChat.after(trigger);
  else if(sidebar)sidebar.prepend(trigger);
  else throw Error('Supervisor sidebar unavailable');
  const dialog=el('dialog');dialog.dir='rtl';dialog.id='execution-supervision-dialog';
  const body=el('section');const title=el('h2','פיקוח על ביצוע משימת־על');
  const close=el('button','סגור');close.onclick=()=>dialog.close();
  dialog.append(title,body,close);document.body.append(dialog);
  const field=(label,type,value)=>{const wrap=el('label',label),input=el('input');input.type=type;if(type==='checkbox')input.checked=!!value;else input.value=value??'';wrap.append(input);return {wrap,input}};
  const selectField=(label,rows)=>{const wrap=el('label',label),input=el('select');for(const [v,t] of rows){const o=el('option',t);o.value=v;input.append(o)}wrap.append(input);return {wrap,input}};
  const path=id=>'/chats/'+encodeURIComponent(id)+'/supervision';
  let opened=null,refreshTimer=null,dirty=false,rendering=false,newPlan=false;
  dialog.addEventListener('close',()=>{if(refreshTimer!==null)clearInterval(refreshTimer);refreshTimer=null;opened=null;dirty=false;newPlan=false});
  async function render(id,preserveDraft=false){
    const v=await api(path(id));if(opened!==id||!dialog.open||(preserveDraft&&dirty))return;
    body.replaceChildren();
    const s=v.state,plan=newPlan?null:v.plan;
    const terminal=['done','cancelled','deleted'].includes(s.state);
    const connection=v.connection||{};
    const lifecycle=el('section');
    lifecycle.append(el('h3','מצב הפיקוח והחיבור'),
      el('p',(s.enabled?'פיקוח מופעל':'פיקוח אינו מופעל')+' · '+(s.state||'לא הוגדר יעד')+' · '+(s.reason||'')),
      el('p','כתובת שיחת הביצוע: '+(connection.url||'טרם נשמרה')),
      el('p','מצב חיבור מדווח: '+(connection.feedback_connection||connection.state||connection.status||(connection.url?'כתובת שמורה; חיבור חי לא אומת':'לא מחובר'))),
      el('p','כתובת שמורה אינה הוכחה לחיבור פעיל או למסירת הודעה.'));
    if(plan&&!terminal&&s.enabled&&connection.transport==='mcp'&&connection.url){
      const bind=button('חבר דפדפן למשוב בלבד',()=>safe(async()=>{
        if(opened!==id||selected!==id||!lifecycle.isConnected)throw Error('השיחה השתנתה');
        if(!confirm('לחבר את הדפדפן לשיחה השמורה בלבד? החיבור לא ישלח הודעה ולא ישנה הרשאות משוב.'))return;
        const result=await api(path(id)+'/feedback-bind',{expected_revision:s.revision,expected_url:connection.url,user_confirmed:true});
        if(!result.binding_verified||result.url!==connection.url||result.remote_sent!==false)throw Error('החיבור לא אומת');
        alert('זהות השיחה אומתה בזמן החיבור. מצב MCP נשמר ולא נשלחה הודעה בפעולת החיבור.');
      }));
      bind.disabled=!!s.pending_feedback;
      lifecycle.append(bind);
      const advisory=button('שלח משוב מצב חד-פעמי',()=>safe(async()=>{
        if(opened!==id||selected!==id||!lifecycle.isConnected)throw Error('השיחה השתנתה');
        if(dirty)throw Error('שמור הגדרות תחילה');
        if(!confirm('לשלוח לשיחה המחוברת רק את מזהי השלבים המאומתים והקריטריונים הפתוחים? ההודעה תבקש אישור קבלה בלבד, ללא ביצוע עבודה נוספת.'))return;
        advisory.disabled=true;dirty=true;
        try{
          const result=await api(path(id)+'/status-advisory',{expected_revision:s.revision,expected_url:connection.url,user_confirmed:true});
          if(!result.sent||!result.receipt||!result.advisory_only)throw Error('מסירה לא אומתה; אין לשלוח שוב');
          alert('משוב מצב נמסר ואומת. מזהה הודעה: '+result.receipt);
        }finally{dirty=false;if(advisory.isConnected)advisory.disabled=false}
        await render(id);
      }));
      advisory.disabled=!s.automatic_feedback||!!s.pending_feedback;
      lifecycle.append(advisory);

    }
    if(plan){
      lifecycle.append(el('p','ספק ביקורת: '+(s.review_provider==='chatgpt'?'ChatGPT חיצוני':'מודל מקומי')),
        el('p','משוב אוטומטי: '+(s.automatic_feedback?'מוגדר; כפוף לאימות והסכמה':'כבוי')),
        el('p','משובים שנשמרו בתקציב: '+(s.total_feedback||0)+' / '+s.max_feedback));
      const delivery=s.pending_feedback?'ממתין לאימות מסירה; אין ניסיון חוזר':
        s.last_feedback_receipt?'קיימת קבלת מסירה קודמת':'טרם נרשמה קבלת מסירה';
      lifecycle.append(el('p','מסירה: '+delivery));
      if(s.last_feedback_at)lifecycle.append(el('p','משוב אחרון שנרשם: '+new Date(s.last_feedback_at*1000).toLocaleString()));
      if(s.last_error)lifecycle.append(el('p','תקלה מדווחת: '+s.last_error));
      if(!terminal){
        const toggle=button(s.enabled?'השהה פיקוח':'חדש פיקוח',()=>safe(async()=>{
          if(opened!==id||selected!==id||!lifecycle.isConnected)throw Error('השיחה השתנתה');
          if(dirty&&!confirm('להשליך עריכה מקומית שלא נשמרה ולעדכן את מצב הפיקוח?'))return;
          if(!s.enabled&&!confirm('לחדש פיקוח על היעד הקיים? אין בכך הרשאת שליחה חדשה.'))return;
          await api(path(id)+'/lifecycle',{expected_revision:s.revision,operation:s.enabled?'pause':'resume',user_confirmed:true});
          dirty=false;await render(id);
        }));
        if(!s.enabled&&s.pending_feedback)toggle.disabled=true;
        lifecycle.append(toggle);
      }
    }
    if(plan&&s.state!=='deleted'){
      for(const [operation,label] of [['cancel','בטל פיקוח'],['delete','מחק פיקוח']]){
        if(operation==='cancel'&&terminal)continue;
        const control=button(label,()=>safe(async()=>{
          if(opened!==id||selected!==id||!lifecycle.isConnected)throw Error('השיחה השתנתה');
          if(!confirm(label+' עבור השיחה הנוכחית בלבד? המשימות, הקוד וההיסטוריה יישמרו.'))return;
          await api(path(id)+'/lifecycle',{expected_revision:s.revision,operation,user_confirmed:true});
          dirty=false;await render(id);
        }));
        control.disabled=!!s.pending_feedback;
        lifecycle.append(control);
      }
    }
    const overview=el('details');
    overview.append(el('summary','כל המפקחים העצמאיים'));
    const records=el('section');
    const refreshList=button('הצג רשימת מפקחים',()=>safe(async()=>{
      const result=await api('/execution-supervisors');
      if(opened!==id||!overview.isConnected)return;
      records.replaceChildren();
      for(const item of result.supervisors||[]){
        records.append(el('p',(item.chat_id===id?'שיחה נוכחית: ':item.chat_id+' · ')+item.state+' · '+(item.enabled?'פעיל':'לא פעיל')));
      }
      if(!result.supervisors?.length)records.append(el('p','אין מפקחים רשומים'));
    }));
    overview.append(refreshList,records);
    lifecycle.append(overview,el('p','פיקוח מקביל אינו מחייב שימוש בדפדפן. מסירה אוטומטית נשארת בערוץ משותף אחד, בכפוף להרשאה.'));
    body.append(lifecycle);
    if(plan){
      body.append(el('h3','היעד המקורי'),el('p',plan.goal));
      const steps=el('ul');for(const step of plan.steps)steps.append(el('li',((s.verified_steps||[]).includes(step.id)?'✓ ':'○ ')+step.objective));body.append(steps);
      body.append(el('p','קריטריונים פתוחים: '+(s.missing_criteria||[]).join(', ')),el('p','משובים: '+s.total_feedback+'/'+s.max_feedback));
      if(s.pending_feedback)body.append(el('p','משוב ממתין לאימות מסירה. אין לשלוח שוב באופן אוטומטי.'));
      if(s.guidance)body.append(el('h3','הנחיית המפקח'),el('p',s.guidance));
      if(terminal){
        body.append(button('הגדרת יעד חדש',()=>safe(async()=>{newPlan=true;dirty=true;await render(id)})));
        return;
      }
      const editor=el('details');
      editor.append(el('summary','עריכת שלבי התוכנית'));
      const draft=JSON.parse(JSON.stringify(plan));
      draft.version+=1;
      for(const step of draft.steps)step.plan_version=draft.version;
      const edits=el('section');
      const drawSteps=()=>{
        edits.replaceChildren();
        for(const step of draft.steps){
          const line=el('section');
          const objective=field('מטרת שלב '+step.id,'text',step.objective);
          objective.input.oninput=()=>{step.objective=objective.input.value;dirty=true};
          const remove=button('הסר שלב '+step.id,()=>{
            if(draft.steps.length<=1)return;
            if(!confirm('להסיר את השלב ואת ההפניות אליו מהתוכנית המוצעת? תנאי הסיום המקוריים נשמרים.'))return;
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
      const saveEdit=button('שמור גרסת תוכנית חדשה',()=>safe(async()=>{
        if(opened!==id||selected!==id||!editor.isConnected)throw Error('השיחה השתנתה');
        if(!confirm('לשמור את השינויים בתוכנית? הפיקוח יושהה, אישורי ביקורת ישנים יבוטלו ומשוב אוטומטי יכובה עד להגדרה מפורשת.'))return;
        await api(path(id)+'/plan-edit',{expected_revision:s.revision,plan:draft,user_confirmed:true});
        dirty=false;await render(id);
      }));
      saveEdit.disabled=!!s.pending_feedback;
      editor.append(edits,saveEdit,el('p','היעד, המגבלות ותנאי הסיום המקוריים נשמרים.'));
      body.append(editor);
      const provider=s.review_provider||'local';
      const providerPanel=el('section');
      providerPanel.append(el('h3','מפקח חכם'));
      const providerChoice=selectField('ספק מפקח',[['local','מודל מקומי'],['chatgpt','ChatGPT — שיחת ביקורת נפרדת']]);
      providerChoice.input.value=provider;
      const rolePrompt=el('textarea');rolePrompt.rows=2;rolePrompt.maxLength=1200;
      rolePrompt.value=s.review_role_prompt||'';rolePrompt.placeholder='דגש נוסף למפקח (רשות)';
      providerPanel.append(providerChoice.wrap,rolePrompt);
      const saveProvider=button('שמור מפקח',()=>safe(async()=>{
        if(opened!==id||selected!==id)throw Error('השיחה שנבחרה השתנתה');
        await api(path(id)+'/provider',{expected_revision:s.revision,provider:providerChoice.input.value,role_prompt:rolePrompt.value});
        dirty=false;await render(id);
      }));
      providerPanel.append(saveProvider);
      providerPanel.addEventListener('input',()=>{dirty=true});
      if(!s.enabled||s.pending_feedback){providerChoice.input.disabled=true;rolePrompt.disabled=true;saveProvider.disabled=true}
      if(provider==='chatgpt'){
        providerPanel.append(el('p','מצב ביקורת נפרדת: ללא מודל מקומי. הצג את חבילת הראיות לפני שיתוף; אין שליחה או המשך ביצוע אוטומטיים.'));
        const preview=el('textarea');preview.rows=7;preview.readOnly=true;
        const reply=el('textarea');reply.rows=5;reply.placeholder='הדבק כאן תשובת ביקורת JSON מהשיחה הנפרדת';
        const confirmReview=field('בדקתי את התשובה וברצוני לשמור אותה כהמלצה בלבד','checkbox',false);
        let exchange=null;
        const prepare=button('הכן חבילת ביקורת',()=>safe(async()=>{
          if(dirty&&!exchange)throw Error('שמור את בחירת המפקח לפני הכנת חבילה');
          const current=await api(path(id));
          exchange=await api(path(id)+'/external-preview',{expected_revision:current.state.revision});
          preview.value=exchange.prompt;reply.value='';confirmReview.input.checked=false;dirty=true;
          preview.setAttribute('aria-label',exchange.disclosure_notice||'בדוק את מלוא תוכן החבילה לפני שיתוף');
        }));
        const copy=button('העתק חבילת ביקורת',()=>safe(async()=>{
          if(!exchange)throw Error('הכן חבילת ביקורת תחילה');
          await navigator.clipboard.writeText(preview.value);
          toast('חבילת הביקורת הועתקה; לא נשלחה הודעה');
        }));
        const submit=button('שמור ביקורת',()=>safe(async()=>{
          if(!exchange||!confirmReview.input.checked)throw Error('נדרשת חבילה פעילה ובדיקת המשתמש');
          const current=await api(path(id));
          await api(path(id)+'/external-import',{expected_revision:current.state.revision,reply_text:reply.value,user_confirmed:true});
          dirty=false;await render(id);
        }));
        providerPanel.append(prepare,preview,copy,reply,confirmReview.wrap,submit);
        const invite=el('textarea');invite.rows=4;invite.readOnly=true;
        invite.placeholder='הזמנה קצרה לצ׳אט מפקח המחובר ל־MCP';
        const approveHandoff=button('אשר שיתוף עם מפקח MCP',()=>safe(async()=>{
          if(!exchange)throw Error('הכן ובדוק את מלוא חבילת הביקורת תחילה');
          if(opened!==id||selected!==id)throw Error('השיחה המקומית השתנתה');
          if(!confirm('לאפשר קריאת חבילת הראיות המוצגת דרך MCP מורשה למשך עשר דקות? אין שליחה אוטומטית או הרשאת ביצוע.'))return;
          const current=await api(path(id));
          const grant=await api(path(id)+'/external-mcp-approve',{expected_revision:current.state.revision,review_id:exchange.review_id,context_digest:exchange.context_digest,user_confirmed:true});
          invite.value='Review the explicitly approved evidence as an independent advisory reviewer. Call execution_supervisor_external_mcp_fetch with '+JSON.stringify({chat_id:id,review_id:grant.review_id,context_digest:grant.context_digest})+'. Then submit the matching structured ExternalReviewReply JSON via execution_supervisor_external_mcp_submit using the same chat_id, review_id and context_digest plus reply_text. Submission is advisory and awaits human confirmation. Do not execute or send messages to the worker. This invitation expires in 10 minutes.';
          dirty=true;
        }));
        const copyInvite=button('העתק הזמנה קצרה למפקח',()=>safe(async()=>{
          if(!invite.value)throw Error('אשר את השיתוף תחילה');
          await navigator.clipboard.writeText(invite.value);
          toast('ההזמנה הועתקה, ללא תוכן הראיות וללא שליחה');
        }));
        providerPanel.append(el('p','מפקח MCP: פתח שיחת ChatGPT נפרדת המחוברת ל־MellowCodex, אשר את החבילה ושלח לה את ההזמנה הקצרה. לאחר בדיקת התשובה אשר שמירת ביקורת. אין צורך להעתיק את הראיות.'),approveHandoff,invite,copyInvite);
        const returned=s.external_review_pending?.mcp_submission;
        if(returned){
          const returnedBox=el('section');
          returnedBox.append(el('h3','ביקורת שהתקבלה — ממתינה לבדיקה ואישור'),
            el('p','מקור מדווח: MCP; זהות החשבון המרוחק לא אומתה. אין הרשאת ביצוע.'),
            el('p','זמן קבלה: '+new Date(returned.received_at*1000).toLocaleString()));
          const inspected=el('pre',JSON.stringify(returned.reply?.review||{},null,2));
          inspected.style.whiteSpace='pre-wrap';inspected.style.overflowWrap='anywhere';
          returnedBox.append(inspected);
          const confirmReturned=button('אשר את הביקורת שהוצגה',()=>safe(async()=>{
            if(opened!==id||selected!==id||!returnedBox.isConnected)throw Error('השיחה השתנתה');
            if(!confirm('לשמור את הביקורת המוצגת כהמלצה בלבד? הראיות ייבדקו מחדש.'))return;
            confirmReturned.disabled=true;
            try{
              await api(path(id)+'/external-mcp-confirm',{expected_revision:s.revision,submission_id:returned.submission_id,user_confirmed:true});
              dirty=false;await render(id);
            }finally{if(confirmReturned.isConnected)confirmReturned.disabled=false}
          }));
          if(!s.enabled||s.pending_feedback)confirmReturned.disabled=true;
          returnedBox.append(confirmReturned,el('p','אם הראיות השתנו, השרת ידחה את האישור. רענן את המצב לפני הכנת חבילה חדשה.'));
          providerPanel.append(returnedBox);
          prepare.disabled=true;approveHandoff.disabled=true;submit.disabled=true;
        }
        if(s.external_review_pending?.mcp_handoff){
          const expires=new Date(s.external_review_pending.mcp_handoff.expires_at*1000);
          providerPanel.append(el('p','אישור שיתוף אחרון עד '+expires.toLocaleTimeString()+'; התוקף תלוי גם בראיות העדכניות.'));
        }
        if(!s.enabled||s.pending_feedback)approveHandoff.disabled=true;
        const apiModel=field('מודל OpenAI API','text','gpt-4.1-mini');
        const apiReview=button('בקש ביקורת ישירה דרך OpenAI API',()=>safe(async()=>{
          if(!exchange)throw Error('הכן ובדוק חבילת ביקורת תחילה');
          if(!confirm('לשלוח את חבילת הראיות המוצגת ל־OpenAI API? הפעולה עשויה לעלות כסף ונדרש מפתח API בשירות המקומי.'))return;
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
          const history=el('details');history.append(el('summary','היסטוריית ביקורות ('+s.external_review_history.length+')'));
          for(const entry of [...s.external_review_history].reverse()){
            const item=el('section');
            item.append(el('p',(entry.recorded_at?new Date(entry.recorded_at*1000).toLocaleString():'זמן לא ידוע')+' · '+(entry.source||'מקור לא ידוע')),
              el('p',entry.classification||''),el('p',entry.explanation||''));
            if(entry.evidence_action_ids?.length)item.append(el('p','ראיות: '+entry.evidence_action_ids.join(', ')));
            item.append(el('p','רשומה היסטורית; אינה הרשאה לפעולה.'));
            history.append(item);
          }
          providerPanel.append(history);
        }
        providerPanel.append(button('בדוק אם התקבלה ביקורת',()=>safe(async()=>{
          if(opened!==id||selected!==id)throw Error('השיחה השתנתה');
          if(dirty&&!confirm('לרענן מצב ולהשליך טיוטה מקומית שלא נשמרה?'))return;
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
        reviewBox.append(el('h3',data.source==='approved_mcp_handoff'?'ביקורת שהתקבלה דרך MCP ואושרה (ייעוץ בלבד)':data.source==='openai_api_review'?'ביקורת OpenAI API (ייעוץ בלבד)':data.provider==='chatgpt'?'ביקורת ChatGPT שסופקה על ידי המשתמש (ייעוץ בלבד)':'הערכת מודל מקומי (ייעוץ בלבד)'),el('p',result.current?'מבוססת על הראיות הנוכחיות':'הראיות השתנו; הערכה קודמת בלבד'),
          el('p',data.classification||''),el('p',data.explanation||''));
        if(result.current&&data.next_step_id){
          const nextStep=plan.steps.find(x=>x.id===data.next_step_id);
          if(nextStep)reviewBox.append(el('p','שלב מוצע לעיון: '+nextStep.objective));
        }
        if(data.evidence_action_ids?.length)reviewBox.append(el('p','מזהי ראיות: '+data.evidence_action_ids.join(', ')));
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
        body.append(el('p','הערכה מקומית אוטומטית: '+(attempt?attempt.status+' · '+attempt.count+'/20':'ממתינה לראיות חדשות')));
      }
      if(s.automatic_feedback&&s.feedback_url!==v.connection.url){
        body.append(el('p','כתובת השיחה השתנתה. יש לכבות את המשוב החיצוני ולבחור מחדש בהפעלתו עבור הכתובת הנוכחית.'));
      }
      if(provider==='local'&&s.enabled&&!s.pending_feedback){
        const assessButton=button('הערכת ראיות באמצעות המודל המקומי',()=>safe(async()=>{
          if(dirty){toast('שמור את ההגדרות או רענן לפני הערכה חדשה');return}
          assessButton.disabled=true;dirty=true;
          const controls=Array.from(form.querySelectorAll('input,select,textarea,button')).map(node=>[node,node.disabled]);
          for(const [node] of controls)node.disabled=true;
          try{
            const result=await api(path(id)+'/review',{expected_revision:s.revision});
            if(opened!==id||!dialog.open||!reviewBox.isConnected)return;
            dirty=false;await render(id);
            if(!result.revision&&opened===id&&dialog.open)toast(result.review?.explanation||'הערכה זמינה');
          }finally{assessButton.disabled=false;for(const [node,disabled] of controls)node.disabled=disabled;if(reviewBox.isConnected)dirty=false}
        }));body.append(assessButton);
      }
      const review=s.review_context;
      if(review){
        body.append(el('h3','הפעולות הבאות'));
        const next=el('ul');
        for(const step of review.ready_steps||[])next.append(el('li',step.objective));
        for(const c of review.remaining_acceptance||[])next.append(el('li',c.step_id+': '+c.description));
        body.append(next);
        if(review.repeated_read_evidence)body.append(el('p','זוהו קריאות חוזרות ללא ראיה חדשה: '+review.repeated_read_evidence.consecutive_redundant_reads));
        if(review.scope_review_candidates?.length)body.append(el('p','פעולות לבדיקה מול היקף המשימה: '+review.scope_review_candidates.length+' (חשד בלבד)'));
        if(review.reply_review){
          const observed=review.reply_review;
          body.append(el('p','מצב הערכת התגובה: '+observed.classification));
          if(observed.excerpt){
            body.append(el('h3',observed.historical?'תגובה קודמת (לא עדכנית)':'תגובה אחרונה שנקלטה'),
              el('p',observed.excerpt),
              el('p','הטקסט נועד לביקורת בלבד; אינו אישור לפעולה או לשליחה אוטומטית.'));
          }
        }
        if(review.local_activity){
          const activity=review.local_activity;
          body.append(el('p','פעילות מקומית אחרונה: '+new Date(activity.last_observed_at*1000).toLocaleString()));
          if(activity.idle_threshold_reached)body.append(el('p','לא נרשמה פעילות מקומית חדשה מעבר לסף שנקבע. מצב ההקלדה בצ׳אט המרוחק אינו ידוע.'));
        }
        const failed=(review.recent_actions||[]).filter(a=>a.reported_failure);
        if(failed.length)body.append(el('p','פעולות אחרונות שדיווחו על כשל: '+failed.length));
        if(review.verified_evidence?.length)body.append(el('p','ראיות מאומתות: '+review.verified_evidence.length));
        if(review.advisory)body.append(el('p',review.advisory.classification+' · '+review.advisory.message));
        if(review.continuity_due?.length){
          const docs=el('ul');for(const item of review.continuity_due)docs.append(el('li',item.description));body.append(el('h3','תיעוד חסר לפי תנאי הקבלה'),docs);
        }
      }
    }
    const form=el('form');form.addEventListener('input',()=>{dirty=true});
    const fields={enabled:field('פיקוח פעיל','checkbox',s.enabled),automatic_feedback:field('אפשר משוב אוטומטי לשיחה המקושרת','checkbox',s.automatic_feedback),automatic_review:field('הערכה סמנטית מקומית אוטומטית (ייעוץ בלבד)','checkbox',s.automatic_review??false),idle_seconds:field('השהיית חוסר פעילות (שניות)','number',s.idle_seconds||30),max_no_progress:field('משובים מרביים ללא התקדמות','number',s.max_no_progress||3),max_feedback:field('מגבלת משובים כוללת','number',s.max_feedback||20),remind_index:field('תזכורת לעדכון האינדקס הקיים','checkbox',s.remind_index??true),remind_checkpoint:field('תזכורת לעדכון נקודת המשך','checkbox',s.remind_checkpoint??true)};
    for(const [k,min,max] of [['idle_seconds',10,3600],['max_no_progress',1,10],['max_feedback',1,100]]){fields[k].input.min=min;fields[k].input.max=max;fields[k].input.required=true}
    if(s.review_provider==='chatgpt'){fields.automatic_review.input.checked=false;fields.automatic_review.input.disabled=true;}
    if(!plan)fields.enabled.input.checked=true;
    if(plan&&s.state==='done')fields.enabled.input.disabled=true;
    if(!plan){fields.automatic_feedback.input.checked=false;fields.automatic_review.input.checked=false;}
    for(const f of Object.values(fields))form.append(f.wrap);
    const initialSettings=Object.fromEntries(Object.entries(fields).map(([k,f])=>[k,f.input.type==='checkbox'?f.input.checked:Number(f.input.value)]));
    let request,anchor,readPlan;
    if(!plan){
      body.append(el('p','בחר את הבקשה המקורית. ניתן להכין טיוטה מתוך רשימת השלבים בבקשה, לערוך אותה ולהוסיף תנאי קבלה מדידים. הטיוטה אינה מפעילה כלים.'));
      const availableRequests=v.requests.filter(r=>!newPlan||r.created>s.request_created);
      const availableTasks=v.tasks.filter(t=>!newPlan||t.id!==s.task_id);
      request=selectField('בקשה מקורית',availableRequests.map(r=>[r.id,r.text.slice(0,140)]));
      anchor=selectField('משימת עוגן',availableTasks.map(t=>[t.id,t.goal.slice(0,120)+' · '+t.state]));
      const preview=el('p'),draftStatus=el('p');
      const constraints=el('textarea');constraints.rows=3;constraints.placeholder='מגבלות מקוריות, אחת בכל שורה';
      const stepsHost=el('section'),finalHost=el('section');
      const rows=[],finals=[];
      const action=(label,fn)=>{const b=el('button',label);b.type='button';b.onclick=()=>{dirty=true;fn()};return b};
      const valueField=(label,placeholder)=>{const f=field(label,'text','');f.input.placeholder=placeholder;return f};
      function criterion(host,items){
        const node=el('fieldset');
        const description=valueField('תנאי קבלה','מה צריך להיות מוכח?');
        const tool=valueField('כלי שמחזיר ראיה','read_file / candidate_inspect / ...');
        const key=valueField('שם שדה בתוצאת הכלי','path / content / revision / ...');
        const value=valueField('ערך צפוי מדויק','טקסט או ערך מספרי/בוליאני');
        const type=selectField('סוג ערך',[['text','טקסט'],['json','ערך JSON']]);
        const kind=selectField('דרישת תיעוד',[['','רגיל'],['index','אינדקס'],['checkpoint','נקודת המשך']]);
        const record={description,tool,key,value,type,kind,node};
        const remove=action('הסר תנאי',()=>{items.splice(items.indexOf(record),1);node.remove()});
        node.append(description.wrap,tool.wrap,key.wrap,value.wrap,type.wrap,kind.wrap,remove);
        items.push(record);host.append(node);return record;
      }
      function step(text=''){
        if(rows.length>=40)throw Error('אפשר להגדיר עד 40 שלבים');
        const node=el('fieldset'),objective=valueField('מטרת השלב','תוצאה נדרשת');
        objective.input.value=text;
        const host=el('section'),items=[],record={node,objective,items};
        rows.push(record);
        node.append(objective.wrap,host,action('הוסף תנאי קבלה',()=>criterion(host,items)),
          action('הסר שלב',()=>{rows.splice(rows.indexOf(record),1);node.remove()}));
        stepsHost.append(node);criterion(host,items);return {record,host};
      }
      function draft(){
        const original=availableRequests.find(r=>r.id===request.input.value);
        if(!original){preview.textContent='אין בקשה מקורית זמינה';return}
        if(rows.length&&!confirm('להחליף את טיוטת השלבים הנוכחית?'))return;
        preview.textContent=original.text;
        stepsHost.replaceChildren();rows.length=0;
        const marked=original.text.split(/\r?\n/).map(line=>line.match(/^\s*(?:\d+[.)]|[-*•])\s+(.+)\s*$/)).filter(Boolean).map(m=>m[1]);
        // Preserve original wording; do not invent subgoals or tool evidence.
        const objectives=marked.length>1?marked:[original.text.trim()];
        for(const text of objectives.slice(0,40))step(text.slice(0,2400));
        if(objectives.length>40)preview.textContent+='\nיש יותר מ-40 פריטים בבקשה; יש לצמצם את התוכנית לפני שמירה.';
      }
      function fillCriterion(c,data){
        c.description.input.value=data.description||'';c.tool.input.value=data.tool||'';
        c.key.input.value=data.result_field||'';c.value.input.value=data.expected_json||'';
        c.type.input.value='json';c.kind.input.value=data.continuity_kind||'';
      }
      async function semanticDraft(){
        if(!request.input.value||!anchor.input.value)throw Error('בחר בקשה ומשימת עוגן');
        if(rows.length&&!confirm('להחליף את טיוטת השלבים הנוכחית?'))return;
        const requestId=request.input.value,anchorId=anchor.input.value;
        draftStatus.textContent='מכין הצעת תוכנית במודל המקומי. אין ביצוע פעולות.';
        const before=JSON.stringify([constraints.value,...Array.from(form.querySelectorAll('input,select,textarea')).map(e=>e.type==='checkbox'?e.checked:e.value)]);
        let proposal;
        try{proposal=await api(path(id)+'/draft',{request_message_id:requestId,anchor_task_id:anchorId})}
        catch(error){draftStatus.textContent='טיוטת המודל לא התקבלה';throw error}
        const after=JSON.stringify([constraints.value,...Array.from(form.querySelectorAll('input,select,textarea')).map(e=>e.type==='checkbox'?e.checked:e.value)]);
        if(opened!==id||!dialog.open||!form.isConnected||requestId!==request.input.value||anchorId!==anchor.input.value||before!==after)return;
        if(!proposal.review_required||proposal.registered!==false||proposal.executed!==false)throw Error('תשובת טיוטה לא תקינה');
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
        draftStatus.textContent='טיוטה בלבד ('+(proposal.model||'מודל מקומי')+'). יש לבדוק ולהשלים שדות חסרים לפני שמירה. '+(data.notes||[]).join(' · ');
        dirty=true;
      }
      function serialize(items,prefix){
        if(!items.length)throw Error('נדרש לפחות תנאי קבלה אחד');
        return items.map((c,i)=>{
          const description=c.description.input.value.trim(),tool=c.tool.input.value.trim(),key=c.key.input.value.trim();
          if(!description||!tool||!key)throw Error('יש להשלים תיאור, שם כלי ושדה ראיה לכל תנאי');
          if(['exit_code','verified','status','success','ok'].includes(key))throw Error('תנאי קבלה דורש שדה ראיה קונקרטי, לא דגל הצלחה בלבד');
          if(!c.value.input.value.trim())throw Error('יש להזין ערך צפוי (השתמש ב-JSON עבור מחרוזת ריקה)');
          const value=c.type.input.value==='json'?JSON.parse(c.value.input.value):c.value.input.value;
          const expected={tool,result_equals:{[key]:value}};
          if(c.kind.input.value)expected.continuity_kind=c.kind.input.value;
          return {id:prefix+'-'+(i+1),description,verifier_type:'custom',expected};
        });
      }
      readPlan=()=>{
        const original=availableRequests.find(r=>r.id===request.input.value);
        if(!original||!anchor.input.value||!rows.length)throw Error('נדרשות בקשה מקורית, משימת עוגן ושלב');
        const steps=rows.map((r,i)=>{
          const objective=r.objective.input.value.trim();if(!objective)throw Error('מטרת שלב חסרה');
          return {id:'step-'+(i+1),plan_version:1,objective,dependencies:i?['step-'+i]:[],acceptance:serialize(r.items,'accept-'+(i+1))};
        });
        return {request_message_id:original.id,plan:{task_id:anchor.input.value,goal:original.text,version:1,constraints:constraints.value.split(/\r?\n/).map(x=>x.trim()).filter(Boolean),steps,completion_criteria:serialize(finals,'final')}};
      };
      request.input.onchange=()=>{const original=availableRequests.find(r=>r.id===request.input.value);preview.textContent=original?.text||''};
      request.input.onchange();
      const aiDraft=action('הכן טיוטה באמצעות המודל המקומי',()=>safe(async()=>{aiDraft.disabled=true;try{await semanticDraft()}finally{aiDraft.disabled=false}}));
      form.append(request.wrap,anchor.wrap,preview,el('label','מגבלות היעד'),constraints,action('הכן טיוטה מהבקשה',draft),aiDraft,draftStatus,stepsHost,action('הוסף שלב',()=>step()),el('h3','תנאי קבלה סופיים'),finalHost,action('הוסף תנאי סופי',()=>criterion(finalHost,finals)));
      criterion(finalHost,finals);
      if(newPlan)form.append(action('חזור ליעד הקודם',()=>{newPlan=false;dirty=false;safe(()=>render(id))}));
    }
    const save=el('button',plan?'שמור הגדרות':'התחל פיקוח');save.type='submit';form.append(save);
    form.onsubmit=e=>{e.preventDefault();safe(async()=>{
      if(opened!==id||selected!==id)throw Error('השיחה שנבחרה השתנתה');
      const data=Object.fromEntries(Object.entries(fields).map(([k,f])=>[k,f.input.type==='checkbox'?f.input.checked:Number(f.input.value)]));
      if(data.automatic_feedback&&(!plan||!s.automatic_feedback)&&!confirm('לאפשר שליחת משוב אוטומטי מוגבל לכתובת השיחה השמורה, רק לאחר בקשת המשך מפורשת מהצ׳אט?'))return;
      if(plan){
        if(s.state==='done')delete data.enabled;
        const changed=Object.fromEntries(Object.entries(data).filter(([k,value])=>value!==initialSettings[k]));
        if(Object.keys(changed).length)await api(path(id)+'/settings',{expected_revision:s.revision,...changed});
      }
      else{const proposed=readPlan();delete data.enabled;await api(path(id)+'/start',{...proposed,...data});newPlan=false}
      dirty=false;await render(id);toast('הגדרות הפיקוח נשמרו');
    })};
    body.append(form);
    body.append(button('רענן מצב',()=>safe(async()=>{dirty=false;await render(id)})));
  }
  trigger.onclick=()=>safe(async()=>{if(!selected){toast('בחר שיחה תחילה');return}opened=selected;dirty=false;dialog.showModal();await render(opened);if(!dialog.open||!opened)return;refreshTimer=setInterval(async()=>{if(!dialog.open||dirty||rendering||opened!==selected)return;rendering=true;try{await render(opened,true)}catch(error){console.warn('Supervisor status refresh',error)}finally{rendering=false}},5000)});
})();
