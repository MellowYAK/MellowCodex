[CmdletBinding()]
param([Alias('Home')][string]$GuardHome='', [switch]$DryRun)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
$receipt=Join-Path $GuardHome 'state\process.json'
if(-not (Test-Path -LiteralPath $receipt -PathType Leaf)){throw 'No Guard process receipt'}
$owned=Get-Content -LiteralPath $receipt -Raw -Encoding UTF8|ConvertFrom-Json
if([int]$owned.pid -le 0 -or [string]$owned.module -notmatch '^mellow_guard(?:\.[a-z_][a-z0-9_]*)+$'){throw 'Invalid process receipt'}
$proc=Get-Process -Id ([int]$owned.pid) -ErrorAction SilentlyContinue
if(-not $proc){throw 'Guard process is absent; preserve receipt for reconciliation'}
if($proc.StartTime.ToUniversalTime().Ticks -ne [int64]$owned.started_utc_ticks){throw 'Guard PID reused; refuse termination'}
$expected=[IO.Path]::GetFullPath([string]$owned.executable)
$actual=[IO.Path]::GetFullPath($proc.Path)
if(-not $expected.Equals($actual,[StringComparison]::OrdinalIgnoreCase)){throw 'Guard executable mismatch'}
$cim=Get-CimInstance Win32_Process -Filter ('ProcessId = '+[int]$owned.pid) -ErrorAction Stop
if(-not $cim -or -not [string]$cim.CommandLine -or
    -not ([string]$cim.CommandLine).Contains(('-m '+[string]$owned.module))){throw 'Guard invocation ownership mismatch'}
if($DryRun){Write-Output ('DRY_RUN owned Guard pid='+$owned.pid);return}
# Stop order: exact owned relay first, then owned gateway, then exact Guard PID.
# Never terminate an unowned legacy SSH forwarder.
$release=Read-GuardRelease $GuardHome
$cfg=$release.config
if($cfg.relay_enabled -eq $true){
    $env:MELLOW_GUARD_HOME=$GuardHome
    $env:MELLOW_GUARD_AUTH_FILE=[string]$cfg.auth_file
    $env:MELLOW_GUARD_HUB_ROOT=[string]$cfg.hub_root
    $env:MELLOW_GUARD_HUB_SOURCE=[string]$cfg.hub_source
    $env:MELLOW_GUARD_STAGING_ROOT=[string]$cfg.staging_root
    Set-GuardRepairEnvironment -Config $cfg
    Set-GuardRelayEnvironment -Config $cfg
    $python=Join-Path $release.path 'venv\Scripts\python.exe'
    Push-Location $release.path
    try {$relayOutput=@(& $python '-m' 'mellow_guard.relay' 'stop')}
    finally {Pop-Location}
    $relayExit=$LASTEXITCODE
    try{$relayResult=($relayOutput -join [Environment]::NewLine)|ConvertFrom-Json -ErrorAction Stop}
    catch{throw 'Relay stop returned invalid JSON; preserving all process ownership records'}
    if(-not $relayResult -or -not $relayResult.PSObject.Properties['state']){
        # The relay may have stopped successfully before its reply was lost.
        # An independent status read is required before accepting that result.
        Push-Location $release.path
        try {$statusOutput=@(& $python '-m' 'mellow_guard.relay' 'status')}
        finally {Pop-Location}
        $statusExit=$LASTEXITCODE
        try{$statusResult=($statusOutput -join [Environment]::NewLine)|ConvertFrom-Json -ErrorAction Stop}
        catch{throw 'Relay stop reply missing and status unreadable; preserve ownership records'}
        if($statusExit -ne 0 -or -not $statusResult -or
           -not $statusResult.PSObject.Properties['state'] -or
           [string]$statusResult.state -notin @('stopped','disabled') -or
           $statusResult.owned -eq $true){
            throw 'Relay stop reply missing and stopped state unverified; preserve ownership records'
        }
        $relayResult=$statusResult
        $relayExit=0
    }
    if($relayExit -ne 0 -or [string]$relayResult.state -notin @('stopped','disabled') -or $relayResult.owned -eq $true){
        throw ('Relay stop not confirmed; state='+[string]$relayResult.state+'; preserve all processes')
    }
    Write-Output ('RELAY_STOP_CONFIRMED state='+[string]$relayResult.state)
}else{
    $relayOwned=Join-Path $GuardHome 'state\relay-owned.json'
    if(Test-Path -LiteralPath $relayOwned){throw 'Relay signed ownership record exists while disabled; reconcile manually before Guard stop'}
}
$gatewayReceipt=Join-Path $GuardHome 'state\gateway-process.json'
if(Test-Path -LiteralPath $gatewayReceipt){
    & (Join-Path $release.path 'scripts\stop-gateway.ps1') -GuardHome $GuardHome
    if(-not $?){throw 'Gateway stop failed; preserve Guard ownership receipt'}
}


Stop-Process -Id ([int]$owned.pid) -ErrorAction Stop
Wait-Process -Id ([int]$owned.pid) -Timeout 15 -ErrorAction SilentlyContinue
if(Get-Process -Id ([int]$owned.pid) -ErrorAction SilentlyContinue){throw 'Guard did not exit; retain receipt'}
Remove-Item -LiteralPath $receipt -Force
Write-Output ('STOPPED owned Guard pid='+$owned.pid)
