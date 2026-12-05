[CmdletBinding()]
param([Alias('Home')][string]$GuardHome='', [switch]$DryRun)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
$receipt=Join-Path $GuardHome 'state\gateway-process.json'
if(-not (Test-Path -LiteralPath $receipt -PathType Leaf)){
 throw 'No owned gateway process receipt'
}
$owned=Get-Content -LiteralPath $receipt -Raw -Encoding UTF8 | ConvertFrom-Json
if([int]$owned.pid -le 0 -or [string]$owned.module -cne 'mellow_guard.gateway'){
 throw 'Invalid gateway process receipt'
}
if([string]$owned.bind -cne '127.0.0.1' -or [int]$owned.port -ne 8896){
 throw 'Gateway process receipt has unexpected bind or port'
}
$installed=Read-GuardRelease $GuardHome
if([string]$owned.release_id -cne [string]$installed.config.release_id){
 throw 'Gateway process release differs from installed release'
}
$p=Get-Process -Id ([int]$owned.pid) -ErrorAction SilentlyContinue
if(-not $p){throw 'Gateway PID is gone; preserve receipt for reconciliation'}
if($p.StartTime.ToUniversalTime().Ticks -ne [int64]$owned.started_utc_ticks){
 throw 'Gateway PID reused; refusing termination'
}
$expected=[IO.Path]::GetFullPath((Join-Path $installed.path 'venv\Scripts\python.exe'))
$recorded=[IO.Path]::GetFullPath([string]$owned.executable)
$actual=[IO.Path]::GetFullPath($p.Path)
if(-not $actual.Equals($expected,[StringComparison]::OrdinalIgnoreCase) -or
   -not $actual.Equals($recorded,[StringComparison]::OrdinalIgnoreCase)){
 throw 'Gateway interpreter ownership mismatch'
}
$cim=Get-CimInstance Win32_Process -Filter ('ProcessId = '+[int]$owned.pid) -ErrorAction Stop
if(-not $cim -or -not [string]$cim.CommandLine -or
   -not ([string]$cim.CommandLine).Contains('-m mellow_guard.gateway')){
 throw 'Gateway module invocation ownership mismatch'
}
if($DryRun){
 Write-Output ('DRY_RUN verified gateway ownership for pid='+$owned.pid)
 return
}
Stop-Process -Id ([int]$owned.pid) -ErrorAction Stop
Wait-Process -Id ([int]$owned.pid) -Timeout 15 -ErrorAction SilentlyContinue
if(Get-Process -Id ([int]$owned.pid) -ErrorAction SilentlyContinue){
 throw 'Gateway did not exit; ownership receipt retained'
}
Remove-Item -LiteralPath $receipt -Force
Write-Output ('STOPPED owned gateway pid='+$owned.pid)
