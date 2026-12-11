<#
.SYNOPSIS
Read process and Windows paging counters, and optionally a logical volume.
.DESCRIPTION
Pass the PID of a process you have already identified. The script checks its
creation time throughout the samples and writes a JSON receipt to stdout.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateRange(1, 2147483647)]
    [int]$TargetProcessId,

    [ValidateRange(1, 30)]
    [int]$SampleCount = 9,

    [ValidateRange(1, 10)]
    [int]$IntervalSeconds = 2,

    [ValidatePattern('^[A-Za-z]:$')]
    [string]$Volume
)

$ErrorActionPreference = 'Stop'
$target = Get-Process -Id $TargetProcessId
$creationFiletime = $target.StartTime.ToFileTimeUtc()
$clock = [System.Diagnostics.Stopwatch]::StartNew()

function Confirm-ProcessIdentity {
    param([int]$ExpectedId, [long]$ExpectedCreationFiletime)

    $current = Get-Process -Id $ExpectedId
    if ($current.StartTime.ToFileTimeUtc() -ne $ExpectedCreationFiletime) {
        throw 'Process creation time changed during sampling.'
    }
}

$samples = for ($sequence = 0; $sequence -lt $SampleCount; $sequence++) {
    Confirm-ProcessIdentity $TargetProcessId $creationFiletime
    $proc = Get-CimInstance Win32_PerfFormattedData_PerfProc_Process -Filter "IDProcess=$TargetProcessId"
    $memory = Get-CimInstance Win32_PerfFormattedData_PerfOS_Memory
    if (-not $proc -or -not $memory) {
        throw 'The process or memory counter set is unavailable.'
    }

    $sample = [ordered]@{
        timestamp_utc = [DateTime]::UtcNow.ToString('o')
        elapsed_seconds = $clock.Elapsed.TotalSeconds
        process_faults_per_second = [long]$proc.PageFaultsPersec
        process_working_set_bytes = [long]$proc.WorkingSet
        process_private_resident_bytes = [long]$proc.WorkingSetPrivate
        process_accounted_io_read_bytes_per_second = [long]$proc.IOReadBytesPersec
        windows_available_bytes = [long]$memory.AvailableBytes
        windows_standby_bytes = (
            [long]$memory.StandbyCacheReserveBytes +
            [long]$memory.StandbyCacheNormalPriorityBytes +
            [long]$memory.StandbyCacheCoreBytes
        )
        windows_transition_faults_per_second = [long]$memory.TransitionFaultsPersec
        windows_page_reads_per_second = [long]$memory.PageReadsPersec
        windows_pages_input_per_second = [long]$memory.PagesInputPersec
    }

    if ($Volume) {
        $disk = Get-CimInstance Win32_PerfFormattedData_PerfDisk_LogicalDisk -Filter "Name='$Volume'"
        if (-not $disk) {
            throw "The logical disk counter set is unavailable for $Volume."
        }
        $sample['volume_read_bytes_per_second'] = [long]$disk.DiskReadBytesPersec
        $sample['volume_reads_per_second'] = [long]$disk.DiskReadsPersec
        $sample['volume_write_bytes_per_second'] = [long]$disk.DiskWriteBytesPersec
    }

    Confirm-ProcessIdentity $TargetProcessId $creationFiletime
    [PSCustomObject]$sample

    if ($sequence -lt $SampleCount - 1) {
        Start-Sleep -Seconds $IntervalSeconds
    }
}

[ordered]@{
    process_id = $TargetProcessId
    creation_filetime_utc = $creationFiletime
    process_name = $target.ProcessName
    volume = $Volume
    requested_interval_seconds = $IntervalSeconds
    elapsed_seconds = $clock.Elapsed.TotalSeconds
    samples = @($samples)
} | ConvertTo-Json -Depth 6
