[CmdletBinding()]
param([Alias('Home')][string]$GuardHome='', [int]$Port=0, [switch]$DryRun)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
$release=Read-GuardRelease $GuardHome
$cfg=$release.config
$bind=[string]$cfg.bind
if(-not $Port){$Port=[int]$cfg.port}
Assert-Loopback $bind $Port
if($Port -ne [int]$cfg.port){throw 'Port override must match installed Guard configuration'}
if(@($Port,[int]$cfg.hub_port,[int]$cfg.gateway_port | Select-Object -Unique).Count -ne 3){throw 'Guard/Hub/gateway port overlap'}
$module=[string]$cfg.entry_module
if($module -notmatch '^mellow_guard(?:\.[a-z_][a-z0-9_]*)+$'){throw 'Invalid Guard entry module'}
$auth=[string]$cfg.auth_file
if(-not (Test-Path -LiteralPath $auth -PathType Leaf)){throw 'Guard auth file missing; unauthenticated launch forbidden'}
$python=Join-Path $release.path 'venv\Scripts\python.exe'
if(-not (Test-Path -LiteralPath $python -PathType Leaf)){throw 'Versioned Guard Python missing'}
$receipt=Join-Path $GuardHome 'state\process.json'
if(Test-Path -LiteralPath $receipt){throw 'Guard process record exists; inspect ownership before launch'}
$occupied=Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if($occupied){throw ('Port '+$Port+' occupied; fixed port, no random fallback')}
if($DryRun){Write-Output ('DRY_RUN standalone Guard module='+$module+' port='+$Port);return}
$env:MELLOW_GUARD_HOME=$GuardHome
$env:MELLOW_GUARD_HUB_ROOT=[string]$cfg.hub_root
$env:MELLOW_GUARD_HUB_SOURCE=[string]$cfg.hub_source
$env:MELLOW_GUARD_HUB_PYTHON=[string]$cfg.hub_python
$env:MELLOW_GUARD_STAGING_ROOT=[string]$cfg.staging_root
Set-GuardRepairEnvironment -Config $cfg
$env:MELLOW_GUARD_AUTH_FILE=$auth
$env:MELLOW_GUARD_BIND=$bind
$env:MELLOW_GUARD_PORT=[string]$Port
$env:MELLOW_GUARD_HUB_PORT=[string]$cfg.hub_port
$env:MELLOW_GUARD_GATEWAY_PORT=[string]$cfg.gateway_port
$env:MELLOW_GUARD_VERSION=[string]$cfg.version
# No forwarding by default. Exact opt-in comes only from persisted current.json.
Set-GuardRelayEnvironment -Config $cfg
$env:MELLOW_GUARD_OAUTH_ENABLED='0'
$env:MELLOW_GUARD_GATEWAY_ENABLED='0'
if($cfg.relay_enabled -eq $true -and $cfg.gateway_enabled -ne $true){
 throw 'Enabled relay requires installed enabled gateway'
}

$env:PYTHONUTF8='1'
$logdir=Join-Path $GuardHome 'logs'
[IO.Directory]::CreateDirectory($logdir)|Out-Null
$p=Start-Process -FilePath $python -ArgumentList @('-m',$module) -WorkingDirectory $release.path -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $logdir 'guard.stdout.log') -RedirectStandardError (Join-Path $logdir 'guard.stderr.log')
$proc=Get-Process -Id $p.Id -ErrorAction Stop
Write-GuardJson $receipt @{
 pid=$p.Id;started_utc_ticks=$proc.StartTime.ToUniversalTime().Ticks
 executable=[IO.Path]::GetFullPath($python);module=$module;release_id=[string]$cfg.release_id
 bind=$bind;port=$Port
}
Write-Output ('STARTED verified Guard launcher pid='+$p.Id)
if($cfg.relay_enabled -eq $true){
    # Same installed release; separate launch verifies local OAuth/gateway contract.
    & (Join-Path $release.path 'scripts\start-gateway.ps1') -GuardHome $GuardHome
    if(-not $?){throw 'Guard started, but gateway launch failed; inspect owned receipts'}
    # Relay CLI is the sole SSH owner; parse its JSON. Exit zero alone is NOT success.
    Push-Location $release.path
    try {$relayOutput=@(& $python '-m' 'mellow_guard.relay' 'reconcile')}
    finally {Pop-Location}
    $relayExit=$LASTEXITCODE
    try{$relayResult=($relayOutput -join [Environment]::NewLine)|ConvertFrom-Json -ErrorAction Stop}
    catch{throw 'Guard/gateway started, relay reconcile returned invalid JSON; inspect handover'}
    if(-not $relayResult -or -not $relayResult.PSObject.Properties['state']){
        Push-Location $release.path
        try {$statusOutput=@(& $python '-m' 'mellow_guard.relay' 'status')}
        finally {Pop-Location}
        $statusExit=$LASTEXITCODE
        try{$statusResult=($statusOutput -join [Environment]::NewLine)|ConvertFrom-Json -ErrorAction Stop}
        catch{throw 'Relay reconcile reply missing and status unreadable; inspect handover'}
        if($statusExit -ne 0 -or -not $statusResult -or
           -not $statusResult.PSObject.Properties['state'] -or
           [string]$statusResult.state -cne 'running' -or $statusResult.owned -ne $true){
            throw 'Relay reconcile reply missing and running ownership unverified; inspect handover'
        }
        $relayResult=$statusResult
        $relayExit=0
    }
    if($relayExit -ne 0 -or [string]$relayResult.state -cne 'running' -or $relayResult.owned -ne $true){
        throw ('Guard/gateway started; relay NOT owned/running (state='+[string]$relayResult.state+'); do not adopt or stop foreign SSH')
    }
    Write-Output ('RELAY_RUNNING_OWNED pid='+[int]$relayResult.pid)
}
