[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$OutputDirectory)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$OutputDirectory=[IO.Path]::GetFullPath($OutputDirectory)
$out=Join-Path $OutputDirectory 'MellowOwnerBroker-unsigned-native-source.zip'
if((Test-Path -LiteralPath $out) -or (Test-Path -LiteralPath ($out+'.sha256'))){throw 'Broker bundle already exists; refusing overwrite'}
$stage=Join-Path $env:TEMP ('MC-Broker-build-'+[guid]::NewGuid().ToString('N'))
$src=Join-Path $stage 'src'
$package=Join-Path $stage 'package'
[IO.Directory]::CreateDirectory($src)|Out-Null
[IO.Directory]::CreateDirectory((Join-Path $package 'bin'))|Out-Null
try{
 foreach($name in @('OwnerBroker.cs','QRCoder.dll','QRCoder-LICENSE.txt','build.ps1','client.manifest','owner.manifest')){
  Copy-Item -LiteralPath (Join-Path $PSScriptRoot $name) -Destination (Join-Path $src $name)
 }
 & (Join-Path $src 'build.ps1') | Out-Host
 $files=@(foreach($name in @('MellowOwnerService.exe','MellowOwnerClient.exe','MellowOwnerControl.exe')){
  $from=Join-Path $src ('bin\'+$name)
  $to=Join-Path $package ('bin\'+$name)
  Copy-Item -LiteralPath $from -Destination $to
  @{path=('bin/'+$name);sha256=(Get-FileHash -LiteralPath $to -Algorithm SHA256).Hash.ToLowerInvariant();size=(Get-Item -LiteralPath $to).Length}
 })
 $manifest=@{schema=1;product='MellowOwnerBroker';protocol=1;service='MellowOwnerBroker';run_as='LocalSystem';signed=$false;files=$files;created_at=[DateTime]::UtcNow.ToString('o');owner_sid_policy='FRESH_ON_TARGET';source_kind='local-source-build';verified_clean_pc='NOT_TESTED'}
 [IO.File]::WriteAllText((Join-Path $package 'bundle-manifest.json'),($manifest|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
 [IO.Directory]::CreateDirectory($OutputDirectory)|Out-Null
 Compress-Archive -Path (Join-Path $package '*') -DestinationPath $out -CompressionLevel Optimal
 [IO.File]::WriteAllText(($out+'.sha256'),(Get-FileHash -LiteralPath $out -Algorithm SHA256).Hash.ToLowerInvariant(),[Text.Encoding]::ASCII)
 Write-Warning 'Locally compiled unsigned broker. Owner approval and existing protected installer checks are still required.'
 Write-Output $out
}finally{Remove-Item -LiteralPath $stage -Recurse -Force -ErrorAction SilentlyContinue}
