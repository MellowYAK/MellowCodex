[CmdletBinding()]
param(
 [Alias('Home')][string]$GuardHome='',
 [Parameter(Mandatory=$true)][ValidatePattern('^[a-f0-9]{32}$')][string]$UpdateId,
 [switch]$Rollback,
 [switch]$DryRun
)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
$identity=[Security.Principal.WindowsIdentity]::GetCurrent()
$principal=New-Object Security.Principal.WindowsPrincipal($identity)
if(-not $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)){
 throw 'Hub interpreter handover requires local owner approval (Windows UAC)'
}
$lockPath=Join-Path $GuardHome 'state\release-handover.lock'
$lock=[IO.File]::Open($lockPath,[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
try {
 $release=Read-GuardRelease $GuardHome
 $config=$release.config
 $job=Join-Path (Join-Path ([string]$config.hub_root) 'control-plane-updates') $UpdateId
 $job=[IO.Path]::GetFullPath($job)
 $root=[IO.Path]::GetFullPath([string]$config.hub_root).TrimEnd('\')
 if(-not $job.StartsWith(($root+'\control-plane-updates\'),[StringComparison]::OrdinalIgnoreCase)){
  throw 'Update journal outside configured Hub root'
 }
 if(((Get-Item -LiteralPath $job -ErrorAction Stop).Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'Linked update journal'}
 $manifestPath=Join-Path $job 'manifest.json'
 $manifest=Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
 if([string]$manifest.id -cne $UpdateId -or
    -not ([IO.Path]::GetFullPath([string]$manifest.root)).Equals($root,[StringComparison]::OrdinalIgnoreCase)){
  throw 'Update journal identity mismatch'
 }
 if($manifest.verified_candidate -ne $true){throw 'Verified update candidate required'}
 if(-not $manifest.environment){throw 'Update has no prepared dependency environment'}
 $supervisor=Join-Path $job 'supervisor.py'
 if((Get-Sha $supervisor) -cne [string]$manifest.supervisor_sha256){throw 'Prepared supervisor changed'}
 $lockFile=Join-Path $job 'environment.lock.txt'
 if((Get-Sha $lockFile) -cne [string]$manifest.environment.lock_sha256){throw 'Prepared dependency lock changed'}
 $nextPython=[IO.Path]::GetFullPath([string]$manifest.environment.python)
 $expected=Join-Path $job 'environment\Scripts\python.exe'
 if(-not $nextPython.Equals([IO.Path]::GetFullPath($expected),[StringComparison]::OrdinalIgnoreCase)){
  throw 'Prepared interpreter path mismatch'
 }
 if((Get-Sha $nextPython) -cne [string]$manifest.environment.python_sha256){throw 'Prepared interpreter changed'}
 $oldPython=[IO.Path]::GetFullPath([string]$manifest.python)
 if(-not (Test-Path -LiteralPath $oldPython -PathType Leaf)){throw 'Previous interpreter missing'}
 $journal=Join-Path (Join-Path $GuardHome 'history') ('hub-python-'+$UpdateId+'.json')
 $current=[IO.Path]::GetFullPath([string]$config.hub_python)
 if($Rollback){
  if(-not (Test-Path -LiteralPath $journal -PathType Leaf)){throw 'No owner handover journal for rollback'}
  $state=Get-Content -LiteralPath $journal -Raw -Encoding UTF8|ConvertFrom-Json
  if([string]$state.update_id -cne $UpdateId -or [string]$state.previous_python -cne $oldPython -or
     [string]$state.prepared_python -cne $nextPython){throw 'Owner handover journal mismatch'}
  if(-not $current.Equals($nextPython,[StringComparison]::OrdinalIgnoreCase)){
   throw 'Current interpreter changed; rollback requires owner review'
  }
  if($DryRun){Write-Output ('DRY_RUN restore hub_python update='+$UpdateId);return}
  $config.hub_python=$oldPython
  Write-GuardJson (Join-Path $GuardHome 'current.json') $config
  $state.state='RESTORED';$state.updated_utc=[DateTime]::UtcNow.ToString('o')
  Write-GuardJson $journal $state
  Write-Output ('RESTORED hub_python update='+$UpdateId)
 }else{
  if(-not $current.Equals($oldPython,[StringComparison]::OrdinalIgnoreCase)){
   throw 'Current interpreter does not match update baseline'
  }
  if(Test-Path -LiteralPath $journal -PathType Leaf){throw 'Owner handover journal already exists'}
  if($DryRun){Write-Output ('DRY_RUN select hub_python update='+$UpdateId);return}
  $state=@{update_id=$UpdateId;release_id=[string]$config.release_id;previous_python=$oldPython;
    prepared_python=$nextPython;state='PREPARED';updated_utc=[DateTime]::UtcNow.ToString('o')}
  Write-GuardJson $journal $state
  $config.hub_python=$nextPython
  Write-GuardJson (Join-Path $GuardHome 'current.json') $config
  $state.state='SELECTED';$state.updated_utc=[DateTime]::UtcNow.ToString('o')
  Write-GuardJson $journal $state
  Write-Output ('SELECTED hub_python update='+$UpdateId)
 }
} finally {$lock.Dispose()}
