using System;
using System.Collections.Generic;
using System.Text;
namespace MellowOwner {
 static class RemoteReviewTests {
  static void Check(bool ok,string msg){if(!ok)throw new Exception(msg);}
  static Dictionary<string,object> Q(string cmd,string ticket="",string code=""){return new Dictionary<string,object>{{"command",cmd},{"ticket",ticket},{"code",code}};}
  static Dictionary<string,object> Binding(string digest){
   return new Dictionary<string,object>{{"operation","share_review"},{"worker_chat_id",new string('a',32)},{"worker_url","https://chatgpt.com/c/worker-test"},{"objective_id",new string('b',32)},{"plan_version",1},{"supervisor_revision",7},{"review_id",new string('c',32)},{"context_digest",digest},{"submission_id",""},{"reviewer_chat_id",new string('d',32)},{"reviewer_url","https://chatgpt.com/c/reviewer-test"},{"connector_fingerprint",new string('e',64)}};
  }
  static Dictionary<string,object> Prep(Dictionary<string,object> p,string digest,long now){return RemoteReviewOwner.Prepare(p,new Dictionary<string,object>{{"command","remote_review_prepare"},{"binding",Binding(digest)}},now);}
  static string T(Dictionary<string,object> d){return (string)d["ticket"];}
  static void MustReject(Action a){bool denied=false;try{a();}catch{denied=true;}Check(denied,"Expected fail closed");}
  public static int Main(){
   var secret=Encoding.ASCII.GetBytes("12345678901234567890");
   Check(RemoteReviewOwner.Totp(secret,1)=="287082","RFC6238 vector");
   Check(RemoteReviewOwner.Base32(Encoding.ASCII.GetBytes("foo"))=="MZXW6","Base32 vector");
   var p=new Dictionary<string,object>{{"revision",1L}};
   Check((string)Prep(p,new string('a',64),3000)["state"]=="owner_enrollment_required","Must fail closed before enrollment");
   RemoteReviewOwner.Enroll(p);
   var c=(Dictionary<string,object>)p[RemoteReviewOwner.Key];
   c["secret"]=Convert.ToBase64String(secret);
   Check(!RemoteReviewOwner.Status(p).ContainsKey("secret"),"Status must never expose secret");
   var a=Prep(p,new string('a',64),3000);
   Check(T(a)==T(Prep(p,new string('a',64),3000)),"Exact pending request reused");
   var b=Prep(p,new string('b',64),3000);
   Check(T(a)!=T(b),"Changed binding has separate ticket");
   string otp=RemoteReviewOwner.Totp(secret,100);
   var receipt=RemoteReviewOwner.Verify(p,Q("remote_review_verify",T(a),otp),3000);
   Check((bool)receipt["owner_verified"]&&!(bool)receipt["execution_authorized"],"Narrow verified receipt");
   MustReject(()=>RemoteReviewOwner.Verify(p,Q("remote_review_verify",T(a),otp),3000));
   Check(!(bool)RemoteReviewOwner.Verify(p,Q("remote_review_verify",T(b),otp),3000)["owner_verified"],"OTP cannot approve another request");
   for(int i=0;i<4;i++)RemoteReviewOwner.Verify(p,Q("remote_review_verify",T(b),"invalid"),3000);
   Check((string)RemoteReviewOwner.Verify(p,Q("remote_review_verify",T(b),RemoteReviewOwner.Totp(secret,101)),3030)["state"]=="rate_limited","Protected rate limit");
   p["revision"]=2L;
   MustReject(()=>RemoteReviewOwner.Read(p,Q("remote_review_ticket",T(b)),3000));
   RemoteReviewOwner.Revoke(p);
   Check(!(bool)RemoteReviewOwner.Status(p)["enrolled"],"Revoked credential");
   var wrong=Binding(new string('a',64));wrong["operation"]="execute";MustReject(()=>RemoteReviewOwner.ValidateBinding(wrong));
   Console.WriteLine("Remote review owner: RFC vector, enrollment gate, exact scope, one-use approval, replay, rate limit, revision and revoke PASS");
   return 0;
  }
 }
}
