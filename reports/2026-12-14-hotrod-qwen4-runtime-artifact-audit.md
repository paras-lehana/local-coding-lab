# HotRod Qwen4 runtime and pack integrity on Windows

All **12 files** in the executable, local CUDA library, converted pack
and first GGUF shard audit matched their recorded SHA-256. The total was
**1,030,304,503 bytes**, with **2,295 bytes** read through buffered
handles for the final partial sectors. The check read the installed files
in place. It loaded no model or CUDA context.
[Sealed file-by-file measurements](2026-12-14-hotrod-qwen4-runtime-artifact-audit.json)

| Check | Result |
|---|---|
| HotRod executable and CUDA kernel helper | Both match the sealed Windows builds |
| Portable CUDA libraries | All three match their SDK manifest |
| Executable imports | cuBLAS is delay-loaded, and its normal dependency is the pinned cuBLASLt |
| Direct pack | All six output files match, including the 388,726,784-byte dense file |
| Hardlinked pack files | Both aliases still refer to the original Qwen4 shard file records |
| Model weights | All three current file sizes match. Shard one has a fresh full SHA-256. |
| Tokenizer and frozen input | Five tokenizer files pinned, and the sealed request and launch plan match |

The [reader](../experiments/strata/windows_uncached_sha256.py) queries
sector requirements on an open file, reads aligned blocks through
`FILE_FLAG_NO_BUFFERING` with a 4 MiB buffer, and uses a second handle
for any trailing partial sector. On the actual volume the logical
sector was **512 bytes** and the selected alignment was **4,096 bytes**.
The short-file controls and the tests spanning a full buffer matched
Python's regular SHA-256. This avoids populating the Windows file cache
with the full model just to validate its bytes. It leaves storage-device
caching and existing OS cache state outside the measurement.
[Microsoft file buffering](https://learn.microsoft.com/en-us/windows/win32/fileio/file-buffering)

The two larger shards retain their original verified acquisitions. A
live observer registered their fresh full-file checks behind the active
LFM3 reservation. The read-only Job needs **3.25 GiB** available RAM and
**12.5 GiB** available commit for admission. It yields to LFM3 and has a
**3 GiB** running RAM floor. These are the settings of the integrity
check. Native LFM3 and HotRod inference still use their own approved
admission sequence. The first HotRod model response remains open.

The two new Windows reader tests passed. In the first bounded discovery
run, **557 individual tests** completed and the existing seeded-ledger
class hit a `MemoryError` during setup. A larger full-suite Job also
ran out of memory. The isolated seeded-ledger class then passed all
**seven** tests in a larger guarded Job. This covers **564** individual
tests across two runs on the same code. All three PowerShell scripts
parsed successfully.
[Test and recovery receipts](2026-12-14-hotrod-artifact-audit-offline-tests.json)

The read-only follow-up subsequently verified the third shard and
closed during the larger second shard. The revised observer retains
both completed checks and queues only the last unread shard.
[Shard follow-up and KV budget](2026-12-14-hotrod-qwen4-readiness-and-kv-budget.md)
