[CmdletBinding()]
param(
 [Alias('Home')][string]$GuardHome='',
 [Parameter(Mandatory=$true)][ValidatePattern('^0\.[0-9]+\.[0-9]+-[a-f0-9]{16}$')][string]$ReleaseId,
 [switch]$DryRun
)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
$identity=[Security.Principal.WindowsIdentity]::GetCurrent()
$principal=New-Object Security.Principal.WindowsPrincipal($identity)
if(-not $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)){
 throw 'Guard handover requires local owner approval (Windows UAC)'
}
$lockPath=Join-Path $GuardHome 'state\release-handover.lock'
[IO.Directory]::CreateDirectory((Split-Path -Parent $lockPath))|Out-Null
$lock=[IO.File]::Open($lockPath,[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
try {
 $old=Read-GuardRelease $GuardHome
 $oldId=[string]$old.config.release_id
 if($oldId -ceq $ReleaseId){throw 'Target release is already active'}
 $newPath=Join-Path (Join-Path $GuardHome 'releases') $ReleaseId
 if(-not (Test-Path -LiteralPath $newPath -PathType Container)){throw 'Prepared release missing'}
 if(((Get-Item -LiteralPath $newPath).Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'Linked release forbidden'}
 $manifest=Get-Content -LiteralPath (Join-Path $newPath 'source-manifest.json') -Raw -Encoding UTF8|ConvertFrom-Json
 if([string]$manifest.release_id -cne $ReleaseId){throw 'Prepared release identity mismatch'}
 foreach($item in @($manifest.files.PSObject.Properties)){
   if($item.Name -notmatch '^(mellow_guard|scripts)/[a-zA-Z0-9_./-]+$' -and
      $item.Name -notin @('VERSION','pyproject.toml','requirements.lock.txt')){throw 'Unapproved release member'}
   $parts=$item.Name.Split('/')
   if($parts -contains '.' -or $parts -contains '..'){throw 'Unsafe release member'}
   $file=Join-Path $newPath ($item.Name.Replace('/','\'))
   if(-not (Test-Path -LiteralPath $file -PathType Leaf)){throw 'Prepared release member missing'}
   if(((Get-Item -LiteralPath $file).Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'Linked release member'}
   if((Get-Sha $file) -cne [string]$item.Value){throw 'Prepared release member changed'}
 }
 foreach($category in @('mellow_guard','scripts')){
   foreach($file in @(Get-ChildItem -LiteralPath (Join-Path $newPath $category) -Force -Recurse)){
     if(($file.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'Linked release path'}
     if($file.PSIsContainer){continue}
     $relative=$file.FullName.Substring($newPath.TrimEnd('\').Length+1).Replace('\','/')
     if($relative -match '__pycache__|\.pyc$'){continue}
     if(-not $manifest.files.PSObject.Properties[$relative]){throw 'Unlisted prepared release member'}
   }
 }
 if(-not (Test-Path -LiteralPath (Join-Path $newPath 'venv\Scripts\python.exe') -PathType Leaf)){
   throw 'Prepared release interpreter missing'
 }
 $pending=Join-Path (Join-Path $GuardHome 'pending') ($ReleaseId+'.json')
 if(-not (Test-Path -LiteralPath $pending -PathType Leaf)){throw 'Prepared configuration missing'}
 $next=Get-Content -LiteralPath $pending -Raw -Encoding UTF8|ConvertFrom-Json
 if([string]$next.release_id -cne $ReleaseId){throw 'Prepared configuration identity mismatch'}
 if([string]$next.auth_file -cne [string]$old.config.auth_file -or
    [string]$next.hub_source -cne [string]$old.config.hub_source -or
    [string]$next.bind -cne [string]$old.config.bind -or
    [int]$next.port -ne [int]$old.config.port){throw 'Protected connection configuration changed'}
 if(-not (Test-Path -LiteralPath ([string]$next.hub_python) -PathType Leaf)){
   throw 'Configured Hub interpreter missing'
 }
 $guardReceipt=Join-Path $GuardHome 'state\process.json'
 $gatewayReceipt=Join-Path $GuardHome 'state\gateway-process.json'
 foreach($receipt in @($guardReceipt,$gatewayReceipt)){
   if(Test-Path -LiteralPath $receipt){
     $owned=Get-Content -LiteralPath $receipt -Raw -Encoding UTF8|ConvertFrom-Json
     if([string]$owned.release_id -cne $oldId){throw 'Active receipt belongs to another release'}
   }
 }
 if((Test-Path -LiteralPath $gatewayReceipt) -and -not (Test-Path -LiteralPath $guardReceipt)){
   throw 'Gateway receipt without Guard receipt requires reconciliation'
 }
 $stale=@()
 foreach($receipt in @($guardReceipt,$gatewayReceipt)){
   if(-not (Test-Path -LiteralPath $receipt)){continue}
   $owned=Get-Content -LiteralPath $receipt -Raw -Encoding UTF8|ConvertFrom-Json
   $proc=Get-Process -Id ([int]$owned.pid) -ErrorAction SilentlyContinue
   if($proc){continue}
   $port=[int]$owned.port
   if(Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue){
     throw 'Receipt process absent but its port is occupied; owner review required'
   }
   $expected=[IO.Path]::GetFullPath((Join-Path $old.path 'venv\Scripts\python.exe'))
   if(-not $expected.Equals([IO.Path]::GetFullPath([string]$owned.executable),[StringComparison]::OrdinalIgnoreCase)){
     throw 'Stale receipt executable does not match active release'
   }
   $stale+=,$receipt
 }
 if((Test-Path -LiteralPath $guardReceipt) -and $stale -notcontains $guardReceipt){
   & (Join-Path $old.path 'scripts\stop.ps1') -GuardHome $GuardHome -DryRun | Out-Null
 }
 if($DryRun){Write-Output ('DRY_RUN handover '+$oldId+' -> '+$ReleaseId+' stale_receipts='+$stale.Count);return}
 $journal=Join-Path (Join-Path $GuardHome 'history') ('handover-'+[guid]::NewGuid().ToString('N')+'.json')
 $status=@{old_release=$oldId;new_release=$ReleaseId;state='PREFLIGHT_OK';updated_utc=[DateTime]::UtcNow.ToString('o')}
 Write-GuardJson $journal $status
 $switched=$false
 try {
   if($stale.Count){
     # Owner-authorized reconciliation: never delete a receipt for a live PID
     # or occupied port. Stop only an exact relay owned by its signed record.
     $cfg=$old.config
     $env:MELLOW_GUARD_HOME=$GuardHome
     $env:MELLOW_GUARD_AUTH_FILE=[string]$cfg.auth_file
     $env:MELLOW_GUARD_HUB_ROOT=[string]$cfg.hub_root
     $env:MELLOW_GUARD_HUB_SOURCE=[string]$cfg.hub_source
     $env:MELLOW_GUARD_STAGING_ROOT=[string]$cfg.staging_root
     Set-GuardRepairEnvironment -Config $cfg
     Set-GuardRelayEnvironment -Config $cfg
     Push-Location $old.path
     try {$relayRaw=@(& (Join-Path $old.path 'venv\Scripts\python.exe') -m mellow_guard.relay stop)}
     finally {Pop-Location}
     $relayState=($relayRaw -join [Environment]::NewLine)|ConvertFrom-Json
     if([string]$relayState.state -notin @('stopped','disabled') -or $relayState.owned -eq $true){
       throw 'Old relay stop was not verified'
     }
     foreach($receipt in $stale){
       $owned=Get-Content -LiteralPath $receipt -Raw -Encoding UTF8|ConvertFrom-Json
       if(Get-Process -Id ([int]$owned.pid) -ErrorAction SilentlyContinue){throw 'Stale PID became active'}
       if(Get-NetTCPConnection -LocalPort ([int]$owned.port) -State Listen -ErrorAction SilentlyContinue){
         throw 'Stale port became occupied'
       }
       Remove-Item -LiteralPath $receipt -Force
     }
     $status.state='STALE_RECEIPTS_RECONCILED';Write-GuardJson $journal $status
   }
   if(Test-Path -LiteralPath $guardReceipt){
     try {
       & (Join-Path $old.path 'scripts\stop.ps1') -GuardHome $GuardHome | Out-Null
     } catch {
       # The old stop script may have stopped its relay before failing. A
       # second official stop is allowed only after the old relay reports a
       # verified stopped state and both old process receipts remain.
       $oldStopError=$_.Exception.Message
       $cfg=$old.config
       $env:MELLOW_GUARD_HOME=$GuardHome
       $env:MELLOW_GUARD_AUTH_FILE=[string]$cfg.auth_file
       $env:MELLOW_GUARD_HUB_ROOT=[string]$cfg.hub_root
       $env:MELLOW_GUARD_HUB_SOURCE=[string]$cfg.hub_source
       $env:MELLOW_GUARD_STAGING_ROOT=[string]$cfg.staging_root
       Set-GuardRepairEnvironment -Config $cfg
       Set-GuardRelayEnvironment -Config $cfg
       Push-Location $old.path
       try {$relayRaw=@(& (Join-Path $old.path 'venv\Scripts\python.exe') -m mellow_guard.relay status)}
       finally {Pop-Location}
       $relayState=($relayRaw -join [Environment]::NewLine)|ConvertFrom-Json
       if([string]$relayState.state -cne 'stopped' -or
          -not (Test-Path -LiteralPath $guardReceipt) -or
          -not (Test-Path -LiteralPath $gatewayReceipt)){
         throw ('Old Guard stop failed; state requires owner review: '+$oldStopError)
       }
       & (Join-Path $old.path 'scripts\stop.ps1') -GuardHome $GuardHome | Out-Null
     }
   }
   if((Test-Path -LiteralPath $guardReceipt) -or (Test-Path -LiteralPath $gatewayReceipt)){
     throw 'Old process receipts remain after stop'
   }
   $status.state='OLD_STOPPED';Write-GuardJson $journal $status
   Write-GuardJson (Join-Path $GuardHome 'current.json') $next
   $switched=$true
   $status.state='NEW_SELECTED';Write-GuardJson $journal $status
   & (Join-Path $newPath 'scripts\start.ps1') -GuardHome $GuardHome | Out-Null
   $deadline=[DateTime]::UtcNow.AddSeconds(45)
   do {
     Start-Sleep -Milliseconds 500
     $ready=$true
     foreach($port in @([int]$next.port,8896)){
       if($port -eq 8896 -and $next.gateway_enabled -ne $true){continue}
       if(-not (Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue)){$ready=$false}
     }
     if($ready){break}
   } while([DateTime]::UtcNow -lt $deadline)
   if(-not $ready){throw 'New Guard listeners did not become healthy'}
   foreach($receipt in @($guardReceipt,$gatewayReceipt)){
     if($receipt -eq $gatewayReceipt -and $next.gateway_enabled -ne $true){continue}
     if(-not (Test-Path -LiteralPath $receipt)){throw 'New Guard process receipt missing'}
     $owned=Get-Content -LiteralPath $receipt -Raw -Encoding UTF8|ConvertFrom-Json
     if([string]$owned.release_id -cne $ReleaseId){throw 'New process receipt release mismatch'}
   }
   $status.state='ACTIVE_VERIFIED';Write-GuardJson $journal $status
   Write-Output ('ACTIVE_VERIFIED Guard release='+$ReleaseId)
 } catch {
   $status.state='RECOVERY_REQUIRED';$status.error=$_.Exception.Message
   Write-GuardJson $journal $status
   if($switched){
     try {
       if(Test-Path -LiteralPath $guardReceipt){
         & (Join-Path $newPath 'scripts\stop.ps1') -GuardHome $GuardHome | Out-Null
       }
       if((Test-Path -LiteralPath $guardReceipt) -or (Test-Path -LiteralPath $gatewayReceipt)){
         throw 'New process receipts remain; keep new pointer for owner recovery'
       }
       Write-GuardJson (Join-Path $GuardHome 'current.json') $old.config
       & (Join-Path $old.path 'scripts\start.ps1') -GuardHome $GuardHome | Out-Null
       $status.state='ROLLED_BACK';Write-GuardJson $journal $status
     } catch {
       $status.rollback_error=$_.Exception.Message;Write-GuardJson $journal $status
     }
   } elseif(-not (Test-Path -LiteralPath $guardReceipt)){
     try {& (Join-Path $old.path 'scripts\start.ps1') -GuardHome $GuardHome | Out-Null}
     catch {$status.rollback_error=$_.Exception.Message;Write-GuardJson $journal $status}
   }
   throw
 }
} finally {$lock.Dispose()}
