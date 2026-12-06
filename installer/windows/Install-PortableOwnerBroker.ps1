[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$BrokerBundle,
 [Parameter(Mandatory=$true)][string]$ExpectedUserSid,
 [switch]$DryRun,
 [switch]$Upgrade,
 [string]$ExpectedBundleSha256='',
 [string[]]$ExpectedCurrentSha256=@()
)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest


# Explicit owner-operated update. Fresh-install refusal remains unchanged.
function Invoke-OwnerBrokerUpgrade {
 $names=@('MellowOwnerService.exe','MellowOwnerClient.exe','MellowOwnerControl.exe')
 if($ExpectedBundleSha256 -notmatch '^[a-fA-F0-9]{64}$' -or @($ExpectedCurrentSha256).Count -ne 3){
  throw 'Upgrade requires independently reviewed package SHA256 and three current binary SHA256 values (service, client, control).'
 }
 foreach($h in $ExpectedCurrentSha256){if($h -notmatch '^[a-fA-F0-9]{64}$'){throw 'Invalid current binary SHA256'}}
 $brokerHome=Join-Path $env:ProgramData 'MellowOwnerBroker'
 $bin=Join-Path $brokerHome 'bin'
 $exe=Join-Path $bin $names[0]
 function Assert-Regular([string]$p,[bool]$directory){
  $item=Get-Item -LiteralPath $p -Force -ErrorAction Stop
  if([bool]$item.PSIsContainer -ne $directory -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)){throw "Unexpected file type or reparse point: $p"}
 }
 function Hash-Bytes([byte[]]$bytes){
  $h=[Security.Cryptography.SHA256]::Create()
  try{[BitConverter]::ToString($h.ComputeHash($bytes)).Replace('-','').ToLowerInvariant()}finally{$h.Dispose()}
 }
 function Assert-Current {
  Assert-Regular $brokerHome $true;Assert-Regular $bin $true
  $cfg=Join-Path $brokerHome 'config.json';Assert-Regular $cfg $false
  $owner=(Get-Content -LiteralPath $cfg -Raw | ConvertFrom-Json)
  if([string]$owner.owner_sid -cne $ExpectedUserSid -or [int]$owner.protocol -ne 1){throw 'Existing owner identity or protocol mismatch'}
  $service=Get-CimInstance Win32_Service -Filter "Name='MellowOwnerBroker'" -ErrorAction Stop
  if(!$service -or [string]$service.StartName -ine 'LocalSystem' -or
     ([string]$service.PathName -ine $exe -and [string]$service.PathName -ine ('"'+$exe+'"')) -or
     [string]$service.State -ne 'Running'){throw 'Existing running protected service identity mismatch'}
  for($i=0;$i -lt $names.Count;$i++){
   $p=Join-Path $bin $names[$i];Assert-Regular $p $false
   if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash -ine $ExpectedCurrentSha256[$i]){throw "Current reviewed binary mismatch: $($names[$i])"}
  }
 }
 # Read and hash a single immutable byte snapshot; do not execute/extract from a mutable archive path.
 Assert-Regular $BrokerBundle $false
 if((Get-Item -LiteralPath $BrokerBundle).Length -gt 8388608){throw 'Unexpected package size'}
 [byte[]]$archiveBytes=[IO.File]::ReadAllBytes($BrokerBundle)
 if($archiveBytes.Length -gt 8388608 -or (Hash-Bytes $archiveBytes) -ine $ExpectedBundleSha256){throw 'Reviewed upgrade package SHA256 mismatch'}
 Add-Type -AssemblyName System.IO.Compression
 Add-Type -AssemblyName System.IO.Compression.FileSystem
 $stream=[IO.MemoryStream]::new($archiveBytes,$false)
 $zip=[IO.Compression.ZipArchive]::new($stream,[IO.Compression.ZipArchiveMode]::Read,$false)
 $payload=@{};$newHashes=@{}
 try{
  $allowed=@('bundle-manifest.json')+@($names | ForEach-Object {'bin/'+$_})
  $seen=New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::OrdinalIgnoreCase)
  foreach($entry in $zip.Entries){
   $rel=$entry.FullName.Replace('\','/')
   if($rel -ceq 'bin/' -and $entry.Length -eq 0){continue}
   if($rel -cnotin $allowed -or !$seen.Add($rel) -or $entry.Length -gt 4194304){throw 'Unexpected archive member'}
   $inputStream=$entry.Open();$memory=[IO.MemoryStream]::new()
   try{$inputStream.CopyTo($memory);if($memory.Length -ne $entry.Length -or $memory.Length -gt 4194304){throw 'Unexpected extracted length'};$payload[$rel]=$memory.ToArray()}finally{$inputStream.Dispose();$memory.Dispose()}
  }
  if($seen.Count -ne 4){throw 'Incomplete upgrade package'}
  $manifest=[Text.Encoding]::UTF8.GetString($payload['bundle-manifest.json'])|ConvertFrom-Json
  if([int]$manifest.schema -ne 1 -or [int]$manifest.protocol -ne 1 -or
     [string]$manifest.product -cne 'MellowOwnerBroker' -or [string]$manifest.service -cne 'MellowOwnerBroker' -or
     [string]$manifest.run_as -cne 'LocalSystem' -or $manifest.signed -ne $false -or @($manifest.files).Count -ne 3){throw 'Unexpected upgrade manifest'}
  foreach($item in $manifest.files){
   $rel=([string]$item.path).Replace('\','/')
   if($rel -cnotin @($allowed|Where-Object {$_ -ne 'bundle-manifest.json'}) -or $newHashes.ContainsKey($rel)){throw 'Unexpected manifest path'}
   $digest=Hash-Bytes $payload[$rel]
   if($digest -ine [string]$item.sha256 -or $payload[$rel].Length -ne [long]$item.size){throw 'Manifest member mismatch'}
   $newHashes[$rel]=$digest
  }
 }finally{$zip.Dispose();$stream.Dispose()}
 Assert-Current
 $backup=Join-Path $brokerHome ('upgrade-'+$ExpectedBundleSha256.Substring(0,12).ToLowerInvariant())
 if(Test-Path -LiteralPath $backup){throw 'Existing upgrade/rollback record; reconcile it before any further action'}
 if($DryRun){Write-Host 'DRY_RUN reviewed package and installed baseline verified; no changes';return}
 $identity=[Security.Principal.WindowsIdentity]::GetCurrent()
 $principal=New-Object Security.Principal.WindowsPrincipal($identity)
 if(!$principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator) -or $identity.User.Value -cne $ExpectedUserSid){throw 'Upgrade requires the independently elevated configured Windows owner'}
 Write-Warning "Unsigned protected service update. Reviewed archive SHA256: $ExpectedBundleSha256"
 foreach($n in $names){Write-Host ($n+' -> '+$newHashes['bin/'+$n])}
 if((Read-Host 'Type UPGRADE UNSIGNED BROKER to approve this exact package') -cne 'UPGRADE UNSIGNED BROKER'){throw 'Owner declined upgrade'}
 Assert-Current
 # Keep rollback inside the existing protected root. Do not modify ACLs, config or policy state.
 New-Item -ItemType Directory -Path $backup -ErrorAction Stop|Out-Null
 Assert-Regular $backup $true
 foreach($n in $names){
  Copy-Item -LiteralPath (Join-Path $bin $n) -Destination (Join-Path $backup ($n+'.previous')) -ErrorAction Stop
  [IO.File]::WriteAllBytes((Join-Path $backup ($n+'.next')),$payload['bin/'+$n])
 }
 for($i=0;$i -lt $names.Count;$i++){
  if((Get-FileHash -LiteralPath (Join-Path $backup ($names[$i]+'.previous'))).Hash -ine $ExpectedCurrentSha256[$i] -or
     (Get-FileHash -LiteralPath (Join-Path $backup ($names[$i]+'.next'))).Hash -ine $newHashes['bin/'+$names[$i]]){throw 'Staged or backup bytes mismatch; no service changes'}
 }
 $state='prepared'
 try{
  Stop-Service -Name 'MellowOwnerBroker' -ErrorAction Stop
  (Get-Service -Name 'MellowOwnerBroker').WaitForStatus([ServiceProcess.ServiceControllerStatus]::Stopped,[TimeSpan]::FromSeconds(20))
  $state='stopped'
  foreach($n in $names){[IO.File]::Replace((Join-Path $backup ($n+'.next')),(Join-Path $bin $n),(Join-Path $backup ($n+'.replaced')))}
  foreach($n in $names){if((Get-FileHash -LiteralPath (Join-Path $bin $n)).Hash -ine $newHashes['bin/'+$n]){throw 'Installed byte verification failed'}}
  Start-Service -Name 'MellowOwnerBroker' -ErrorAction Stop
  (Get-Service -Name 'MellowOwnerBroker').WaitForStatus([ServiceProcess.ServiceControllerStatus]::Running,[TimeSpan]::FromSeconds(20))
  Start-Sleep -Seconds 2
  if((Get-Service -Name 'MellowOwnerBroker').Status -ne 'Running'){throw 'Service stopped after startup'}
  Write-Host "UPGRADED_BINARY_VERIFIED; live owner and MCP acceptance still required. Rollback retained at $backup"
 }catch{
  $failure=$_.Exception.Message
  if($state -eq 'prepared'){throw "Upgrade interrupted before confirmed service stop: $failure. Inspect service and retained backup; do not retry."}
  try{
   if((Get-Service -Name 'MellowOwnerBroker').Status -ne 'Stopped'){Stop-Service -Name 'MellowOwnerBroker' -ErrorAction Stop;(Get-Service -Name 'MellowOwnerBroker').WaitForStatus([ServiceProcess.ServiceControllerStatus]::Stopped,[TimeSpan]::FromSeconds(20))}
   foreach($n in $names){
    $restore=Join-Path $backup ($n+'.restore')
    Copy-Item -LiteralPath (Join-Path $backup ($n+'.previous')) -Destination $restore -ErrorAction Stop
    [IO.File]::Replace($restore,(Join-Path $bin $n),(Join-Path $backup ($n+'.failed')))
   }
   for($i=0;$i -lt $names.Count;$i++){if((Get-FileHash -LiteralPath (Join-Path $bin $names[$i])).Hash -ine $ExpectedCurrentSha256[$i]){throw 'Rollback byte mismatch'}}
   Start-Service -Name 'MellowOwnerBroker' -ErrorAction Stop
   (Get-Service -Name 'MellowOwnerBroker').WaitForStatus([ServiceProcess.ServiceControllerStatus]::Running,[TimeSpan]::FromSeconds(20))
  }catch{throw "RECOVERY_REQUIRED: $($_.Exception.Message). Original failure: $failure. Retained backup: $backup"}
  throw "ROLLED_BACK: $failure. Retained backup: $backup"
 }
}
if($Upgrade){Invoke-OwnerBrokerUpgrade;return}

if(!(Test-Path -LiteralPath $BrokerBundle -PathType Leaf)){throw 'OwnerBroker package missing'}
if(!(Test-Path -LiteralPath ($BrokerBundle+'.sha256') -PathType Leaf)){throw 'OwnerBroker SHA256 sidecar missing'}
$sha=(Get-Content -LiteralPath ($BrokerBundle+'.sha256') -Raw).Trim()
if($sha -notmatch '^[0-9a-fA-F]{64}$' -or (Get-FileHash -LiteralPath $BrokerBundle -Algorithm SHA256).Hash -ine $sha){
 throw 'OwnerBroker package SHA256 mismatch'
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
$expectedMembers=@('bundle-manifest.json','bin/MellowOwnerService.exe','bin/MellowOwnerControl.exe','bin/MellowOwnerClient.exe')
$z=[IO.Compression.ZipFile]::OpenRead($BrokerBundle)
try{
 $members=@($z.Entries|Where-Object { $_.FullName -notin @('bin/','bin\') }|ForEach-Object {$_.FullName.Replace('\','/')})
 if($members.Count -ne $expectedMembers.Count){throw 'Broker bundle contains unexpected files'}
 foreach($member in $members){if($member -notin $expectedMembers){throw "Broker bundle contains untrusted member: $member"}}
}finally{$z.Dispose()}
$stage=Join-Path $env:TEMP ('MC-OwnerBroker-install-'+[guid]::NewGuid().ToString('N'))
[IO.Directory]::CreateDirectory($stage)|Out-Null
try{
 [IO.Compression.ZipFile]::ExtractToDirectory($BrokerBundle,$stage)
 $manifest=Get-Content -LiteralPath (Join-Path $stage 'bundle-manifest.json') -Raw|ConvertFrom-Json
 if([int]$manifest.schema -ne 1 -or [string]$manifest.product -cne 'MellowOwnerBroker' -or
    [string]$manifest.service -cne 'MellowOwnerBroker' -or [string]$manifest.run_as -cne 'LocalSystem' -or
    [int]$manifest.protocol -lt 1 -or [int]$manifest.protocol -gt 10 -or
    $manifest.signed -ne $false){throw 'Unexpected broker source/privilege protocol'}
 $files=@($manifest.files)
 if($files.Count -ne 3){throw 'Broker package must contain exactly three native executables'}
 foreach($item in $files){
  $rel=([string]$item.path).Replace('\','/')
  if($rel -notin @('bin/MellowOwnerService.exe','bin/MellowOwnerControl.exe','bin/MellowOwnerClient.exe')){
   throw 'Broker source member outside exact allowlist'
  }
  $f=Join-Path $stage ($rel.Replace('/','\'))
  if(!(Test-Path -LiteralPath $f -PathType Leaf)){throw "Missing broker source: $rel"}
  if([string]$item.sha256 -notmatch '^[0-9a-fA-F]{64}$' -or
     (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash -ine [string]$item.sha256){
    throw "Broker member SHA256 mismatch: $rel"
  }
 }
 $brokerHome=Join-Path $env:ProgramData 'MellowOwnerBroker'
 $service=Get-CimInstance Win32_Service -Filter "Name='MellowOwnerBroker'" -ErrorAction SilentlyContinue
 if($service -or (Test-Path -LiteralPath $brokerHome)){throw 'Existing owner service or directory must not be overwritten'}
 if($DryRun){Write-Host "DRY_RUN verified unsigned native broker bundle protocol=$($manifest.protocol)";return}
 $identity=[Security.Principal.WindowsIdentity]::GetCurrent()
 $principal=New-Object Security.Principal.WindowsPrincipal($identity)
 if(!$principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)){throw 'OwnerBroker installation requires explicit Windows admin authorization'}
 if($identity.User.Value -cne $ExpectedUserSid){throw 'Windows elevation switched the user; refusing broker owner identity mismatch'}
 Write-Warning 'This is an UNSIGNED owner-provided broker. Install only if the verified source machine and bundle SHA256 are trusted.'
 $approved=Read-Host 'Type INSTALL UNSIGNED BROKER to authorize this exact package'
 if($approved -cne 'INSTALL UNSIGNED BROKER'){throw 'Owner declined unsigned protected service installation'}
 [IO.Directory]::CreateDirectory((Join-Path $brokerHome 'bin'))|Out-Null
 $acl=New-Object System.Security.AccessControl.DirectorySecurity
 $acl.SetAccessRuleProtection($true,$false)
 $inherit=[Security.AccessControl.InheritanceFlags]::ContainerInherit -bor [Security.AccessControl.InheritanceFlags]::ObjectInherit
 foreach($sid in @(
   (New-Object System.Security.Principal.SecurityIdentifier('S-1-5-18')),
   (New-Object System.Security.Principal.SecurityIdentifier('S-1-5-32-544')))){
  $rule=New-Object System.Security.AccessControl.FileSystemAccessRule($sid,'FullControl',$inherit,[Security.AccessControl.PropagationFlags]::None,'Allow')
  $acl.AddAccessRule($rule)
 }
 $ownerSid=New-Object System.Security.Principal.SecurityIdentifier($ExpectedUserSid)
 $readRule=New-Object System.Security.AccessControl.FileSystemAccessRule($ownerSid,'ReadAndExecute',$inherit,[Security.AccessControl.PropagationFlags]::None,'Allow')
 $acl.AddAccessRule($readRule)
 (Get-Item -LiteralPath $brokerHome).SetAccessControl($acl)
 (Get-Item -LiteralPath (Join-Path $brokerHome 'bin')).SetAccessControl($acl)
 foreach($name in @('MellowOwnerService.exe','MellowOwnerControl.exe','MellowOwnerClient.exe')){
  Copy-Item -LiteralPath (Join-Path (Join-Path $stage 'bin') $name) -Destination (Join-Path (Join-Path $brokerHome 'bin') $name)
 }
 $config=@{protocol=[int]$manifest.protocol;owner_sid=$ExpectedUserSid}
 [IO.File]::WriteAllText((Join-Path $brokerHome 'config.json'),($config|ConvertTo-Json -Compress),[Text.UTF8Encoding]::new($false))
 $exe=Join-Path (Join-Path $brokerHome 'bin') 'MellowOwnerService.exe'
 $sc=Join-Path $env:SystemRoot 'System32\sc.exe'
 & $sc create 'MellowOwnerBroker' ('binPath= '+$exe) 'start= auto' 'obj= LocalSystem'
 if($LASTEXITCODE -ne 0){throw 'Windows service installation rejected; inspect SCM rights'}
 & $sc start 'MellowOwnerBroker'
 if($LASTEXITCODE -ne 0){throw 'Windows OwnerBroker startup failed; do not claim installation complete'}
 $installed=Get-CimInstance Win32_Service -Filter "Name='MellowOwnerBroker'" -ErrorAction Stop
 if([string]$installed.PathName -ine $exe -or [string]$installed.StartName -ine 'LocalSystem' -or
    [string]$installed.State -ine 'Running'){throw 'Broker Windows service readback identity or readiness mismatch'}
 Write-Host 'Owned MellowOwnerBroker service installed with newly generated owner SID; no old state copied.' -ForegroundColor Green
}finally{Remove-Item -LiteralPath $stage -Recurse -Force -ErrorAction SilentlyContinue}