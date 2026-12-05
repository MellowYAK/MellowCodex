[CmdletBinding()]
param(
 [Alias('Home')][string]$GuardHome='',
 [Parameter(Mandatory=$true)][ValidatePattern('^[A-Za-z0-9_-]{8,128}$')][string]$RequestId,
 [switch]$DryRun
)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
$release=Read-GuardRelease $GuardHome
$cfg=$release.config
if(-not $cfg.oauth -or $cfg.oauth.enabled -ne $true){
 throw 'OAuth is disabled in the installed Guard configuration'
}
$private=Join-Path $GuardHome 'state\private'
$db=Join-Path $private 'guard-owner-consent.sqlite3'
if(-not ([IO.Path]::GetFullPath([string]$cfg.oauth.state_db)).Equals(
 [IO.Path]::GetFullPath($db),[StringComparison]::OrdinalIgnoreCase)){
 throw 'OAuth state database does not match Guard-owned private state'
}
$oauth=Join-Path $release.path 'mellow_guard\oauth.py'
if(-not (Test-Path -LiteralPath $oauth -PathType Leaf)){
 throw 'F OAuth module is not installed in the verified Guard release'
}
if(-not (Test-Path -LiteralPath $db -PathType Leaf)){
 throw 'No pending OAuth request store; no decision can be recorded'
}
if(((Get-Item -LiteralPath $db -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){
 throw 'Linked OAuth state file is forbidden'
}
$privateState=Get-Item -LiteralPath $private -Force -ErrorAction Stop
if(($privateState.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){
 throw 'Linked OAuth private state path is forbidden'
}
$python=Join-Path $release.path 'venv\Scripts\python.exe'
if(-not (Test-Path -LiteralPath $python -PathType Leaf)){throw 'Versioned Guard interpreter is missing'}
if($DryRun){
 Write-Output ('DRY_RUN foreground F owner-decision request-id='+$RequestId)
 return
}
# Interactive foreground terminal is mandatory. Do not use Start-Process or
# background execution: F independently checks stdin/stdout TTY and requires
# typing APPROVE <request-id> or DENY <request-id> for one exact pending grant.
$env:PYTHONNOUSERSITE='1'
$env:PYTHONPATH=$release.path
Push-Location $release.path
try{
 & $python '-m' 'mellow_guard.oauth' 'owner-decision' '--state-db' $db '--request-id' $RequestId
 if($LASTEXITCODE -ne 0){throw 'F owner-decision CLI rejected or aborted the request'}
}finally{
 Pop-Location
}
