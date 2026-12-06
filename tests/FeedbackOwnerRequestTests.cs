using System;
using System.Collections.Generic;
namespace MellowOwner {
static class FeedbackOwnerRequestTests {
 static int count;
 static void Check(bool ok,string name){if(!ok)throw new Exception(name);count++;Console.WriteLine("PASS "+name);}
 static void Reject(Action a,string name){bool denied=false;try{a();}catch(Exception){denied=true;}Check(denied,name);}
 public static int Main(){
  string chat=new string('a',32),fp=new string('b',64),url="https://chatgpt.com/c/test-conversation";
  var q=Program.FeedbackOwnerRequest(chat,url,fp,3600,7,false);
  Check((string)q["command"]=="feedback_grant_set","exact grant command");
  Check((string)q["scope"]=="status_advisory","fixed limited scope");
  Check((string)q["chat_id"]==chat&&(string)q["target_url"]==url&&(string)q["connector_fingerprint"]==fp,"exact target and connector");
  Check((long)q["expected_feedback_revision"]==7&&(long)q["ttl_seconds"]==3600,"duration and revision retained");
  Reject(()=>Program.FeedbackOwnerRequest("wrong",url,fp,3600,7,false),"invalid chat rejected");
  Reject(()=>Program.FeedbackOwnerRequest(chat,"https://example.com/c/test",fp,3600,7,false),"invalid origin rejected");
  Reject(()=>Program.FeedbackOwnerRequest(chat,url,"wrong",3600,7,false),"invalid fingerprint rejected");
  Reject(()=>Program.FeedbackOwnerRequest(chat,url,fp,2592001,7,false),"excess duration rejected");
  var rev=Program.FeedbackOwnerRequest(chat,null,null,0,8,true);
  Check((string)rev["command"]=="feedback_grant_revoke"&&rev.Count==3&&(long)rev["expected_feedback_revision"]==8,"minimal revocation request");
  Reject(()=>Program.FeedbackOwnerRequest("wrong",null,null,0,8,true),"invalid revoke target rejected");
  Reject(()=>Program.Data(q),"executor still cannot grant");
  Reject(()=>Program.Data(rev),"executor still cannot revoke");
  var policy=new Dictionary<string,object>{{"feedback_revision",7L}};
  long now=DateTimeOffset.UtcNow.ToUnixTimeSeconds();
  FeedbackGrantPolicy.Apply(policy,q,now);
  var receipt=FeedbackGrantPolicy.Status(policy,q,now);
  Program.VerifyFeedbackOwnerResult(q,receipt);Check(true,"exact grant receipt accepted");
  receipt["connector_fingerprint"]=new string('c',64);
  Reject(()=>Program.VerifyFeedbackOwnerResult(q,receipt),"wrong connector receipt rejected");
  receipt=FeedbackGrantPolicy.Status(policy,q,now);receipt["feedback_revision"]=7L;
  Reject(()=>Program.VerifyFeedbackOwnerResult(q,receipt),"stale receipt rejected");
  FeedbackGrantPolicy.Apply(policy,rev,now);
  var revoked=FeedbackGrantPolicy.Status(policy,rev,now);
  Program.VerifyFeedbackOwnerResult(rev,revoked);Check(true,"exact revoke receipt accepted");
  revoked["consent_recorded"]=true;
  Reject(()=>Program.VerifyFeedbackOwnerResult(rev,revoked),"inconsistent revocation receipt rejected");
  Console.WriteLine("PASS_COUNT="+count);return 0;
 }
}
}