using System;
using System.IO;
using System.IO.Pipes;
using System.Text;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using System.Security.AccessControl;
using System.Security.Principal;
using System.Security.Cryptography;
using System.Text.RegularExpressions;
using System.ServiceProcess;
using System.Runtime.InteropServices;
using System.Threading;
using System.Web.Script.Serialization;
using System.Windows.Forms;
using System.Drawing;
using System.Reflection;
using Microsoft.Win32;
namespace MellowOwner {
static class Native {
 [DllImport("kernel32.dll")] static extern IntPtr GetCurrentProcess();
 [DllImport("advapi32.dll",SetLastError=true)] static extern bool GetKernelObjectSecurity(IntPtr h,uint info,byte[] descriptor,uint length,out uint needed);
 [DllImport("advapi32.dll",SetLastError=true)] static extern bool SetKernelObjectSecurity(IntPtr h,uint info,byte[] descriptor);
 static void AddQueryAce(IntPtr handle,string sid,int mask) {uint size;GetKernelObjectSecurity(handle,4,null,0,out size);if(size==0)throw new Exception("Query ACL read size failed: "+Marshal.GetLastWin32Error());byte[] raw=new byte[size];if(!GetKernelObjectSecurity(handle,4,raw,size,out size))throw new Exception("Query ACL read failed: "+Marshal.GetLastWin32Error());var sd=new RawSecurityDescriptor(raw,0);if(sd.DiscretionaryAcl==null)throw new Exception("Unexpected null service object DACL");var ace=new CommonAce(AceFlags.None,AceQualifier.AccessAllowed,mask,new SecurityIdentifier(sid),false,null);sd.DiscretionaryAcl.InsertAce(sd.DiscretionaryAcl.Count,ace);byte[] updated=new byte[sd.BinaryLength];sd.GetBinaryForm(updated,0);if(!SetKernelObjectSecurity(handle,4,updated))throw new Exception("Query ACL write failed: "+Marshal.GetLastWin32Error());}
 internal static void AllowOwnerIdentityQuery(string sid){AddQueryAce(GetCurrentProcess(),sid,0x1000);IntPtr token;if(!OpenProcessToken(GetCurrentProcess(),0x60008,out token))throw new Exception("Own token ACL access failed: "+Marshal.GetLastWin32Error());try{AddQueryAce(token,sid,8);}finally{CloseHandle(token);}}

 [DllImport("kernel32.dll",SetLastError=true)] internal static extern bool GetNamedPipeServerProcessId(IntPtr h,out uint pid);
 [DllImport("kernel32.dll",SetLastError=true)] internal static extern bool GetNamedPipeClientProcessId(IntPtr h,out uint pid);
 [DllImport("kernel32.dll",SetLastError=true)] static extern IntPtr OpenProcess(uint a,bool i,uint p);
 [DllImport("advapi32.dll",SetLastError=true)] static extern bool OpenProcessToken(IntPtr p,uint a,out IntPtr t);
 [DllImport("advapi32.dll",SetLastError=true)] static extern bool GetTokenInformation(IntPtr t,int cls,IntPtr b,int n,out int needed);
 [DllImport("kernel32.dll")] static extern bool CloseHandle(IntPtr h);
 [DllImport("advapi32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern IntPtr OpenSCManager(string machine,string db,uint a);
 [DllImport("advapi32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern IntPtr OpenService(IntPtr scm,string name,uint a);
 [DllImport("advapi32.dll",SetLastError=true)] static extern bool QueryServiceStatusEx(IntPtr s,int level,IntPtr buf,int size,out int n);
 [DllImport("advapi32.dll")] static extern bool CloseServiceHandle(IntPtr h);
 internal static int Integrity(IntPtr token) {int n;GetTokenInformation(token,25,IntPtr.Zero,0,out n);IntPtr p=Marshal.AllocHGlobal(n);try{if(!GetTokenInformation(token,25,p,n,out n))throw new Exception("Token integrity unavailable");IntPtr sid=Marshal.ReadIntPtr(p);string v=new SecurityIdentifier(sid).Value;return int.Parse(v.Substring(v.LastIndexOf('-')+1));}finally{Marshal.FreeHGlobal(p);}}
 internal static WindowsIdentity Identity(uint pid) {IntPtr p=OpenProcess(0x1000,false,pid);if(p==IntPtr.Zero)throw new Exception("Process identity unavailable");try{IntPtr t;if(!OpenProcessToken(p,8,out t))throw new Exception("Process token query denied");try{return new WindowsIdentity(t);}finally{CloseHandle(t);}}finally{CloseHandle(p);}}
 internal static uint ServicePid() {IntPtr m=OpenSCManager(null,null,1);if(m==IntPtr.Zero)throw new Exception("SCM unavailable");try{IntPtr s=OpenService(m,Program.ServiceName,4);if(s==IntPtr.Zero)throw new Exception("Owner service not installed");try{IntPtr p=Marshal.AllocHGlobal(36);try{int n;if(!QueryServiceStatusEx(s,0,p,36,out n)||Marshal.ReadInt32(p,4)!=4)throw new Exception("Owner service not running");return (uint)Marshal.ReadInt32(p,28);}finally{Marshal.FreeHGlobal(p);}}finally{CloseServiceHandle(s);}}finally{CloseServiceHandle(m);}}
 internal static void VerifyServer(NamedPipeClientStream pipe) {uint pid;if(!GetNamedPipeServerProcessId(pipe.SafePipeHandle.DangerousGetHandle(),out pid)||pid!=ServicePid())throw new Exception("Pipe is not installed owner service");
   using(RegistryKey k=Registry.LocalMachine.OpenSubKey(@"SYSTEM\CurrentControlSet\Services\"+Program.ServiceName)){if(k==null || !string.Equals(Convert.ToString(k.GetValue("ObjectName")),"LocalSystem",StringComparison.OrdinalIgnoreCase))throw new Exception("Service principal mismatch");string path=Convert.ToString(k.GetValue("ImagePath"));string expected=Path.Combine(Program.Home,"bin","MellowOwnerService.exe");if(!string.Equals(path,expected,StringComparison.OrdinalIgnoreCase) && !string.Equals(path,"\""+expected+"\"",StringComparison.OrdinalIgnoreCase))throw new Exception("Service image mismatch");}
   // Fail closed: no fallback to a claimed SID from JSON or a client-provided secret.
   using(WindowsIdentity id=Identity(pid)){if(id.User.Value!="S-1-5-18")throw new Exception("Service token is not LocalSystem");}
 }
}
sealed class BrokerService:ServiceBase {
 volatile bool running;Thread reader,owner;static readonly object Gate=new object();
 public BrokerService(){ServiceName=Program.ServiceName;CanStop=true;AutoLog=false;}
 protected override void OnStart(string[] args){if(WindowsIdentity.GetCurrent().User.Value!="S-1-5-18")throw new Exception("LocalSystem service required");Program.Load();Native.AllowOwnerIdentityQuery(Program.OwnerSid);running=true;reader=new Thread(()=>Listen(false));owner=new Thread(()=>Listen(true));reader.IsBackground=owner.IsBackground=true;reader.Start();owner.Start();}
 protected override void OnStop(){running=false;}
 void Listen(bool control){while(running){try{var acl=new PipeSecurity();acl.SetAccessRuleProtection(true,false);acl.AddAccessRule(new PipeAccessRule(new SecurityIdentifier("S-1-5-18"),PipeAccessRights.FullControl,AccessControlType.Allow));acl.AddAccessRule(new PipeAccessRule(new SecurityIdentifier(control?"S-1-5-32-544":Program.OwnerSid),PipeAccessRights.ReadWrite,AccessControlType.Allow));
 using(var p=new NamedPipeServerStream(control?Program.ControlPipe:Program.DataPipe,PipeDirection.InOut,1,PipeTransmissionMode.Byte,PipeOptions.None,8192,8192,acl)){
 p.WaitForConnection();uint client;if(!Native.GetNamedPipeClientProcessId(p.SafePipeHandle.DangerousGetHandle(),out client))throw new Exception("No client identity");
 string sid=null;int integrity=0;bool admin=false;p.RunAsClient(()=>{using(var id=WindowsIdentity.GetCurrent(true)){sid=id.User.Value;integrity=Native.Integrity(id.Token);admin=new WindowsPrincipal(id).IsInRole(WindowsBuiltInRole.Administrator);}});
 using(var r=new StreamReader(p,Encoding.UTF8,false,4096,true))using(var w=new StreamWriter(p,new UTF8Encoding(false),4096,true)){w.AutoFlush=true;object result;try{
 if(sid!=Program.OwnerSid)throw new Exception("Owner SID mismatch");
 if(control && (!admin||integrity<12288))throw new Exception("Elevated owner required");
 if(!control && integrity>=12288)throw new Exception("Executor must remain unelevated");
 string line=Program.ReadBounded(r);var q=Program.Parse(line);lock(Gate){result=control?Program.Control(q):Program.Data(q);}
 }catch(Exception ex){result=new Dictionary<string,object>{{"ok",false},{"error",ex.Message}};}w.WriteLine(Program.Json.Serialize(result));}
 }}catch(Exception ex){try{Program.Audit("listener_error",new Dictionary<string,object>{{"detail",ex.Message}});}catch{}Thread.Sleep(250);}}}
}
// Scoped consent record only. No dispatch or execution authority is created here.
static class FeedbackGrantPolicy {
 internal const string Scope="status_advisory";
 static bool Match(string value,string pattern){return value!=null&&System.Text.RegularExpressions.Regex.IsMatch(value,pattern,System.Text.RegularExpressions.RegexOptions.CultureInvariant);}
 static string Text(Dictionary<string,object> d,string key){object v;return d.TryGetValue(key,out v)?v as string:null;}
 static long Integer(Dictionary<string,object> d,string key,long fallback){object v;if(!d.TryGetValue(key,out v))return fallback;if(v is int)return (int)v;if(v is long)return (long)v;throw new Exception("Invalid integer: "+key);}
 static string Chat(Dictionary<string,object> q){string s=Text(q,"chat_id");if(!Match(s,@"\A[a-f0-9]{32}\z"))throw new Exception("Exact chat ID required");return s;}
 static Dictionary<string,object> Grants(Dictionary<string,object> policy){object raw;if(!policy.TryGetValue("feedback_grants",out raw))return new Dictionary<string,object>();var result=raw as Dictionary<string,object>;if(result==null)throw new Exception("Invalid feedback grant state");return result;}
 internal static long Revision(Dictionary<string,object> policy){long n=Integer(policy,"feedback_revision",0);if(n<0)throw new Exception("Invalid feedback revision");return n;}
 internal static Dictionary<string,object> Status(Dictionary<string,object> policy,Dictionary<string,object> q,long now){
  string chat=Chat(q);object raw;var answer=new Dictionary<string,object>{{"ok",true},{"feedback_revision",Revision(policy)},{"chat_id",chat},{"consent_recorded",false},{"dispatch_authorized",false}};
  if(!Grants(policy).TryGetValue(chat,out raw))return answer;
  var grant=raw as Dictionary<string,object>;if(grant==null)throw new Exception("Invalid feedback grant");
  long expires=Integer(grant,"expires_at",0);
  if(Text(grant,"scope")!=Scope||!Match(Text(grant,"target_url"),@"\Ahttps://chatgpt\.com/(?:g/[A-Za-z0-9_-]{1,200}/)?c/[A-Za-z0-9_-]{1,128}\z")||!Match(Text(grant,"connector_fingerprint"),@"\A[a-f0-9]{64}\z"))throw new Exception("Invalid persisted feedback grant");
  answer["consent_recorded"]=expires>now;answer["expires_at"]=expires;answer["scope"]=Text(grant,"scope");answer["target_url"]=Text(grant,"target_url");answer["connector_fingerprint"]=Text(grant,"connector_fingerprint");
  return answer;
 }
 // Read-only pairing diagnostic. A supplied fingerprint is not a credential.
 internal static Dictionary<string,object> CheckPairing(Dictionary<string,object> policy,Dictionary<string,object> q,long now){
  var result=new Dictionary<string,object>{{"ok",true},{"consent_matches",false},{"dispatch_authorized",false}};
  if(q.Count!=5||Text(q,"command")!="feedback_consent_match"||Text(q,"scope")!=Scope||
     !Match(Text(q,"target_url"),@"\Ahttps://chatgpt\.com/(?:g/[A-Za-z0-9_-]{1,200}/)?c/[A-Za-z0-9_-]{1,128}\z")||
     !Match(Text(q,"connector_fingerprint"),@"\A[a-f0-9]{64}\z"))return result;
  var record=Status(policy,q,now);
  result["consent_matches"]=(bool)record["consent_recorded"]&&
     Text(record,"scope")==Scope&&Text(record,"target_url")==Text(q,"target_url")&&
     Text(record,"connector_fingerprint")==Text(q,"connector_fingerprint");
  return result;
 }
 internal static void Apply(Dictionary<string,object> policy,Dictionary<string,object> q,long now){
  string cmd=Text(q,"command"),chat=Chat(q);long revision=Revision(policy);
  if(Integer(q,"expected_feedback_revision",-1)!=revision)throw new Exception("Stale feedback grant revision");
  var grants=Grants(policy);
  if(cmd=="feedback_grant_revoke"){if(!grants.Remove(chat))throw new Exception("Feedback grant absent");}
  else if(cmd=="feedback_grant_set"){
   string url=Text(q,"target_url"),fingerprint=Text(q,"connector_fingerprint");
   if(Text(q,"scope")!=Scope)throw new Exception("Only status advisory scope is supported");
   if(!Match(url,@"\Ahttps://chatgpt\.com/(?:g/[A-Za-z0-9_-]{1,200}/)?c/[A-Za-z0-9_-]{1,128}\z"))throw new Exception("Exact conversation URL required");
   if(!Match(fingerprint,@"\A[a-f0-9]{64}\z"))throw new Exception("Connector identity fingerprint required");
   long ttl=Integer(q,"ttl_seconds",0);if(ttl<60||ttl>2592000)throw new Exception("Feedback consent duration must be 1 minute to 30 days");
   if(!grants.ContainsKey(chat)&&grants.Count>=100)throw new Exception("Feedback grant capacity reached");
   grants[chat]=new Dictionary<string,object>{{"scope",Scope},{"target_url",url},{"connector_fingerprint",fingerprint},{"expires_at",checked(now+ttl)}};
  }else throw new Exception("Unsupported feedback grant operation");
  policy["feedback_grants"]=grants;policy["feedback_revision"]=checked(revision+1);
 }
}
static class Program {
 internal const string ServiceName="MellowOwnerBroker",DataPipe="MellowOwnerBroker-v1",ControlPipe="MellowOwnerControl-v1";
 internal static readonly string Home=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.CommonApplicationData),"MellowOwnerBroker");
 internal static readonly JavaScriptSerializer Json=new JavaScriptSerializer{MaxJsonLength=65536};
 internal static string OwnerSid;static Dictionary<string,object> Policy;static Dictionary<string,Dictionary<string,object>> Pending=new Dictionary<string,Dictionary<string,object>>();
 static long Epoch(){return DateTimeOffset.UtcNow.ToUnixTimeSeconds();}
 internal static Dictionary<string,object> Parse(string s){return Json.Deserialize<Dictionary<string,object>>(s);}
 internal static string Str(Dictionary<string,object>d,string k,string def=""){return d.ContainsKey(k)?Convert.ToString(d[k]):def;}
 static long Num(Dictionary<string,object>d,string k,long def=0){return d.ContainsKey(k)?Convert.ToInt64(d[k]):def;}
 internal static string ReadBounded(StreamReader r){var b=new StringBuilder();while(true){int c=r.Read();if(c<0||c==10)break;if(b.Length>=60000)throw new Exception("Request too large");if(c!=13)b.Append((char)c);}return b.ToString();}
 internal static void Load(){var cfg=Parse(File.ReadAllText(Path.Combine(Home,"config.json")));OwnerSid=Str(cfg,"owner_sid");if(!OwnerSid.StartsWith("S-1-5-21-"))throw new Exception("Configured interactive owner required");Policy=Parse(File.ReadAllText(Path.Combine(Home,"state","policy.json")));}
 static Dictionary<string,object> Overrides(){return (Dictionary<string,object>)Policy["overrides"];}
 static string Effective(string chat){Dictionary<string,object> o;object raw;if(Overrides().TryGetValue(chat,out raw)){o=(Dictionary<string,object>)raw;if(Num(o,"expires_at")>Epoch())return Str(o,"tier");}return Str(Policy,"default","safe");}
 internal static void Audit(string kind,Dictionary<string,object> info){var e=new Dictionary<string,object>{{"at",DateTime.UtcNow.ToString("o")},{"kind",kind},{"data",info}};File.AppendAllText(Path.Combine(Home,"state","audit.jsonl"),Json.Serialize(e)+"\n",new UTF8Encoding(false));}
 static void Save(){string p=Path.Combine(Home,"state","policy.json"),tmp=p+".tmp";File.WriteAllText(tmp,Json.Serialize(Policy),new UTF8Encoding(false));File.Replace(tmp,p,null);}
 static Dictionary<string,object> Snapshot(string chat){return new Dictionary<string,object>{{"ok",true},{"protocol",1},{"service",ServiceName},{"owner_sid",OwnerSid},{"install_identity",Policy["install_identity"]},{"policy_revision",Policy["revision"]},{"default",Policy["default"]},{"overrides",Overrides()},{"effective",Effective(chat)},{"chat_id",chat},{"supported_elevated_operations",new[]{"identity","service_query"}},{"owner_write_via_mcp",false}};}
 static object Canon(object o){var d=o as Dictionary<string,object>;if(d!=null){var s=new SortedDictionary<string,object>(StringComparer.Ordinal);foreach(var kv in d)s[kv.Key]=Canon(kv.Value);return s;}var a=o as object[];return a==null?o:a.Select(Canon).ToArray();}
 static string Hash(Dictionary<string,object> q){using(var h=SHA256.Create())return BitConverter.ToString(h.ComputeHash(Encoding.UTF8.GetBytes(Json.Serialize(Canon(q))))).Replace("-","").ToLowerInvariant();}
 static Dictionary<string,object> CheckAction(Dictionary<string,object> q,bool consume){string chat=Str(q,"chat_id"),task=Str(q,"task_id"),action=Str(q,"action_id"),op=Str(q,"operation");
 if(chat.Length<8||task.Length<8||action.Length<8||op.Length==0)throw new Exception("Bound chat/task/action/operation required");if(Num(q,"policy_revision",-1)!=Num(Policy,"revision"))throw new Exception("Stale policy revision");
 if(op=="feedback_status_advisory"){
  // A grant match is a prerequisite, never authority. Even the full tier must
  // receive a separate exact, one-use owner approval for browser delivery.
  var pairing=FeedbackGrantPolicy.CheckPairing(Policy,new Dictionary<string,object>{{"command","feedback_consent_match"},{"chat_id",chat},{"scope",FeedbackGrantPolicy.Scope},{"target_url",Str(q,"target_url")},{"connector_fingerprint",Str(q,"connector_fingerprint")}},Epoch());
  if(q.Count!=10||Str(q,"scope")!=FeedbackGrantPolicy.Scope||!System.Text.RegularExpressions.Regex.IsMatch(action,@"\A[a-f0-9]{32}\z")||
     !System.Text.RegularExpressions.Regex.IsMatch(task,@"\A[a-f0-9]{32}\z")||
     Num(q,"supervisor_revision",-1)<1||
     !Convert.ToBoolean(pairing["consent_matches"]))
   throw new Exception("Exact active status advisory consent required");
  q=new Dictionary<string,object>(q);
  q["feedback_revision"]=FeedbackGrantPolicy.Revision(Policy);
 }
 string tier=Effective(chat);string hash=Hash(q);
 if(tier=="full"&&op!="feedback_status_advisory"){Audit("full_action_authorized",new Dictionary<string,object>{{"binding",hash},{"chat_id",chat},{"operation",op}});return new Dictionary<string,object>{{"ok",true},{"allowed",true},{"binding",hash},{"policy_revision",Policy["revision"]}};}
 if(tier=="safe"&&op!="feedback_status_advisory")return new Dictionary<string,object>{{"ok",true},{"allowed",false},{"reason","safe_mode_no_privileged_actions"}};
 Dictionary<string,object> pending;
 if(!Pending.TryGetValue(hash,out pending)){pending=new Dictionary<string,object>{{"request",q},{"expires_at",Epoch()+180},{"approved",false},{"consumed",false}};Pending[hash]=pending;Audit("approval_requested",new Dictionary<string,object>{{"binding",hash},{"request",q}});}
 bool allowed=Convert.ToBoolean(pending["approved"])&&!Convert.ToBoolean(pending["consumed"])&&Num(pending,"expires_at")>Epoch();
 if(allowed&&consume){pending["consumed"]=true;Audit("approval_consumed",new Dictionary<string,object>{{"binding",hash}});}
 return new Dictionary<string,object>{{"ok",true},{"allowed",allowed},{"request_id",hash},{"policy_revision",Policy["revision"]},{"reason",allowed?"owner_approved":"owner_approval_required"}};
 }
 internal static object Data(Dictionary<string,object> q){string cmd=Str(q,"command");
 if(cmd=="status")return Snapshot(Str(q,"chat_id"));
 if(cmd=="feedback_consent_match")return FeedbackGrantPolicy.CheckPairing(Policy,q,Epoch());
 if(cmd=="remote_review_owner_status")return RemoteReviewOwner.Status(Policy);
 if(cmd=="remote_review_prepare"){
  var result=RemoteReviewOwner.Prepare(Policy,q,Epoch());
  if(result.ContainsKey("ticket"))Audit("remote_review_requested",new Dictionary<string,object>{{"ticket",result["ticket"]},{"binding",result["binding"]}});
  return result;
 }
 if(cmd=="remote_review_ticket")return RemoteReviewOwner.Read(Policy,q,Epoch());
 if(cmd=="remote_review_verify"){
  var previous=Policy;var next=Parse(Json.Serialize(Policy));
  var receipt=RemoteReviewOwner.Verify(next,q,Epoch());
  Policy=next;try{Save();}catch{Policy=previous;throw;}
  if(Convert.ToBoolean(receipt["owner_verified"]))Audit("remote_review_owner_verified",new Dictionary<string,object>{{"ticket",receipt["ticket"]},{"binding",receipt["binding"]}});
  return receipt;
 }
 if(cmd=="authorize")return CheckAction(q,true);
 if(cmd!="execute")throw new Exception("Command not exposed to executor");
 string op=Str(q,"operation");if(op!="identity"&&op!="service_query")throw new Exception("Unsupported elevated operation; arbitrary shell forbidden");
 var d=CheckAction(q,true);if(!Convert.ToBoolean(d["allowed"]))return d;
 if(op=="identity")d["result"]=new Dictionary<string,object>{{"sid",WindowsIdentity.GetCurrent().User.Value},{"elevated",true}};
 else{string name=Str(q,"service_name");if(name.Length<1||name.Length>80||name.Any(c=>!char.IsLetterOrDigit(c)&&c!='_'&&c!='-'&&c!='.'))throw new Exception("Invalid service name");using(var sc=new ServiceController(name)){d["result"]=new Dictionary<string,object>{{"service_name",name},{"status",sc.Status.ToString()}};}}
 Audit("elevated_action_completed",new Dictionary<string,object>{{"operation",op},{"task_id",Str(q,"task_id")},{"action_id",Str(q,"action_id")}});return d;
 }
 internal static object Control(Dictionary<string,object>q){string cmd=Str(q,"command");if(cmd=="status")return Snapshot(Str(q,"chat_id"));
 if(cmd=="pending")return new Dictionary<string,object>{{"ok",true},{"requests",Pending.Where(x=>Num(x.Value,"expires_at")>Epoch()&&!Convert.ToBoolean(x.Value["consumed"])).ToDictionary(x=>x.Key,x=>(object)x.Value)}};
 if(cmd=="approve"){string id=Str(q,"request_id");Dictionary<string,object> p;if(!Pending.TryGetValue(id,out p)||Num(p,"expires_at")<=Epoch()||Convert.ToBoolean(p["consumed"]))throw new Exception("Approval expired or unavailable");var request=(Dictionary<string,object>)p["request"];if(Num(request,"policy_revision")!=Num(Policy,"revision"))throw new Exception("Policy changed");p["approved"]=true;Audit("owner_approved",new Dictionary<string,object>{{"binding",id}});return new Dictionary<string,object>{{"ok",true},{"request_id",id}};}
 if(cmd=="feedback_grant_status")return FeedbackGrantPolicy.Status(Policy,q,Epoch());
 if(cmd=="remote_review_owner_status")return RemoteReviewOwner.Status(Policy);
 if(cmd=="remote_review_enroll"||cmd=="remote_review_revoke"){
  var previous=Policy;var next=Parse(Json.Serialize(Policy));
  object result;
  if(cmd=="remote_review_enroll")result=RemoteReviewOwner.Enroll(next);
  else{RemoteReviewOwner.Revoke(next);result=RemoteReviewOwner.Status(next);}
  Policy=next;try{Save();}catch{Policy=previous;throw;}
  Audit(cmd,new Dictionary<string,object>{{"scope","advisory_review_only"}});
  return result;
 }
 if(cmd=="feedback_grant_set"||cmd=="feedback_grant_revoke"){
  // This branch is reachable only through the existing elevated owner control pipe.
  var previous=Policy;var next=Parse(Json.Serialize(Policy));
  FeedbackGrantPolicy.Apply(next,q,Epoch());
  Audit("feedback_consent_change_requested",new Dictionary<string,object>{{"operation",cmd},{"chat_id",Str(q,"chat_id")},{"feedback_revision",FeedbackGrantPolicy.Revision(next)}});
  Policy=next;try{Save();}catch{Policy=previous;throw;}
  return FeedbackGrantPolicy.Status(Policy,q,Epoch());
 }
 if(cmd!="set_policy")throw new Exception("Unknown owner operation");
 if(Num(q,"expected_revision",-1)!=Num(Policy,"revision"))throw new Exception("Stale policy revision");
 string scope=Str(q,"scope"),tier=Str(q,"tier"),chat=Str(q,"chat_id");if(tier!="safe"&&tier!="ask"&&tier!="full"&&tier!="inherit")throw new Exception("Invalid tier");
 if(scope=="global"){if(tier=="inherit")throw new Exception("Global cannot inherit");Policy["default"]=tier;}
 else if(scope=="chat"){if(chat.Length<8||chat.Length>128)throw new Exception("Invalid chat ID");if(tier=="inherit")Overrides().Remove(chat);else{long ttl=Num(q,"ttl_seconds",3600);if(ttl<60||ttl>253402300799L-Epoch())throw new Exception("Chat expiry must be at least 1 minute and no later than year 9999.");Overrides()[chat]=new Dictionary<string,object>{{"tier",tier},{"revision",Num(Policy,"revision")+1},{"expires_at",Epoch()+ttl}};}}
 else throw new Exception("Invalid scope");Policy["revision"]=Num(Policy,"revision")+1;Pending.Clear();Save();Audit("owner_policy_changed",q);return Snapshot(chat);
 }
 internal static Dictionary<string,object> Call(Dictionary<string,object>q,bool control){using(var p=new NamedPipeClientStream(".",control?ControlPipe:DataPipe,PipeDirection.InOut,PipeOptions.None,TokenImpersonationLevel.Impersonation)){p.Connect(5000);Native.VerifyServer(p);using(var w=new StreamWriter(p,new UTF8Encoding(false),4096,true))using(var r=new StreamReader(p,Encoding.UTF8,false,4096,true)){w.AutoFlush=true;w.WriteLine(Json.Serialize(q));var response=Parse(ReadBounded(r));response["server_identity_verified"]=true;return response;}}}
 // Owner-facing request construction only. The service remains the authority.
 internal static Dictionary<string,object> FeedbackOwnerRequest(string chat,string url,string fingerprint,long ttl,long revision,bool revoke){
  var q=new Dictionary<string,object>{{"command",revoke?"feedback_grant_revoke":"feedback_grant_set"},{"chat_id",chat},{"expected_feedback_revision",revision}};
  var scratch=new Dictionary<string,object>{{"feedback_revision",revision}};
  if(revoke){FeedbackGrantPolicy.Status(scratch,q,Epoch());return q;}
  q["scope"]=FeedbackGrantPolicy.Scope;q["target_url"]=url;q["connector_fingerprint"]=fingerprint;q["ttl_seconds"]=ttl;
  FeedbackGrantPolicy.Apply(scratch,q,Epoch());return q;
 }
 internal static void VerifyFeedbackOwnerResult(Dictionary<string,object> q,Dictionary<string,object> result){
  if(!Convert.ToBoolean(result["ok"]))throw new Exception(Str(result,"error"));
  if(Str(result,"chat_id")!=Str(q,"chat_id")||Num(result,"feedback_revision",-1)!=checked(Num(q,"expected_feedback_revision")+1))throw new Exception("Unexpected consent receipt; read current state");
  if(Str(q,"command")=="feedback_grant_revoke"){
   if(Convert.ToBoolean(result["consent_recorded"])||result.ContainsKey("expires_at"))throw new Exception("Revocation receipt mismatch");
  }else if(!Convert.ToBoolean(result["consent_recorded"])||Str(result,"scope")!=FeedbackGrantPolicy.Scope||Str(result,"target_url")!=Str(q,"target_url")||Str(result,"connector_fingerprint")!=Str(q,"connector_fingerprint")||Num(result,"expires_at")<=Epoch())throw new Exception("Grant receipt mismatch");
 }
 static Form CreateFeedbackOwnerForm(){
  var f=new Form{Text="Mellow Owner - feedback consent",Width=750,Height=610,StartPosition=FormStartPosition.CenterScreen,Font=new System.Drawing.Font("Segoe UI",10)};
  var intro=new Label{Left=15,Top=12,Width=700,Height=60,Text="Owner-only status advisory consent. Verify the exact chat, URL and connector identity independently. This does not grant execution, auto-continuation or elevated access."};
  var chatLabel=new Label{Left=15,Top=80,Width=160,Text="Exact local chat ID"};
  var chat=new TextBox{Left=180,Top=78,Width=530};
  var urlLabel=new Label{Left=15,Top=120,Width=160,Text="Conversation URL"};
  var url=new TextBox{Left=180,Top=118,Width=530};
  var fingerprintLabel=new Label{Left=15,Top=160,Width=160,Text="Connector fingerprint"};
  var fingerprint=new TextBox{Left=180,Top=158,Width=530};
  var daysLabel=new Label{Left=15,Top=200,Width=160,Text="Duration (hours)"};
  var hours=new NumericUpDown{Left=180,Top=198,Width=120,Minimum=1,Maximum=720,Value=24};
  var refresh=new Button{Left=15,Top=243,Width=150,Height=34,Text="Read consent"};
  var approve=new Button{Left=180,Top=243,Width=200,Height=34,Text="Grant exact consent",Enabled=false};
  var revoke=new Button{Left=395,Top=243,Width=180,Height=34,Text="Revoke consent",Enabled=false};
  var detail=new TextBox{Left=15,Top=290,Width=695,Height=220,ReadOnly=true,Multiline=true,ScrollBars=ScrollBars.Vertical};
  Dictionary<string,object> current=null;string loadedChat=null;
  Action invalidate=()=>{current=null;loadedChat=null;approve.Enabled=false;revoke.Enabled=false;};
  Action load=()=>{invalidate();try{
   var q=new Dictionary<string,object>{{"command","feedback_grant_status"},{"chat_id",chat.Text}};
   var status=Call(q,true);if(!Convert.ToBoolean(status["ok"]))throw new Exception(Str(status,"error"));
   if(Str(status,"chat_id")!=chat.Text)throw new Exception("Unexpected response target");
   current=status;loadedChat=chat.Text;detail.Text=Json.Serialize(status);approve.Enabled=true;revoke.Enabled=status.ContainsKey("expires_at");
  }catch(Exception ex){detail.Text=ex.Message;}};
  chat.TextChanged+=(s,e)=>invalidate();
  refresh.Click+=(s,e)=>load();
  approve.Click+=(s,e)=>{try{
   if(current==null||loadedChat!=chat.Text)throw new Exception("Read current consent first");
   long ttl=checked((long)hours.Value*3600);var q=FeedbackOwnerRequest(chat.Text,url.Text,fingerprint.Text,ttl,Num(current,"feedback_revision"),false);
   string summary="Grant STATUS ADVISORY ONLY?\r\nChat: "+chat.Text+"\r\nURL: "+url.Text+"\r\nConnector: "+fingerprint.Text+"\r\nDuration: "+hours.Value+" hours\r\nThis records consent only; dispatch requires independent identity and delivery checks.";
   if(MessageBox.Show(f,summary,"Confirm exact feedback consent",MessageBoxButtons.YesNo,MessageBoxIcon.Warning,MessageBoxDefaultButton.Button2)!=DialogResult.Yes)return;
   invalidate();var result=Call(q,true);VerifyFeedbackOwnerResult(q,result);
   load();
  }catch(Exception ex){invalidate();detail.Text=ex.Message+" Read current consent before another operation.";}};
  revoke.Click+=(s,e)=>{try{
   if(current==null||loadedChat!=chat.Text)throw new Exception("Read current consent first");
   var q=FeedbackOwnerRequest(chat.Text,null,null,0,Num(current,"feedback_revision"),true);
   if(MessageBox.Show(f,"Revoke consent for "+chat.Text+"?\r\n"+Str(current,"target_url"),"Confirm revocation",MessageBoxButtons.YesNo,MessageBoxIcon.Warning,MessageBoxDefaultButton.Button2)!=DialogResult.Yes)return;
   invalidate();var result=Call(q,true);VerifyFeedbackOwnerResult(q,result);load();
  }catch(Exception ex){invalidate();detail.Text=ex.Message+" Read current consent before another operation.";}};
  f.Controls.AddRange(new Control[]{intro,chatLabel,chat,urlLabel,url,fingerprintLabel,fingerprint,daysLabel,hours,refresh,approve,revoke,detail});return f;
 }
 static Form CreateRemoteReviewQrForm(string setupKey){
  if(!Regex.IsMatch(setupKey,@"\A[A-Z2-7]{16,128}\z"))throw new Exception("Invalid local authenticator key");
  string uri="otpauth://totp/"+Uri.EscapeDataString("MellowOwnerBroker")+"?secret="+Uri.EscapeDataString(setupKey)+"&issuer="+Uri.EscapeDataString("MellowOwnerBroker")+"&algorithm=SHA1&digits=6&period=30";
  Assembly assembly;
  using(var stream=Assembly.GetExecutingAssembly().GetManifestResourceStream("MellowOwner.QRCoder.dll")){
   if(stream==null)throw new Exception("Local QR generator is missing");
   byte[] bytes=new byte[checked((int)stream.Length)];int offset=0;
   while(offset<bytes.Length){int read=stream.Read(bytes,offset,bytes.Length-offset);if(read==0)throw new EndOfStreamException();offset+=read;}
   assembly=Assembly.Load(bytes);
  }
  var generatorType=assembly.GetType("QRCoder.QRCodeGenerator",true);
  var eccType=assembly.GetType("QRCoder.QRCodeGenerator+ECCLevel",true);
  object generator=Activator.CreateInstance(generatorType),data=null;
  Bitmap bitmap=null;
  try{
   var method=generatorType.GetMethods().First(m=>m.Name=="CreateQrCode"&&m.GetParameters().Length==6&&m.GetParameters()[0].ParameterType==typeof(string));
   data=method.Invoke(generator,new object[]{uri,Enum.Parse(eccType,"M"),false,false,Enum.Parse(assembly.GetType("QRCoder.QRCodeGenerator+EciMode",true),"Default"),-1});
   var matrix=(IList)data.GetType().GetProperty("ModuleMatrix").GetValue(data,null);
   int modules=matrix.Count,quiet=4,scale=8;
   bitmap=new Bitmap((modules+quiet*2)*scale,(modules+quiet*2)*scale);
   using(var graphics=Graphics.FromImage(bitmap)){
    graphics.Clear(Color.White);
    for(int y=0;y<modules;y++){
     var row=(BitArray)matrix[y];
     for(int x=0;x<modules;x++)if(row[x])graphics.FillRectangle(Brushes.Black,(x+quiet)*scale,(y+quiet)*scale,scale,scale);
    }
   }
  }finally{
   if(data is IDisposable)((IDisposable)data).Dispose();
   if(generator is IDisposable)((IDisposable)generator).Dispose();
  }
  var form=new Form{Text="Mellow Owner - scan authenticator QR",Width=Math.Max(560,bitmap.Width+40),Height=bitmap.Height+210,StartPosition=FormStartPosition.CenterScreen,Font=new Font("Segoe UI",10),FormBorderStyle=FormBorderStyle.FixedDialog,MaximizeBox=false,MinimizeBox=false};
  var intro=new Label{Left=20,Top=16,Width=510,Height=55,Text="Open an authenticator app on your phone, choose Add account / Scan QR, and scan this code. The code stays on this computer."};
  var picture=new PictureBox{Left=(form.ClientSize.Width-bitmap.Width)/2,Top=80,Width=bitmap.Width,Height=bitmap.Height,Image=bitmap,SizeMode=PictureBoxSizeMode.Normal};
  var note=new Label{Left=20,Top=picture.Bottom+12,Width=510,Height=45,Text="Check that your app shows MellowOwnerBroker and a changing 6-digit code. Then close this window. Never paste the QR or code into chat."};
  var done=new Button{Left=205,Top=note.Bottom+5,Width=130,Height=34,Text="I scanned it"};done.Click+=(s,e)=>form.Close();
  form.Controls.AddRange(new Control[]{intro,picture,note,done});
  form.FormClosed+=(s,e)=>bitmap.Dispose();
  return form;
 }
 static void OwnerUi(string[] args){using(var id=WindowsIdentity.GetCurrent()){if(Native.Integrity(id.Token)<12288||!new WindowsPrincipal(id).IsInRole(WindowsBuiltInRole.Administrator))throw new Exception("Owner helper requires Windows UAC elevation");}
 Application.EnableVisualStyles();if(args.Length==1&&args[0]=="--feedback"){Application.Run(CreateFeedbackOwnerForm());return;}
 if(args.Length==1&&args[0]=="--remote-review"){
  var current=Call(new Dictionary<string,object>{{"command","remote_review_owner_status"}},true);
  // Status is available through the protected control pipe, not an elevation shortcut.
  bool enrolled=current.ContainsKey("enrolled")&&Convert.ToBoolean(current["enrolled"]);
  var action=MessageBox.Show(enrolled?"Replace remote-review authenticator? Choose No to revoke it.":"Enroll an authenticator for remote advisory-only approvals? This does not grant execution or browser delivery.","Remote owner authentication",MessageBoxButtons.YesNoCancel,MessageBoxIcon.Warning,MessageBoxDefaultButton.Button3);
  if(action==DialogResult.Yes){
   var result=Call(new Dictionary<string,object>{{"command","remote_review_enroll"}},true);
   if(!Convert.ToBoolean(result["ok"]))throw new Exception("Enrollment failed");
   using(var scan=CreateRemoteReviewQrForm(Str(result,"setup_key")))scan.ShowDialog();
  }else if(enrolled&&action==DialogResult.No&&MessageBox.Show("Revoke remote-review authentication?","Revoke",MessageBoxButtons.YesNo,MessageBoxIcon.Warning,MessageBoxDefaultButton.Button2)==DialogResult.Yes){
   Call(new Dictionary<string,object>{{"command","remote_review_revoke"}},true);
  }
  return;
 }var form=new Form{Text="Mellow Owner Permissions — administrator",Width=640,Height=660,Font=new System.Drawing.Font("Segoe UI",10),StartPosition=FormStartPosition.CenterScreen};var label=new Label{Left=20,Top=15,Width=560,Height=55,Text="Owner-only permission control. Changes affect execution immediately.\nFull permits supported administrative actions; it does not disable Windows UAC."};
 var scope=new ComboBox{Left=20,Top=80,Width=140,DropDownStyle=ComboBoxStyle.DropDownList};scope.Items.AddRange(new object[]{"global","chat"});scope.SelectedIndex=0;
 var chat=new TextBox{Left=180,Top=80,Width=380};if(args.Length>=2&&args[0]=="--chat"){chat.Text=args[1];scope.SelectedIndex=1;}
 var tier=new ComboBox{Left=20,Top=120,Width=180,DropDownStyle=ComboBoxStyle.DropDownList};tier.Items.AddRange(new object[]{"safe","ask","full","inherit"});tier.SelectedIndex=0;
 var apply=new Button{Left=220,Top=118,Width=140,Text="Apply owner choice"};var state=new TextBox{Left=20,Top=245,Width=560,Height=110,Multiline=true,ReadOnly=true,ScrollBars=ScrollBars.Vertical};
 var pending=new ComboBox{Left=20,Top=370,Width=540,DropDownStyle=ComboBoxStyle.DropDownList};var refresh=new Button{Left=20,Top=410,Width=160,Text="Load pending actions"};var approve=new Button{Left=200,Top=410,Width=160,Text="Approve exact action"};var detail=new TextBox{Left=20,Top=455,Width=540,Height=110,Multiline=true,ReadOnly=true,ScrollBars=ScrollBars.Vertical};
 Action loadPolicy=()=>{try{apply.Enabled=false;tier.Items.Clear();bool perChat=scope.Text=="chat";chat.Enabled=perChat;tier.Items.AddRange(perChat?new object[]{"inherit","safe","ask","full"}:new object[]{"safe","ask","full"});var current=Call(new Dictionary<string,object>{{"command","status"},{"chat_id",chat.Text}},true);if(!Convert.ToBoolean(current["ok"]))throw new Exception(Str(current,"error"));string choice=Str(current,"default","safe");if(perChat){choice="inherit";object entry;var overrides=(Dictionary<string,object>)current["overrides"];if(overrides.TryGetValue(chat.Text,out entry)){var item=(Dictionary<string,object>)entry;if(Num(item,"expires_at")>Epoch())choice=Str(item,"tier","inherit");}}tier.SelectedItem=choice;if(tier.SelectedIndex<0)throw new Exception("Unrecognized current permission");state.Text=Json.Serialize(current);object active;if(perChat&&((Dictionary<string,object>)current["overrides"]).TryGetValue(chat.Text,out active)){long until=Num((Dictionary<string,object>)active,"expires_at");state.Text+="\r\nCurrent chat expiry: "+DateTimeOffset.FromUnixTimeSeconds(until).ToLocalTime().ToString("yyyy-MM-dd HH:mm zzz");}apply.Enabled=true;}catch(Exception ex){state.Text=ex.Message;}};
 scope.SelectedIndexChanged+=(s,e)=>loadPolicy();chat.Leave+=(s,e)=>loadPolicy();form.Shown+=(s,e)=>loadPolicy();
 var duration=new NumericUpDown{Left=20,Top=165,Width=110,Minimum=1,Maximum=253402300799m,Value=60,DecimalPlaces=0};
 var units=new ComboBox{Left=145,Top=165,Width=125,DropDownStyle=ComboBoxStyle.DropDownList};units.Items.AddRange(new object[]{"minutes","hours","days"});units.SelectedIndex=0;
 var expiry=new Label{Left=20,Top=200,Width=560,Height=40,Text="Duration applies only to a chat override."};
 Func<long> ttlValue=()=>{long factor=units.Text=="days"?86400:units.Text=="hours"?3600:60;long seconds=checked((long)duration.Value*factor);if(seconds<60||seconds>253402300799L-Epoch())throw new Exception("Choose at least 1 minute; expiry must fit the supported date range through year 9999.");return seconds;};
 Action showExpiry=()=>{bool enabled=scope.Text=="chat"&&tier.Text!="inherit";duration.Enabled=enabled;units.Enabled=enabled;try{expiry.Text=enabled?"New override expires: "+DateTimeOffset.Now.AddSeconds(ttlValue()).ToString("yyyy-MM-dd HH:mm zzz"):"Global policy does not expire. Inherit removes the chat override.";}catch(Exception ex){expiry.Text=ex.Message;}};
 scope.SelectedIndexChanged+=(s,e)=>showExpiry();tier.SelectedIndexChanged+=(s,e)=>showExpiry();duration.ValueChanged+=(s,e)=>showExpiry();units.SelectedIndexChanged+=(s,e)=>showExpiry();form.Shown+=(s,e)=>showExpiry();
 Dictionary<string,object> requests=new Dictionary<string,object>();
 apply.Click+=(s,e)=>{try{var status=Call(new Dictionary<string,object>{{"command","status"},{"chat_id",chat.Text}},true);if(!Convert.ToBoolean(status["ok"]))throw new Exception(Str(status,"error"));long ttl=scope.Text=="chat"&&tier.Text!="inherit"?ttlValue():3600;string summary="Set "+scope.Text+" "+(scope.Text=="chat"?chat.Text:"default")+" to "+tier.Text+"?"+(scope.Text=="chat"&&tier.Text!="inherit"?" Expires "+DateTimeOffset.Now.AddSeconds(ttl).ToString("yyyy-MM-dd HH:mm zzz"):" No timed override will be created.");if(MessageBox.Show(form,summary,"Confirm owner policy",MessageBoxButtons.YesNo,MessageBoxIcon.Warning)!=DialogResult.Yes)return;var result=Call(new Dictionary<string,object>{{"command","set_policy"},{"scope",scope.Text},{"chat_id",chat.Text},{"tier",tier.Text},{"ttl_seconds",ttl},{"expected_revision",status["policy_revision"]}},true);state.Text=Json.Serialize(result);}catch(Exception ex){state.Text=ex.Message;}};
 refresh.Click+=(s,e)=>{try{var result=Call(new Dictionary<string,object>{{"command","pending"}},true);requests=(Dictionary<string,object>)result["requests"];pending.Items.Clear();foreach(var key in requests.Keys)pending.Items.Add(key);}catch(Exception ex){detail.Text=ex.Message;}};
 pending.SelectedIndexChanged+=(s,e)=>{if(pending.SelectedItem!=null)detail.Text=Json.Serialize(requests[pending.Text]);};
 approve.Click+=(s,e)=>{try{if(pending.SelectedItem==null)return;if(MessageBox.Show(form,detail.Text,"Approve this exact action once?",MessageBoxButtons.YesNo,MessageBoxIcon.Warning)!=DialogResult.Yes)return;detail.Text=Json.Serialize(Call(new Dictionary<string,object>{{"command","approve"},{"request_id",pending.Text}},true));}catch(Exception ex){detail.Text=ex.Message;}};
 var feedback=new Button{Left=20,Top=575,Width=240,Height=32,Text="Feedback consent (owner only)"};
 feedback.Click+=(s,e)=>{using(var dialog=CreateFeedbackOwnerForm()){dialog.ShowDialog(form);}};
 form.Controls.AddRange(new Control[]{label,scope,chat,tier,apply,state,pending,refresh,approve,detail,duration,units,expiry,feedback});Application.Run(form);
 }
 [STAThread]static int Main(string[] args){try{string exe=Path.GetFileNameWithoutExtension(Application.ExecutablePath);if(exe=="MellowOwnerService"){ServiceBase.Run(new BrokerService());return 0;}if(exe=="MellowOwnerControl"){OwnerUi(args);return 0;}
 Dictionary<string,object> q;if(args.Length>0&&args[0]=="status"){q=new Dictionary<string,object>{{"command","status"},{"chat_id",args.Length>2&&args[1]=="--chat"?args[2]:""}};}else if(args.Length==1&&args[0]=="request"){q=Parse(Console.ReadLine());}else throw new Exception("Usage: MellowOwnerClient status [--chat CHAT_ID] | request (JSON stdin)");
 var result=Call(q,false);Console.WriteLine(Json.Serialize(result));return Convert.ToBoolean(result["ok"])?0:2;
 }catch(Exception ex){Console.WriteLine(Json.Serialize(new Dictionary<string,object>{{"ok",false},{"server_identity_verified",false},{"error",ex.Message}}));return 2;}}
}

 static class RemoteReviewOwner {
  internal const string Key="remote_review_owner";
  static readonly Dictionary<string,Dictionary<string,object>> Tickets=new Dictionary<string,Dictionary<string,object>>();
  static bool Hex(string s,int n){return s!=null&&s.Length==n&&Regex.IsMatch(s,@"\A[a-f0-9]+\z");}
  static bool Url(string s){return s!=null&&Regex.IsMatch(s,@"\Ahttps://chatgpt\.com/(?:g/[A-Za-z0-9_-]{1,200}/)?c/[A-Za-z0-9_-]{1,128}\z");}
  static string S(Dictionary<string,object>d,string k){return Program.Str(d,k);}
  static long N(Dictionary<string,object>d,string k,long def=0){return d.ContainsKey(k)?Convert.ToInt64(d[k]):def;}
  static Dictionary<string,object> Credential(Dictionary<string,object>p){object c;return p.TryGetValue(Key,out c)?c as Dictionary<string,object>:null;}
  static string RandomHex(){byte[] b=new byte[32];using(var rng=RandomNumberGenerator.Create())rng.GetBytes(b);return BitConverter.ToString(b).Replace("-","").ToLowerInvariant();}
  internal static string Base32(byte[] secret){const string a="ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";var s=new StringBuilder();int v=0,bits=0;foreach(byte c in secret){v=(v<<8)|c;bits+=8;while(bits>=5){bits-=5;s.Append(a[(v>>bits)&31]);}}if(bits>0)s.Append(a[(v<<(5-bits))&31]);return s.ToString();}
  internal static string Totp(byte[] secret,long counter){
   var msg=BitConverter.GetBytes(counter);if(BitConverter.IsLittleEndian)Array.Reverse(msg);
   using(var h=new HMACSHA1(secret)){byte[] b=h.ComputeHash(msg);int i=b[b.Length-1]&15;int n=((b[i]&127)<<24)|(b[i+1]<<16)|(b[i+2]<<8)|b[i+3];return (n%1000000).ToString("D6",System.Globalization.CultureInfo.InvariantCulture);}
  }
  static bool Equal(string a,string b){if(a==null||b==null||a.Length!=b.Length)return false;int d=0;for(int i=0;i<a.Length;i++)d|=a[i]^b[i];return d==0;}
  internal static Dictionary<string,object> Status(Dictionary<string,object>p){var c=Credential(p);return new Dictionary<string,object>{{"ok",true},{"supported",true},{"enrolled",c!=null},{"owner_write_via_mcp",false},{"scope","advisory_review_only"}};}
  internal static Dictionary<string,object> Enroll(Dictionary<string,object>p){
   var secret=new byte[20];using(var rng=RandomNumberGenerator.Create())rng.GetBytes(secret);
   p[Key]=new Dictionary<string,object>{{"secret",Convert.ToBase64String(secret)},{"generation",RandomHex()},{"last_counter",-1L},{"failure_count",0L},{"failure_window",0L}};
   Tickets.Clear();return new Dictionary<string,object>{{"ok",true},{"setup_key",Base32(secret)},{"digits",6},{"period",30},{"algorithm","SHA1"}};
  }
  internal static void Revoke(Dictionary<string,object>p){p.Remove(Key);Tickets.Clear();}
  internal static Dictionary<string,object> ValidateBinding(Dictionary<string,object>b){
   string[] fields={"operation","worker_chat_id","worker_url","objective_id","plan_version","supervisor_revision","review_id","context_digest","submission_id","reviewer_chat_id","reviewer_url","connector_fingerprint"};
   if(b==null||b.Count!=fields.Length||fields.Any(k=>!b.ContainsKey(k)))throw new Exception("Exact remote review binding required");
   string op=S(b,"operation"),submission=S(b,"submission_id");
   if((op!="share_review"&&op!="confirm_review")||!Hex(S(b,"worker_chat_id"),32)||!Url(S(b,"worker_url"))||
     !Hex(S(b,"objective_id"),32)||N(b,"plan_version")<1||N(b,"supervisor_revision")<1||
     !Hex(S(b,"review_id"),32)||!Hex(S(b,"context_digest"),64)||
     !Hex(S(b,"reviewer_chat_id"),32)||!Url(S(b,"reviewer_url"))||
     S(b,"reviewer_chat_id")==S(b,"worker_chat_id")||S(b,"reviewer_url")==S(b,"worker_url")||
     !Hex(S(b,"connector_fingerprint"),64)||
     (op=="share_review"?submission!="":!Hex(submission,32)))throw new Exception("Invalid remote review binding");
   return new Dictionary<string,object>(b);
  }
  static string BindingKey(Dictionary<string,object>b){return Program.Json.Serialize(new SortedDictionary<string,object>(b,StringComparer.Ordinal));}
  internal static Dictionary<string,object> Prepare(Dictionary<string,object>p,Dictionary<string,object>q,long now){
   var c=Credential(p);if(c==null)return new Dictionary<string,object>{{"ok",true},{"state","owner_enrollment_required"},{"owner_verified",false}};
   object raw;var b=ValidateBinding(q.TryGetValue("binding",out raw)?raw as Dictionary<string,object>:null);
   foreach(var k in Tickets.Where(x=>N(x.Value,"expires_at")<=now).Select(x=>x.Key).ToArray())Tickets.Remove(k);
   string key=BindingKey(b);
   foreach(var t in Tickets.Values)if(S(t,"binding_key")==key&&S(t,"state")=="pending"&&N(t,"policy_revision")==N(p,"revision"))return View(t);
   if(Tickets.Count>=64)throw new Exception("Too many pending owner approvals");
   var ticket=new Dictionary<string,object>{{"ticket",RandomHex()},{"binding",b},{"binding_key",key},{"state","pending"},{"expires_at",now+300},{"policy_revision",N(p,"revision")},{"generation",S(c,"generation")}};
   Tickets.Add(S(ticket,"ticket"),ticket);
   return View(ticket);
  }
  static Dictionary<string,object> View(Dictionary<string,object>t){return new Dictionary<string,object>{{"ok",true},{"ticket",S(t,"ticket")},{"binding",t["binding"]},{"state",S(t,"state")},{"expires_at",N(t,"expires_at")},{"owner_verified",S(t,"state")=="consumed"},{"execution_authorized",false}};}
  static Dictionary<string,object> Current(Dictionary<string,object>p,string id,long now){
   Dictionary<string,object> t;var c=Credential(p);
   if(c==null||!Hex(id,64)||!Tickets.TryGetValue(id,out t)||N(t,"expires_at")<=now||
      N(t,"policy_revision")!=N(p,"revision")||S(t,"generation")!=S(c,"generation"))throw new Exception("Owner approval expired or unavailable");
   return t;
  }
  internal static Dictionary<string,object> Read(Dictionary<string,object>p,Dictionary<string,object>q,long now){return View(Current(p,S(q,"ticket"),now));}
  // Called only under the protected service lock. The caller durably saves
  // the updated credential counter and failure window before returning.
  internal static Dictionary<string,object> Verify(Dictionary<string,object>p,Dictionary<string,object>q,long now){
   var t=Current(p,S(q,"ticket"),now);if(S(t,"state")!="pending")throw new Exception("Owner approval already consumed");
   var c=Credential(p);long window=N(c,"failure_window");if(now-window>=600||now<window){c["failure_window"]=now;c["failure_count"]=0L;}
   if(N(c,"failure_count")>=5)return new Dictionary<string,object>{{"ok",true},{"state","rate_limited"},{"owner_verified",false}};
   string code=S(q,"code");long matched=-1,step=now/30,last=N(c,"last_counter",-1);
   byte[] secret=Convert.FromBase64String(S(c,"secret"));
   if(Regex.IsMatch(code,@"\A[0-9]{6}\z"))for(long i=step-1;i<=step+1;i++)if(i>last&&Equal(Totp(secret,i),code))matched=i;
   if(matched<0){c["failure_count"]=N(c,"failure_count")+1;return new Dictionary<string,object>{{"ok",true},{"state","invalid_or_replayed_code"},{"owner_verified",false}};}
   c["last_counter"]=matched;c["failure_count"]=0L;c["failure_window"]=now;t["state"]="consumed";
   return View(t);
  }
 }
}
