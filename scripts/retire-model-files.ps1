param(
    [Parameter(Mandatory = $true)][string]$Plan,
    [Parameter(Mandatory = $true)][string]$Receipt,
    [string]$AllowedRoot = 'E:\llm\models',
    [switch]$Apply
)

# Retire only enumerated, identity-checked weights after their reports exist.
# There is no recursive deletion, process termination or implicit directory scan.
$ErrorActionPreference = 'Stop'
$LabRoot = Split-Path -Parent $PSScriptRoot
$PlanPath = (Resolve-Path -LiteralPath $Plan).Path
$ReceiptPath = [IO.Path]::GetFullPath($Receipt)
if (Test-Path -LiteralPath $ReceiptPath) { throw 'Preserve existing receipt; choose a fresh path.' }
if ([IO.Path]::GetPathRoot($ReceiptPath) -ne 'E:\') { throw 'Receipt must be on E:.' }
$RootPath = (Resolve-Path -LiteralPath $AllowedRoot).Path.TrimEnd('\')
if ([IO.Path]::GetPathRoot($RootPath) -ne 'E:\') { throw 'Artifact root must be on physical E:.' }
$RetirePlan = Get-Content -LiteralPath $PlanPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($RetirePlan.schema_version -ne 1 -or @($RetirePlan.items).Count -eq 0) { throw 'Invalid or empty retirement plan.' }

function Assert-NoEngine {
    # A live daemon is allowed only if its loaded-model inventory is empty.
    $Engines = @(Get-CimInstance Win32_Process | Where-Object {
        $_.Name -match '^(llama-server|strata|strata-q36)\.exe$'
    })
    if ($Engines.Count) { throw 'Inference engine present; do not retire its weights.' }
    $Ollama = @(Get-Process -Name ollama -ErrorAction SilentlyContinue)
    if ($Ollama.Count) {
        $Inventory = Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/ps' -TimeoutSec 5
        if ($null -eq $Inventory.models -or @($Inventory.models).Count) {
            throw 'Ollama inventory is unknown or contains a loaded model.'
        }
    }
}

function Save-Receipt {
    # Checkpoint after each exact file; restart never silently reapplies the plan.
    $Json = $State | ConvertTo-Json -Depth 12
    $TemporaryReceipt = $ReceiptPath + '.' + [Guid]::NewGuid().ToString('N') + '.tmp'
    [IO.File]::WriteAllText($TemporaryReceipt, $Json, [Text.UTF8Encoding]::new($false))
    [IO.File]::Replace($TemporaryReceipt, $ReceiptPath, [NullString]::Value)
}

Assert-NoEngine
$Paths = @{}
$Checked = @()
foreach ($Item in $RetirePlan.items) {
    $ExactPath = (Resolve-Path -LiteralPath $Item.path).Path
    if (-not $ExactPath.StartsWith($RootPath + '\', [StringComparison]::OrdinalIgnoreCase)) {
        throw "Path escapes the allowed root: $ExactPath"
    }
    if ($Paths.ContainsKey($ExactPath.ToLowerInvariant())) { throw 'Duplicate retirement path.' }
    $Paths[$ExactPath.ToLowerInvariant()] = $true
    $Node = Get-Item -LiteralPath $ExactPath
    if ($Node.PSIsContainer -or $Node.Length -ne $Item.bytes) { throw 'Wrong artifact type or size.' }
    $Parent = $Node
    while ($null -ne $Parent) {
        if ($Parent.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Reparse path rejected.' }
        $Parent = if ($Parent -is [IO.FileInfo]) { $Parent.Directory } else { $Parent.Parent }
    }
    if ([string]::IsNullOrWhiteSpace($Item.reason) -or [string]::IsNullOrWhiteSpace($Item.revision)) {
        throw 'Reason and reproducible revision are required.'
    }
    $ReportPath = [IO.Path]::GetFullPath((Join-Path $LabRoot $Item.report))
    if (-not $ReportPath.StartsWith($LabRoot + '\', [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Report must be in this lab.'
    }
    if ((Get-FileHash -LiteralPath $ReportPath -Algorithm SHA256).Hash.ToLowerInvariant() -ne $Item.report_sha256) {
        throw 'Report changed or is missing.'
    }
    Write-Output "Verifying $($Item.id) ($($Item.bytes) bytes)"
    $Digest = (Get-FileHash -LiteralPath $ExactPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($Digest -ne $Item.sha256) { throw "Artifact hash mismatch: $($Item.id)" }
    $Checked += [ordered]@{
        id = $Item.id; path = $ExactPath; bytes = $Item.bytes; sha256 = $Digest
        repo = $Item.repo; revision = $Item.revision; filename = $Item.filename
        report = $Item.report; report_sha256 = $Item.report_sha256
        reason = $Item.reason; verified_utc = [DateTime]::UtcNow.ToString('o'); deleted = $false
        last_write_utc = $Node.LastWriteTimeUtc.ToString('o')
    }
}
$State = [ordered]@{
    schema_version = 1; started_utc = [DateTime]::UtcNow.ToString('o')
    status = 'verified-dry-run'; apply = [bool]$Apply
    authorization = $RetirePlan.owner_authorization
    plan_sha256 = (Get-FileHash -LiteralPath $PlanPath -Algorithm SHA256).Hash.ToLowerInvariant()
    free_bytes_before = (Get-PSDrive -Name E).Free; items = $Checked
}
$ReceiptReservation = [IO.File]::Open($ReceiptPath, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
$ReceiptReservation.Dispose()
Save-Receipt
if ($Apply) {
    Assert-NoEngine
    $State.status = 'retiring'
    Save-Receipt
    foreach ($Item in $Checked) {
        Assert-NoEngine
        $DeletePath = (Resolve-Path -LiteralPath $Item.path).Path
        if ($DeletePath -ne $Item.path -or -not $DeletePath.StartsWith($RootPath + '\', [StringComparison]::OrdinalIgnoreCase)) {
            throw 'Resolved artifact path changed after verification.'
        }
        $DeleteNode = Get-Item -LiteralPath $DeletePath
        if ($DeleteNode.PSIsContainer -or $DeleteNode.Length -ne $Item.bytes -or
            $DeleteNode.LastWriteTimeUtc.ToString('o') -ne $Item.last_write_utc) { throw 'File changed after verification.' }
        $DeleteParent = $DeleteNode
        while ($null -ne $DeleteParent) {
            if ($DeleteParent.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Reparse path appeared after verification.' }
            $DeleteParent = if ($DeleteParent -is [IO.FileInfo]) { $DeleteParent.Directory } else { $DeleteParent.Parent }
        }
        Remove-Item -LiteralPath $Item.path
        if (Test-Path -LiteralPath $Item.path) { throw 'Exact file still exists after deletion.' }
        $Item.deleted = $true
        Save-Receipt
    }
    $State.status = 'retired'
}
$State.finished_utc = [DateTime]::UtcNow.ToString('o')
$State.free_bytes_after = (Get-PSDrive -Name E).Free
Save-Receipt
Write-Output ($State | ConvertTo-Json -Depth 12)
