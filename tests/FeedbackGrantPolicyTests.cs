using System;
using System.Collections.Generic;
namespace MellowOwner {
static class FeedbackGrantPolicyTests {
 static int count;
 static void Check(bool value,string name){if(!value)throw new Exception(name);count++;Console.WriteLine("PASS "+name);}
 static void Reject(Action a,string name){bool rejected=false;try{a();}catch(Exception){rejected=true;}Check(rejected,name);}
 static Dictionary<string,object> Q(string cmd,long rev=0){return new Dictionary<string,object>{{"command",cmd},{"chat_id",new string('a',32)},{"expected_feedback_revision",rev},{"scope","status_advisory"},{"target_url","https://chatgpt.com/g/project/c/conversation"},{"connector_fingerprint",new string('b',64)},{"ttl_seconds",3600}};}
 static bool Consent(Dictionary<string,object> p,long now){return (bool)FeedbackGrantPolicy.Status(p,Q("feedback_grant_status"),now)["consent_recorded"];}
 public static int Main(){
  var p=new Dictionary<string,object>{{"revision",3},{"default","full"}};
  Check(!Consent(p,100),"default deny even when development full");
  Reject(()=>Program.Data(Q("feedback_grant_set")),"executor cannot create grant");
  Reject(()=>Program.Data(Q("feedback_grant_revoke")),"executor cannot revoke grant");
  var q=Q("feedback_grant_set");q["scope"]="execute";Reject(()=>FeedbackGrantPolicy.Apply(p,q,100),"invalid scope");
  q=Q("feedback_grant_set");q["target_url"]="https://chatgpt.com/c/x?extra=1";Reject(()=>FeedbackGrantPolicy.Apply(p,q,100),"ambiguous target");
  q=Q("feedback_grant_set");q["connector_fingerprint"]="caller";Reject(()=>FeedbackGrantPolicy.Apply(p,q,100),"invalid fingerprint");
  q=Q("feedback_grant_set");q["ttl_seconds"]=0;Reject(()=>FeedbackGrantPolicy.Apply(p,q,100),"zero duration");
  q=Q("feedback_grant_set");q["ttl_seconds"]=2592001;Reject(()=>FeedbackGrantPolicy.Apply(p,q,100),"excess duration");
  FeedbackGrantPolicy.Apply(p,Q("feedback_grant_set"),100);
  Check(Consent(p,101),"recorded exact consent");
  var s=FeedbackGrantPolicy.Status(p,Q("feedback_grant_status"),101);
  Check(!(bool)s["dispatch_authorized"],"consent is not dispatch authority");
  Check((string)s["target_url"]=="https://chatgpt.com/g/project/c/conversation","exact target retained");
  Check((string)s["connector_fingerprint"]==new string('b',64),"exact connector retained");
  Check((int)p["revision"]==3,"development policy revision unchanged");
  var other=Q("feedback_grant_status");other["chat_id"]=new string('c',32);
  Check(!(bool)FeedbackGrantPolicy.Status(p,other,101)["consent_recorded"],"other chat denied");
  p=Program.Parse(Program.Json.Serialize(p));
  Check(Consent(p,102),"serialized state survives reload");
  var corrupt=Program.Parse(Program.Json.Serialize(p));
  var records=(Dictionary<string,object>)corrupt["feedback_grants"];
  ((Dictionary<string,object>)records[new string('a',32)])["scope"]="execute";
  Reject(()=>Consent(corrupt,102),"corrupt persisted scope rejected");
  Reject(()=>Program.Data(Q("feedback_grant_status")),"executor cannot access owner grant records");
  Check(!Consent(p,3700),"expired grant denied");
  Reject(()=>FeedbackGrantPolicy.Apply(p,Q("feedback_grant_revoke",0),102),"stale revision rejected");
  FeedbackGrantPolicy.Apply(p,Q("feedback_grant_revoke",1),102);
  Check(!Consent(Program.Parse(Program.Json.Serialize(p)),103),"revocation survives reload");
  Check(FeedbackGrantPolicy.Revision(p)==2,"revision monotonic");
  Console.WriteLine("PASS_COUNT="+count);return 0;
 }
}
}