$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$csc='C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe'
$bin=Join-Path $root 'bin'
New-Item -ItemType Directory -Path $bin -Force | Out-Null
$refs='/r:System.ServiceProcess.dll','/r:System.Windows.Forms.dll','/r:System.Drawing.dll','/r:System.Web.Extensions.dll','/r:System.Core.dll'
foreach($name in @('MellowOwnerService','MellowOwnerClient','MellowOwnerControl')){
 $manifest=if($name -eq 'MellowOwnerControl'){'owner.manifest'}else{'client.manifest'}
 $target=if($name -eq 'MellowOwnerControl'){'winexe'}else{'exe'}
 $resource=@()
 if($name -eq 'MellowOwnerControl'){$resource=@('/resource:'+(Join-Path $root 'QRCoder.dll')+',MellowOwner.QRCoder.dll')}
 & $csc /nologo /optimize+ /platform:x64 ("/target:"+$target) ("/out:"+(Join-Path $bin ($name+'.exe'))) ("/win32manifest:"+(Join-Path $root $manifest)) $refs $resource (Join-Path $root 'OwnerBroker.cs')
 if($LASTEXITCODE -ne 0){throw ('Compile failed: '+$name)}
}
$hashes=[ordered]@{}
Get-ChildItem -LiteralPath $bin -Filter '*.exe' | ForEach-Object {$hashes[$_.Name]=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
$hashes | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $root 'package-sha256.json') -Encoding UTF8
@{stage='compiled_only';installed=$false;owner_auth_live_verified=$false;service_started=$false;compiled_at=[DateTime]::UtcNow.ToString('o');files=$hashes} | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $root 'BUILD-RECEIPT.json') -Encoding UTF8
Get-Content -LiteralPath (Join-Path $root 'BUILD-RECEIPT.json') -Raw
