Set-StrictMode -Version Latest
function Resolve-GuardHome([string]$Requested) {
    if($Requested){return [IO.Path]::GetFullPath($Requested)}
    if($env:MELLOW_GUARD_HOME){return [IO.Path]::GetFullPath($env:MELLOW_GUARD_HOME)}
    if(-not $env:ProgramData){throw 'ProgramData is missing; supply -Home'}
    return [IO.Path]::GetFullPath((Join-Path $env:ProgramData 'MellowGuard'))
}
function Assert-Loopback([string]$Bind,[int]$Port){
    if($Bind -ne '127.0.0.1'){throw 'Guard binding must be 127.0.0.1'}
    if($Port -lt 1 -or $Port -gt 65535){throw 'Invalid port'}
}
function Assert-OutOfHub([string]$GuardHome,[string]$HubSource){
    $h=[IO.Path]::GetFullPath($GuardHome).TrimEnd('\')
    $s=[IO.Path]::GetFullPath($HubSource).TrimEnd('\')
    if($h.Equals($s,[StringComparison]::OrdinalIgnoreCase) -or
       $h.StartsWith(($s+'\'),[StringComparison]::OrdinalIgnoreCase) -or
       $s.StartsWith(($h+'\'),[StringComparison]::OrdinalIgnoreCase)){
       throw 'Guard paths must not overlap Hub source'
    }
}
function Get-Sha([string]$File){
    return (Get-FileHash -LiteralPath $File -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Write-GuardJson([string]$Path,[object]$Object){
    $parent=Split-Path -Parent $Path
    [IO.Directory]::CreateDirectory($parent)|Out-Null
    $tmp=$Path+'.'+[guid]::NewGuid().ToString('N')+'.tmp'
    [IO.File]::WriteAllText($tmp,(ConvertTo-Json -InputObject $Object -Depth 20),(New-Object System.Text.UTF8Encoding($false)))
    if(Test-Path -LiteralPath $Path){
        [IO.File]::Replace($tmp,$Path,($Path+'.backup'))
    }else{[IO.File]::Move($tmp,$Path)}
}
function Read-GuardRelease([string]$GuardHome){
    $ptr=Join-Path $GuardHome 'current.json'
    if(-not (Test-Path -LiteralPath $ptr -PathType Leaf)){throw 'No installed Guard pointer'}
    $current=Get-Content -LiteralPath $ptr -Raw -Encoding UTF8|ConvertFrom-Json
    if([string]$current.release_id -notmatch '^0\.[0-9]+\.[0-9]+-[a-f0-9]{16}$'){throw 'Invalid release ID'}
    $path=Join-Path (Join-Path $GuardHome 'releases') ([string]$current.release_id)
    if(-not (Test-Path -LiteralPath $path -PathType Container)){throw 'Guard release missing'}
    $mf=Join-Path $path 'source-manifest.json'
    $manifest=Get-Content -LiteralPath $mf -Raw -Encoding UTF8|ConvertFrom-Json
    if($manifest.release_id -cne $current.release_id){throw 'Release identity mismatch'}
    foreach($item in @($manifest.files.PSObject.Properties)){
        if($item.Name -notmatch '^(mellow_guard|scripts)/[a-zA-Z0-9_./-]+$' -and $item.Name -notin @('VERSION','pyproject.toml','requirements.lock.txt')){throw 'Unapproved Guard release path'}
        $parts=$item.Name.Split('/')
        if($parts -contains '..' -or $parts -contains '.'){throw 'Unsafe release member'}
        $file=Join-Path $path ($item.Name.Replace('/','\'))
        if(-not (Test-Path -LiteralPath $file -PathType Leaf)){throw 'Missing Guard file'}
        if(((Get-Item -LiteralPath $file -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'Linked release file'}
        if((Get-Sha $file) -cne [string]$item.Value){throw 'Guard package hash mismatch'}
    }
    foreach($category in @('mellow_guard','scripts')){
        $directory=Join-Path $path $category
        foreach($member in @(Get-ChildItem -LiteralPath $directory -Recurse -Force)){
            if(($member.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'Linked release path'}
            if($member.PSIsContainer){continue}
            if($member.FullName -match '__pycache__|\.pyc$'){continue}
            $relative=$member.FullName.Substring($path.TrimEnd('\').Length+1).Replace('\','/')
            if(-not $manifest.files.PSObject.Properties[$relative]){throw 'Unlisted Guard source file'}
        }
    }
    return @{path=$path; config=$current; manifest=$manifest}
}

function Assert-GuardOAuthRedirects([string[]]$Redirects) {
    if(-not $Redirects -or $Redirects.Count -eq 0){throw 'Explicit exact OAuth redirect allowlist required'}
    $seen=New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::Ordinal)
    foreach($redirect in $Redirects){
        if(-not $redirect -or -not $seen.Add($redirect)){throw 'Empty or duplicate OAuth redirect URI'}
        $uri=$null
        if(-not [Uri]::TryCreate($redirect,[UriKind]::Absolute,[ref]$uri)){throw 'OAuth redirect must be an exact absolute URI'}
        if($uri.Scheme -cne 'https' -or $uri.Host -notin @('chatgpt.com','chat.openai.com') -or
            $uri.Port -ne 443 -or $uri.UserInfo -or $uri.Query -or $uri.Fragment -or
            $uri.AbsoluteUri -cne $redirect){
            throw 'OAuth redirect URI not in allowed ChatGPT HTTPS origin form'
        }
    }
}
function Initialize-GuardPrivateState([string]$GuardHome) {
    $state=Join-Path $GuardHome 'state\private'
    if(-not (Test-Path -LiteralPath $state -PathType Container)){
        [IO.Directory]::CreateDirectory($state)|Out-Null
        $acl=New-Object System.Security.AccessControl.DirectorySecurity
        $acl.SetAccessRuleProtection($true,$false)
        $identities=@([Security.Principal.WindowsIdentity]::GetCurrent().User,
                      (New-Object System.Security.Principal.SecurityIdentifier('S-1-5-18')))
        foreach($sid in $identities){
            $rights=[System.Security.AccessControl.FileSystemRights]::FullControl
            $flags=[System.Security.AccessControl.InheritanceFlags]::ContainerInherit -bor [System.Security.AccessControl.InheritanceFlags]::ObjectInherit
            $rule=New-Object System.Security.AccessControl.FileSystemAccessRule($sid,$rights,$flags,[System.Security.AccessControl.PropagationFlags]::None,[System.Security.AccessControl.AccessControlType]::Allow)
            $acl.AddAccessRule($rule)
        }
        (Get-Item -LiteralPath $state).SetAccessControl($acl)
    }
    $item=Get-Item -LiteralPath $state -Force -ErrorAction Stop
    if(($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'Linked Guard private state prohibited'}
    $acl=$item.GetAccessControl()
    if(-not $acl.AreAccessRulesProtected){throw 'Guard private state ACL inheritance not disabled'}
    $userSid=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value
    foreach($rule in $acl.Access){
        if($rule.AccessControlType -eq [Security.AccessControl.AccessControlType]::Allow -and
            $rule.IdentityReference.Translate([Security.Principal.SecurityIdentifier]).Value -notin @($userSid,'S-1-5-18')){
            throw 'Guard private state permits another principal'
        }
    }
    return $state
}

function Assert-GuardRepairPolicy {
    param([string[]]$AllowedPaths,[string[]]$AllowedTestTargets,
          [string]$TestPython,[string]$HubPython,[string]$HubSource)
    if(-not $AllowedPaths -or $AllowedPaths.Count -eq 0){throw 'Explicit nonempty repair path allowlist required'}
    if(-not $AllowedTestTargets -or $AllowedTestTargets.Count -eq 0){throw 'Explicit nonempty test target allowlist required'}
    $pathSeen=New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::Ordinal)
    foreach($path in $AllowedPaths){
        if([string]::IsNullOrWhiteSpace($path) -or -not $pathSeen.Add($path)){
            throw 'Empty or duplicate repair path'
        }
        if($path -cin @('hub/**','tests/**')){continue}
        if($path -cnotmatch '^(hub|tests)/[A-Za-z0-9_./-]+$' -or
           $path.StartsWith('hub/guardian/',[StringComparison]::Ordinal) -or
           $path.StartsWith('hub/guard_runtime/',[StringComparison]::Ordinal) -or
           $path -cnotmatch '\.(py|txt|md|json|toml|js|css|html)$' -or
           @($path.Split('/') | Where-Object {$_ -in @('','.','..')}).Count -gt 0){
            throw 'Repair path outside GuardConfig exact scoped allowlist'
        }
    }
    $targetSeen=New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::Ordinal)
    foreach($target in $AllowedTestTargets){
        if([string]::IsNullOrWhiteSpace($target) -or -not $targetSeen.Add($target) -or
           ($target -cne 'test_*.py' -and $target -cnotmatch '^test_[A-Za-z0-9_]+\.py$')){
            throw 'Test target outside GuardConfig pinned test filename format'
        }
    }
    if([string]::IsNullOrWhiteSpace($TestPython) -or -not [IO.Path]::IsPathRooted($TestPython)){
        throw 'Explicit absolute trusted independent test Python required'
    }
    $python=[IO.Path]::GetFullPath($TestPython)
    if(-not (Test-Path -LiteralPath $python -PathType Leaf)){throw 'Independent test Python missing'}
    if(((Get-Item -LiteralPath $python -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){
        throw 'Linked independent test interpreter forbidden'
    }
    if($python.Equals([IO.Path]::GetFullPath($HubPython),[StringComparison]::OrdinalIgnoreCase)){
        throw 'Independent test interpreter cannot be Hub Python'
    }
    $replaceable=[IO.Path]::GetFullPath($HubSource).TrimEnd('\')
    if($python.StartsWith(($replaceable+'\'),[StringComparison]::OrdinalIgnoreCase)){
        throw 'Independent test Python cannot live in replaceable Hub source'
    }
}
function Set-GuardRepairEnvironment {
    param($Config)
    $paths=@($Config.allowed_paths)
    $targets=@($Config.allowed_test_targets)
    $testPython=[string]$Config.test_python
    Assert-GuardRepairPolicy -AllowedPaths $paths -AllowedTestTargets $targets -TestPython $testPython -HubPython ([string]$Config.hub_python) -HubSource ([string]$Config.hub_source)
    if(-not $testPython.Equals([string]$Config.trusted_base_python,[StringComparison]::OrdinalIgnoreCase)){
        throw 'Configured test Python differs from installer-selected trusted Python'
    }
    $env:MELLOW_GUARD_ALLOWED_PATHS=$paths -join ';'
    $env:MELLOW_GUARD_ALLOWED_TEST_TARGETS=$targets -join ';'
    $env:MELLOW_GUARD_TEST_PYTHON=$testPython
}

function Assert-GuardRelayPolicy {
    param([object]$Relay,[string]$HubSource)
    if($null -eq $Relay -or $Relay.enabled -ne $true){throw 'Explicit installed enabled relay configuration required'}
    foreach($property in @('ssh','identity_file','known_hosts')){
        $value=[string]$Relay.$property
        if([string]::IsNullOrWhiteSpace($value) -or -not [IO.Path]::IsPathRooted($value)){
            throw 'Relay requires absolute SSH/identity/known-hosts files'
        }
        $full=[IO.Path]::GetFullPath($value)
        if(-not (Test-Path -LiteralPath $full -PathType Leaf) -or
           ((Get-Item -LiteralPath $full -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0){
            throw 'Missing or linked installed relay file'
        }
        $hub=[IO.Path]::GetFullPath($HubSource).TrimEnd('\')
        if($full.StartsWith(($hub+'\'),[StringComparison]::OrdinalIgnoreCase)){
            throw 'Relay trust files must remain outside replaceable Hub source'
        }
    }
    if([string]$Relay.user -cnotmatch '^[A-Za-z_][A-Za-z0-9_-]{0,62}$' -or
       [string]$Relay.host -cnotmatch '^[A-Za-z0-9][A-Za-z0-9.-]{0,252}$' -or
       ([string]$Relay.host).Contains('..')){
        throw 'Unsafe relay user or host operand'
    }
    if([int]$Relay.remote_port -ne 18897 -or [int]$Relay.local_port -ne 8896 -or
       [int]$Relay.max_restarts -lt 0 -or [int]$Relay.max_restarts -gt 3){
        throw 'Relay installed port/restart policy outside pinned contract'
    }
}
function Set-GuardRelayEnvironment {
    param($Config)
    $names=@('MELLOW_GUARD_RELAY_SSH','MELLOW_GUARD_RELAY_IDENTITY_FILE',
             'MELLOW_GUARD_RELAY_KNOWN_HOSTS','MELLOW_GUARD_RELAY_USER',
             'MELLOW_GUARD_RELAY_HOST','MELLOW_GUARD_RELAY_REMOTE_PORT',
             'MELLOW_GUARD_RELAY_LOCAL_PORT','MELLOW_GUARD_RELAY_MAX_RESTARTS')
    foreach($name in $names){Remove-Item ('Env:'+$name) -ErrorAction SilentlyContinue}
    $env:MELLOW_GUARD_RELAY_ENABLED='false'
    if($null -eq $Config.relay -or $Config.relay.enabled -ne $true){return}
    Assert-GuardRelayPolicy -Relay $Config.relay -HubSource ([string]$Config.hub_source)
    if($Config.gateway_enabled -ne $true -or $Config.oauth.enabled -ne $true){
        throw 'Relay requires separately enabled gateway and OAuth'
    }
    $env:MELLOW_GUARD_RELAY_SSH=[string]$Config.relay.ssh
    $env:MELLOW_GUARD_RELAY_IDENTITY_FILE=[string]$Config.relay.identity_file
    $env:MELLOW_GUARD_RELAY_KNOWN_HOSTS=[string]$Config.relay.known_hosts
    $env:MELLOW_GUARD_RELAY_USER=[string]$Config.relay.user
    $env:MELLOW_GUARD_RELAY_HOST=[string]$Config.relay.host
    $env:MELLOW_GUARD_RELAY_REMOTE_PORT=[string]$Config.relay.remote_port
    $env:MELLOW_GUARD_RELAY_LOCAL_PORT=[string]$Config.relay.local_port
    $env:MELLOW_GUARD_RELAY_MAX_RESTARTS=[string]$Config.relay.max_restarts
    $env:MELLOW_GUARD_RELAY_ENABLED='true'
}
