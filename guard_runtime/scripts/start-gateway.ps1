[CmdletBinding()]
param([Alias('Home')][string]$GuardHome='', [switch]$DryRun)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
$installed=Read-GuardRelease $GuardHome
$cfg=$installed.config
if($cfg.gateway_enabled -ne $true -or $cfg.gateway.enabled -ne $true -or $cfg.oauth.enabled -ne $true){
 throw 'Gateway requires explicitly enabled gateway AND F OAuth in installed config'
}
# Relay lifecycle is invoked by start.ps1 only after this gateway is started.
if([string]$cfg.gateway.bind -cne '127.0.0.1' -or [int]$cfg.gateway.port -ne 8896){
 throw 'Gateway must bind fixed loopback 127.0.0.1:8896'
}
if([int]$cfg.port -ne 8898 -or [int]$cfg.hub_port -ne 8876 -or [int]$cfg.gateway_port -ne 8897){
 throw 'D gateway expects Guard8898, Hub8876, relay8897'
}
$redirects=@($cfg.oauth.allowed_redirect_uris)
Assert-GuardOAuthRedirects $redirects
if((@($cfg.gateway.redirect_uris) -join ([char]10)) -cne ($redirects -join ([char]10))){
 throw 'Gateway and F redirect allowlists differ'
}
$private=[IO.Path]::GetFullPath((Join-Path $GuardHome 'state\private'))
$db=[IO.Path]::GetFullPath((Join-Path $private 'guard-owner-consent.sqlite3'))
if(-not ([IO.Path]::GetFullPath([string]$cfg.oauth.state_db)).Equals($db,[StringComparison]::OrdinalIgnoreCase) -or
   -not ([IO.Path]::GetFullPath([string]$cfg.gateway.state_db)).Equals($db,[StringComparison]::OrdinalIgnoreCase)){
 throw 'Gateway and OAuth private DB must match Guard-owned state'
}
if(-not (Test-Path -LiteralPath $private -PathType Container)){throw 'Private state directory missing'}
$acl=(Get-Item -LiteralPath $private).GetAccessControl()
if(-not $acl.AreAccessRulesProtected){throw 'Private state ACL inheritance is unsafe'}
$credential=[string]$cfg.auth_file
if(-not (Test-Path -LiteralPath $credential -PathType Leaf)){throw 'Guard credential missing'}
foreach($file in @('gateway.py','oauth.py')){
 if(-not (Test-Path -LiteralPath (Join-Path $installed.path ('mellow_guard\'+$file)) -PathType Leaf)){
  throw ('Reviewed Guard module missing: '+$file)
 }
}
$python=Join-Path $installed.path 'venv\Scripts\python.exe'
if(-not (Test-Path -LiteralPath $python -PathType Leaf)){throw 'Versioned Guard Python missing'}
$receipt=Join-Path $GuardHome 'state\gateway-process.json'
if(Test-Path -LiteralPath $receipt){throw 'Gateway process receipt exists; inspect ownership first'}
if(Get-NetTCPConnection -LocalPort 8896 -State Listen -ErrorAction SilentlyContinue){
 throw 'Gateway fixed port 8896 already occupied; no fallback'
}
if($DryRun){Write-Output 'DRY_RUN Guard gateway 127.0.0.1:8896 explicit OAuth enabled';return}
$env:MELLOW_GUARD_HOME=$GuardHome
$env:MELLOW_GUARD_HUB_ROOT=[string]$cfg.hub_root
$env:MELLOW_GUARD_HUB_SOURCE=[string]$cfg.hub_source
$env:MELLOW_GUARD_HUB_PYTHON=[string]$cfg.hub_python
$env:MELLOW_GUARD_STAGING_ROOT=[string]$cfg.staging_root
Set-GuardRepairEnvironment -Config $cfg
Set-GuardRelayEnvironment -Config $cfg
$env:MELLOW_GUARD_AUTH_FILE=$credential
$env:MELLOW_GUARD_BIND=[string]$cfg.bind
$env:MELLOW_GUARD_PORT=[string]$cfg.port
$env:MELLOW_GUARD_HUB_PORT=[string]$cfg.hub_port
$env:MELLOW_GUARD_GATEWAY_PORT=[string]$cfg.gateway_port
$env:MELLOW_GUARD_GATEWAY_LISTEN_PORT='8896'
$env:MELLOW_GUARD_VERSION=[string]$cfg.version
$env:MELLOW_GUARD_GATEWAY_ENABLED='1'
$env:MELLOW_GUARD_GATEWAY_BIND='127.0.0.1'
$env:MELLOW_GUARD_GATEWAY_OAUTH_STATE_DB=$db
$env:MELLOW_GUARD_GATEWAY_REDIRECT_URIS=ConvertTo-Json -InputObject $redirects -Compress
$env:PYTHONUTF8='1'
$logs=Join-Path $GuardHome 'logs'
[IO.Directory]::CreateDirectory($logs)|Out-Null
$process=Start-Process -FilePath $python -ArgumentList @('-m','mellow_guard.gateway') -WorkingDirectory $installed.path -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $logs 'gateway.stdout.log') -RedirectStandardError (Join-Path $logs 'gateway.stderr.log')
$p=Get-Process -Id $process.Id -ErrorAction Stop
Write-GuardJson $receipt @{pid=$process.Id;started_utc_ticks=$p.StartTime.ToUniversalTime().Ticks;executable=[IO.Path]::GetFullPath($python);module='mellow_guard.gateway';release_id=[string]$cfg.release_id;bind='127.0.0.1';port=8896}
Write-Output ('STARTED owned local gateway pid='+$process.Id)
