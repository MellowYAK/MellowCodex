[CmdletBinding()]
param([Alias('Home')][string]$GuardHome='', [string]$TaskName='Mellow Guard Standalone', [switch]$DryRun)
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'common.ps1')
$GuardHome=Resolve-GuardHome $GuardHome
$release=Read-GuardRelease $GuardHome
$script=Join-Path $release.path 'scripts\start.ps1'
if(-not (Test-Path -LiteralPath $script -PathType Leaf)){throw 'Versioned Guard startup file missing'}
if(Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue){throw 'Existing task must not be replaced'}
if($DryRun){Write-Output ('DRY_RUN separate scheduled task='+$TaskName);return}
$identity=[Security.Principal.WindowsIdentity]::GetCurrent().Name
$action=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File "'+$script+'" -Home "'+$GuardHome+'"') -WorkingDirectory $release.path
$trigger=New-ScheduledTaskTrigger -AtLogOn -User $identity
$principal=New-ScheduledTaskPrincipal -UserId $identity -LogonType Interactive -RunLevel Limited
$settings=New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Principal $principal -Settings $settings|Out-Null
Write-Output ('REGISTERED separate Guard startup task='+$TaskName)
