using System;
using System.Collections.Generic;
namespace MellowOwner {
static class FeedbackConsentMatchTests {
 static int count;
 static void Check(bool value,string name){if(!value)throw new Exception(name);count++;Console.WriteLine("PASS "+name);}
 static Dictionary<string,object> Q(){return new Dictionary<string,object>{{"command","feedback_consent_match"},{"chat_id",new string('a',32)},{"scope","status_advisory"},{"target_url","https://chatgpt.com/c/test"},{"connector_fingerprint",new string('b',64)}};}
 static bool Match(Dictionary<string,object> p,Dictionary<string,object> q,long now){
  var r=FeedbackGrantPolicy.CheckPairing(p,q,now);
  if(r.Count!=3||(bool)r["dispatch_authorized"])throw new Exception("Unexpected receipt");
  return (bool)r["consent_matches"];
 }
 public static int Main(){
  var p=new Dictionary<string,object>{{"revision",3},{"default","full"}};
  Check(!Match(p,Q(),100),"absent consent denies");
  var set=Q();set["command"]="feedback_grant_set";set["expected_feedback_revision"]=0;set["ttl_seconds"]=3600;
  FeedbackGrantPolicy.Apply(p,set,100);
  string before=Program.Json.Serialize(p);
  Check(Match(p,Q(),101),"exact match");
  Check(before==Program.Json.Serialize(p),"no policy mutation");
  foreach(var key in new[]{"chat_id","scope","target_url","connector_fingerprint"}){
   var q=Q();q[key]=key=="chat_id"?new string('c',32):key=="connector_fingerprint"?new string('d',64):key=="target_url"?"https://chatgpt.com/c/other":"execute";
   Check(!Match(p,q,101),"mismatch "+key);
  }
  var extra=Q();extra["unexpected"]=true;Check(!Match(p,extra,101),"extra field denied");
  Check(!Match(p,Q(),3700),"expiry denied");
  p=Program.Parse(Program.Json.Serialize(p));
  Check(Match(p,Q(),102),"persisted match");
  FeedbackGrantPolicy.Apply(p,new Dictionary<string,object>{{"command","feedback_grant_revoke"},{"chat_id",new string('a',32)},{"expected_feedback_revision",1}},103);
  Check(!Match(p,Q(),104),"revocation denied");
  Console.WriteLine("PASS_COUNT="+count);return 0;
 }
}
}
