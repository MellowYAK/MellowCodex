[CmdletBinding()]
param(
 [string]$SourceRoot=(Split-Path -Parent $PSScriptRoot),
 [Alias('Home')][string]$GuardHome='', [string]$HubRoot='E:\AI',
 [string]$HubSource='E:\AI\repos\local-agent-hub',
 [string]$HubPython='E:\AI\tools\hub-venv\Scripts\python.exe',
 [string]$StagingRoot='E:\AI\candidates',
 [string[]]$AllowedPaths=@(), [string[]]$AllowedTestTargets=@(),
 [string]$TestPython='',
 [string]$BasePython='E:\AI\tools\python\cpython-3.12.16-windows-x86_64-none\python.exe',
 [string]$UvExe='E:\AI\tools\uv\uv.exe',
 [string]$Bind='127.0.0.1',[int]$Port=8898,
 [int]$HubPort=8876,[int]$GatewayPort=8897,
 [string]$AuthFile='', [string]$EntryModule='mellow_guard.mcp_server',
 [switch]$EnableOAuth, [switch]$EnableGateway, [string[]]$AllowedRedirectUris=@(),
 [switch]$EnableRelay, [string]$RelaySSH='', [string]$RelayIdentityFile='',
 [string]$RelayKnownHosts='', [string]$RelayUser='', [string]$RelayHost='',
 [int]$RelayRemotePort=18897, [int]$RelayLocalPort=8896, [int]$RelayMaxRestarts=3,
 [switch]$DryRun
)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
Assert-Loopback $Bind $Port
if(@($Port,$HubPort,$GatewayPort | Select-Object -Unique).Count -ne 3){throw 'Guard/Hub/gateway ports must differ'}
foreach($p in @($Port,$HubPort,$GatewayPort)){if($p -lt 1024 -or $p -gt 65535){throw 'Invalid fixed port'}}
Assert-OutOfHub $GuardHome $HubSource
Assert-OutOfHub $StagingRoot $HubSource
if($EntryModule -notmatch '^mellow_guard(?:\.[a-z_][a-z0-9_]*)+$'){throw 'Entrypoint outside mellow_guard'}
$relaySettings=@{
 enabled=[bool]$EnableRelay; ssh=$RelaySSH; identity_file=$RelayIdentityFile
 known_hosts=$RelayKnownHosts; user=$RelayUser; host=$RelayHost
 remote_port=$RelayRemotePort; local_port=$RelayLocalPort; max_restarts=$RelayMaxRestarts
}
if($EnableRelay){
 if(-not $EnableGateway -or -not $EnableOAuth){
    throw 'Relay requires explicit -EnableGateway and -EnableOAuth'
 }
 Assert-GuardRelayPolicy -Relay $relaySettings -HubSource $HubSource
}else{
 if($RelaySSH -or $RelayIdentityFile -or $RelayKnownHosts -or $RelayUser -or $RelayHost -or
    $RelayRemotePort -ne 18897 -or $RelayLocalPort -ne 8896 -or $RelayMaxRestarts -ne 3){
    throw 'Relay settings supplied while relay disabled; explicit -EnableRelay required'
 }
}
if($EnableGateway){
 if(-not $EnableOAuth){throw 'Gateway requires explicitly enabled F OAuth'}
 if($Port -ne 8898 -or $HubPort -ne 8876 -or $GatewayPort -ne 8897){
  throw 'D gateway requires fixed Guard8898 Hub8876 relay8897 layout'
 }
 if(-not (Test-Path -LiteralPath (Join-Path $SourceRoot 'mellow_guard\gateway.py') -PathType Leaf)){
  throw 'Reviewed D gateway module required before gateway enable'
 }
}
if($EnableOAuth){
 Assert-GuardOAuthRedirects $AllowedRedirectUris
 if(-not (Test-Path -LiteralPath (Join-Path $SourceRoot 'mellow_guard\oauth.py') -PathType Leaf)){
  throw 'Reviewed F OAuth module required before enabling OAuth'
 }
}else{
 if($AllowedRedirectUris.Count -ne 0){throw 'Redirects supplied while OAuth disabled; explicit -EnableOAuth required'}
}

if(-not $AuthFile){$AuthFile=Join-Path $GuardHome 'state\auth.key'}
$AuthFile=[IO.Path]::GetFullPath($AuthFile)
$homeBound=[IO.Path]::GetFullPath($GuardHome).TrimEnd('\')
if(-not $AuthFile.StartsWith(($homeBound+'\'),[StringComparison]::OrdinalIgnoreCase)){
 throw 'Guard credential must be inside independent Guard home'
}
$hub=[IO.Path]::GetFullPath($HubSource).TrimEnd('\')
if($AuthFile.StartsWith($hub+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Auth file inside live Hub'}
if(-not (Test-Path -LiteralPath $HubPython -PathType Leaf)){throw 'Hub interpreter file required'}
if(-not (Test-Path -LiteralPath $UvExe -PathType Leaf)){throw 'Pinned uv missing'}
if(-not (Test-Path -LiteralPath $BasePython -PathType Leaf)){throw 'Pinned Python missing'}
Assert-GuardRepairPolicy -AllowedPaths $AllowedPaths -AllowedTestTargets $AllowedTestTargets -TestPython $TestPython -HubPython $HubPython -HubSource $HubSource
if(-not ([IO.Path]::GetFullPath($TestPython)).Equals([IO.Path]::GetFullPath($BasePython),[StringComparison]::OrdinalIgnoreCase)){
 throw 'Trusted independent test Python must match pinned installer BasePython'
}

# Do not provision into or mutate an existing interpreter. The owner supplies
# an independent, pinned test environment with the project test dependencies.
& $TestPython -I -B -c 'import pytest, fastapi, httpx, mcp; print(pytest.__version__)'
if($LASTEXITCODE -ne 0){throw 'Independent test environment lacks locked project test dependencies; provision it before installing Guard'}

if((Get-Content -LiteralPath (Join-Path $SourceRoot 'VERSION') -Raw).Trim() -ne '0.1.1'){throw 'Package version mismatch'}
foreach($name in @('__init__.py','core.py','journal.py','supervisor.py','config.py','mcp_server.py')){
 if(-not (Test-Path -LiteralPath (Join-Path $SourceRoot ('mellow_guard\'+$name)) -PathType Leaf)){throw ('A/D module missing: '+$name)}
}
$files=@{}
foreach($dir in @('mellow_guard','scripts')){
 $source=Join-Path $SourceRoot $dir
 foreach($f in @(Get-ChildItem -LiteralPath $source -File -Recurse)){
  if(($f.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'Linked release member'}
  if($f.FullName -match '__pycache__|\.pyc$'){continue}
  $relative=$f.FullName.Substring($SourceRoot.TrimEnd('\').Length+1).Replace('\','/')
  $files[$relative]=Get-Sha $f.FullName
 }
}
foreach($name in @('pyproject.toml','requirements.lock.txt','VERSION')){
 $files[$name]=Get-Sha (Join-Path $SourceRoot $name)
}
$joined=($files.Keys|Sort-Object|ForEach-Object {$_+'='+$files[$_]}) -join ([char]10)
$sha=[Security.Cryptography.SHA256]::Create()
try{$sum=([BitConverter]::ToString($sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($joined)))).Replace('-','').ToLowerInvariant()}finally{$sha.Dispose()}
$releaseId='0.1.1-'+$sum.Substring(0,16)
$target=Join-Path (Join-Path $GuardHome 'releases') $releaseId
if($DryRun){
 Write-Output ('DRY_RUN Guard release='+$releaseId+' files='+$files.Count+' bind='+$Bind+' port='+$Port)
 return
}
if(-not (Test-Path -LiteralPath $AuthFile -PathType Leaf)){throw 'Install requires pre-provisioned auth file inside Guard home'}
if(((Get-Item -LiteralPath $AuthFile -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){
 throw 'Linked Guard credential file is forbidden'
}
$ownerCredential=[IO.File]::ReadAllBytes($AuthFile)
if($ownerCredential.Length -lt 48 -or @($ownerCredential|Select-Object -Unique).Count -lt 12 -or
   $ownerCredential -contains 10 -or $ownerCredential -contains 13){
 throw 'Missing or weak Guard owner credential'
}
if(Test-Path -LiteralPath $target){throw 'Immutable Guard release already exists'}
# Separate persistent consent state is never inside a replaceable release or Hub.
$privateState=Initialize-GuardPrivateState $GuardHome
$consentDb=Join-Path $privateState 'guard-owner-consent.sqlite3'
$incoming=Join-Path $GuardHome '.incoming'
[IO.Directory]::CreateDirectory($incoming)|Out-Null
[IO.Directory]::CreateDirectory((Join-Path $GuardHome 'releases'))|Out-Null
$stage=Join-Path $incoming ([guid]::NewGuid().ToString('N'))
[IO.Directory]::CreateDirectory($stage)|Out-Null
try {
 foreach($relative in $files.Keys){
  $origin=Join-Path $SourceRoot ($relative.Replace('/','\'))
  $dest=Join-Path $stage ($relative.Replace('/','\'))
  [IO.Directory]::CreateDirectory((Split-Path $dest -Parent))|Out-Null
  [IO.File]::WriteAllBytes($dest,[IO.File]::ReadAllBytes($origin))
  if((Get-Sha $dest) -cne $files[$relative]){throw 'Guard staged hash mismatch'}
 }
 $venv=Join-Path $stage 'venv'
 & $UvExe venv --python $BasePython $venv
 if($LASTEXITCODE -ne 0){throw 'Independent Guard venv setup failed'}
 $interpreter=Join-Path $venv 'Scripts\python.exe'
 & $UvExe pip sync --python $interpreter (Join-Path $stage 'requirements.lock.txt')
 if($LASTEXITCODE -ne 0){throw 'Pinned Guard venv dependency setup failed'}
 Write-GuardJson (Join-Path $stage 'source-manifest.json') @{
  release_id=$releaseId; version='0.1.1'; files=$files; entry_module=$EntryModule
 }
 [IO.Directory]::Move($stage,$target)
 # A prepared upgrade must not change the active release while its owned
 # processes still carry receipts for the previous release. The independent
 # handover script switches this pointer only after an official stop.
 $activePointer=Join-Path $GuardHome 'current.json'
 $pointerTarget=$activePointer
 if(Test-Path -LiteralPath $activePointer -PathType Leaf){
   $pending=Join-Path $GuardHome 'pending'
   [IO.Directory]::CreateDirectory($pending)|Out-Null
   $pointerTarget=Join-Path $pending ($releaseId+'.json')
   if(Test-Path -LiteralPath $pointerTarget){throw 'Pending Guard release already exists'}
 }
 Write-GuardJson $pointerTarget @{
  release_id=$releaseId; version='0.1.1'; entry_module=$EntryModule
  hub_root=[IO.Path]::GetFullPath($HubRoot)
  hub_source=[IO.Path]::GetFullPath($HubSource)
  hub_python=[IO.Path]::GetFullPath($HubPython)
  staging_root=[IO.Path]::GetFullPath($StagingRoot)
   allowed_paths=@($AllowedPaths); allowed_test_targets=@($AllowedTestTargets)
   test_python=[IO.Path]::GetFullPath($TestPython)
   trusted_base_python=[IO.Path]::GetFullPath($BasePython)
  auth_file=$AuthFile; bind=$Bind; port=$Port; hub_port=$HubPort; gateway_port=$GatewayPort
  oauth=@{enabled=[bool]$EnableOAuth; state_db=$consentDb; allowed_redirect_uris=@($AllowedRedirectUris)}
  gateway_enabled=[bool]$EnableGateway; relay_enabled=[bool]$EnableRelay; relay=$relaySettings
  gateway=@{enabled=[bool]$EnableGateway; bind='127.0.0.1'; port=8896; state_db=$consentDb; redirect_uris=@($AllowedRedirectUris)}
 }
 $history=Join-Path (Join-Path $GuardHome 'history') ('install-'+[guid]::NewGuid().ToString('N')+'.json')
 Write-GuardJson $history @{action='install';release_id=$releaseId;result='prepared';version='0.1.1'}
 Write-Output ('PREPARED standalone release='+$releaseId+' pointer='+$pointerTarget+' (no service changed)')
} catch {
 if(Test-Path -LiteralPath $stage){Remove-Item -LiteralPath $stage -Recurse -Force}
 throw
}
