# Bounded Windows CPU preparation stages

## Compare native cache precision on authored inputs

Compile the [cache control](ggml-cache-precision-smoke.cpp) with C++17,
`GGML_SHARED` and the pinned b13016 `ggml/include` directory. On Windows,
link `ggml.lib` and `ggml-base.lib` and run beside the corresponding CPU
DLLs. Pass the absolute path to the matching CPU backend DLL. The test
compares indexer selections and Flash Attention outputs with F16
references and requires no model files.
[Scope, settings and results](../../reports/2026-12-15-qwen4-cpu-cache-precision-matrix.md)

## Check the compact single-CPU scheduler

Apply the [opt-in patch](llama-b13016-cpu-compact-sched.patch) with
`git apply --unidiff-zero` in a separate b13016 checkout at
`fac2b1567e5ad734819fb2d30287d7e64721255d`. Build an isolated CPU runtime.
Compile the [arithmetic control](ggml-single-cpu-scheduler-smoke.cpp) as C++17
with `ggml/include`, `GGML_SHARED`, `ggml.lib` and `ggml-base.lib` on Windows.
Its only argument is the absolute path to the matching CPU backend DLL.
Run it against stock and against the separate build with
`GGML_LAB_COMPACT_CPU_SCHED` set to `0` and `1`. Expect four successful
graphs in each copy mode and a compact
arena log only when the flag is `1` and single-copy scheduling is active.
[Settings, estimates and validation status](../../reports/2026-12-15-qwen4-compact-cpu-scheduler-preflight.md)

## Check a Prism external draft without allocating its weights

For the separate Prism CPU scheduler comparison, apply the [opt-in patch](prism-b12303-cpu-compact-sched.patch)
with `git apply --unidiff-zero` at `ba8becbe83fc7026ead9775f9f9696b576f64417`.
Build matched stock and candidate `ggml-base` libraries with shared libraries
and dynamic backends enabled. Verify the candidate's exports and run the
arithmetic harness in stock, candidate-off and candidate-on modes before
the dry model probe. [Source proof and follow-up](../../reports/2026-12-15-bonsai-prism-compact-scheduler-preflight.md)

The [Windows symbol verifier](check-ggml-windows-abi.py) checks the rebuilt
library against both the matched build's export table and the shipped DLLs'
required imports. Collect MSVC listings with `link.exe /dump /nologo`.
[Commands and stock compatibility results](../../reports/2026-12-15-bonsai-prism-stock-abi.md)

The pinned Prism stock library passed the same arithmetic probe used by the
Qwen4 experiment after matching the probe's 22 required signatures. Both
scheduler sources passed MSVC `/Zs`. [Prism arithmetic and syntax evidence](../../reports/2026-12-15-bonsai-prism-stock-arithmetic.md)

The linked candidate now matches both archived graph-capacity predictions.
Build the two GGML variants as subdirectories of small CMake parent
projects and link `ggml-base` after compiling each object serially.
[Matched build and measured arena savings](../../reports/2026-12-15-bonsai-prism-compact-scheduler-built.md)

Compile the [Prism reservation harness](prism_model_reservation_smoke.cpp)
against the pinned ba8becbe83fc7026ead9775f9f9696b576f64417 headers on
Windows. Use a closure containing only the matching ggml-base, ggml,
llama and ggml-cpu-x64 DLLs. The executable takes the model file, a
probe mode and the absolute CPU backend DLL path. Use external-context
for the single MTP graph, target-context for the 4K target control,
or paired with a fourth argument naming the external draft. Keep
the bounded Job and capture its output. The harness never decodes.
[Exact DLL hashes, settings and results](../../reports/2026-12-15-bonsai-prism-noalloc-loader.md)

The harness also logs the requested size when the Windows CRT allocator
returns null. Use the allocator-control argument inside the 256 MiB
process and 288 MiB Job used by the dry probe. It requests a 320 MiB
aligned block to verify that the callback records a denied allocation.
[Measured callback and follow-up limits](../../reports/2026-12-15-bonsai-dry-allocator-reservation.md)

## Verify native reasoning budget transitions without weights

Build the [small C++ harness](qwen_reasoning_budget_smoke.cpp) as a
separate executable with `common/reasoning-budget.cpp`, `common/trie.cpp`
and `common/unicode.cpp` from b11838 at `4231b23dc2c46661d01157aac5245bdcf03ce4b1`.
Use the pinned source's `include`, `common`, `ggml/include` and `tests`
include directories, C++17 and the `LLAMA_SHARED` and `GGML_SHARED` defines.
On Windows, link the build's `llama.lib` and `ggml-base.lib` and place the
matching CPU DLL directory on the executable's loader path. Verify all
12 upstream cases, the UTF-8 checks and both added budget cases. The
unrestricted arm uses `INT_MAX` inside the standalone sampler. A server
may omit that sampler for an unrestricted request depending on the other
controls. [Pinned sampler construction](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/common/sampling.cpp#L310-L326)
· [Windows execution receipt](../../reports/2026-12-15-qwen3-q8-model-free-sampler.json)

**11 December · prepare direct Qwen4 cache residency measurements.** The pinned b13016 CPU build has separate attention, sparse-index and recurrent buffers. The opt-in trace records their host address ranges for page queries. The isolated patch applied cleanly and its two reconstructed sources match byte for byte. The 47 stock link inputs and 10 runtime files passed their hash checks. A two-object replacement build waits for the exact Magistral replay to close or defer. The linked DLL, runtime parity and live page measurements are pending. [Trace patch and controls](../../reports/2026-12-11-qwen4-host-arena-trace-preflight.json)

## Sample Windows paging during a known workload

Pass the PID verified by the existing Job's listener receipt. The sampler writes process, Windows memory and optional logical-volume counters to stdout. It checks the process creation time throughout sampling.

```powershell
$listener = Get-Content path/to/listener.json -Raw | ConvertFrom-Json
$modelProcessId = $listener.bound_endpoints[0].OwningProcess
./experiments/cpu-memory/sample_windows_paging.ps1 -TargetProcessId $modelProcessId -Volume E: -SampleCount 9
```

Record the matching prompt phase in the run log. WMI reads the counters in sequence, so sampled fields have small timing offsets. The total process fault rate includes in-memory faults. Windows page reads and E-volume traffic cover all processes. Available RAM already includes standby cache. [Sampler](sample_windows_paging.ps1) · [DeepSeek observation](../../reports/2026-12-11-r1-ts-paging-and-ws45-preflight.json) · [Windows working sets](https://learn.microsoft.com/en-us/windows/win32/memory/working-set)

## CPU cache page residency control

`kv_working_set.py` uses Windows `K32QueryWorkingSetEx` to count resident pages that overlap known buffer ranges. Run `python experiments/cpu-memory/kv_working_set.py` from the repo root to test a 2 MiB allocation in the sampler's own process. The observed counts were 0 pages at allocation, 256 after writing half and 512 after writing all 2 MiB. The same control passes with a duplicated overlapping range included in the query. [Control receipt](../../reports/2026-12-07-windows-kv-page-sampler-control.json) · [Microsoft API reference](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-queryworkingsetex)

For a model trial, pass the already verified process handle and the CPU KV ranges reported by a separately instrumented backend. Compare readiness, cold prompt, exact repeat, middle edit and omitted history. The sampled page total includes any adjacent allocations sharing a boundary page. Native KV allocation, active slot tokens, and full process working set remain separate counters. Keep virtual addresses and raw logs in local evidence. The control has no model measurements.

### First live measurement

The separate CPU build uses pinned source `4231b23dc2c46661d01157aac5245bdcf03ce4b1` with the existing no-prefetch patch and the arena log patch. The opt-in child environment `LLAMA_LAB_KV_RESIDENCY=1` emits a host buffer's base and exact size after `ggml_backend_buffer_clear`. The independent runtime package preserves all other installed binaries. `dumpbin` sees all 283 original exports in the instrumented library, and its PE imports match. Live qualification remains pending. Use the existing CPU runtime as the uninstrumented control. Keep the diagnostic binaries and raw addresses outside production and public artifacts. [Patch](llama-b11838-kv-arena-address.patch) · [Pinned KV allocator](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-kv-cache.cpp#L281-L304) · [Build and linkage receipt](../../reports/2026-12-07-windows-kv-trace-library-build.json)

1. Qualify the instrumentation first with a small installed text model and one 4K slot. Confirm loader identity, exact arena count and bytes, CPU-only placement and a healthy normal server response. Compare the original and instrumented reply, native token counts and effective launch settings.
2. Query only the process already verified by the Windows Job. Sample named arenas when the server first becomes ready, then after distinct 1K and 3K occupied inputs at the same 4K capacity. Repeat an exact prefix, change one marker in the middle, and submit the omission control. Record sampled available RAM, process working set, private commit, allocated arena bytes, occupied and reused native tokens, and resident-page bytes separately.
3. Add a capacity-only arm at 8K with the unchanged 1K request. Run f16 and q8_0 at the same placement and perform the same checks. Prefer separate cold starts, and retain misses against the current RAM admission floor. Do not trim another process's working set to force a result.
4. Publish arena sizes, sampled page counts and hashes, without addresses. Report the ready-to-populated change and the occupancy-to-capacity difference separately. Treat page counts as snapshots. Initialization can touch the entire arena before any prompt, and Windows can evict pages while the model runs. Sampling adds work, so use the uninstrumented run for headline latency comparisons.

The same approach applies to a recurrent or sliding-window runtime only after identifying each separate buffer and checking that its native counters describe that range. Do not combine logical state snapshots, CPU resident pages and GPU allocations into one growth figure.

The first traced Qwen3 0.6B 4K q8_0 arm completes all five original request cases. It measures **60,929 resident pages** before the first request and at every following snapshot, from 10 to 3,072 actual input tokens. The allocation is **249,561,088 bytes**. Logical reuse is **1,023** tokens on repeat, **513** after a middle edit and zero when the earlier prefix is omitted. This observation applies to the measured Windows CPU runtime and memory format. The 4K f16 and larger capacity measurements remain open. [Live trace and scope](../../reports/2026-12-07-qwen3-06b-kv-residency-4096-q8-0-trace-extended.json)

**Harmless validation completed, 3 December2026; no model stage has run.**
It is intended for short tokenizer/metadata and dry-allocation commands before
a separate CPU model qualification.

The original fixed native marker and allocation probes passed. The original
deadline probe (`job-deadline-a` in ignored campaign data) instead returned
`cleanup-required`: the job was empty before the original process handle
signaled. That failed receipt is preserved. The source now waits for both
conditions, without issuing a second termination after successful asynchronous
job termination. It records numeric API errors and includes fake regressions.
The revised source passes17offline contract tests and all four fresh native
probes. See the [sanitized validation report](../../reports/2026-12-03-windows-job-validation.json)
for source hashes, exact ceilings, observations and the preserved failed trial.

| Revised native probe | Observed result | Wall time including cleanup |
| --- | --- | ---: |
| Marker | Fixed marker, exit0, owned cleanup confirmed | 0.109s |
| Allocation | Rejected next4MiB chunk after56MiB in buffers; process peak66,600,960bytes below64MiB ceiling | 0.125s |
| Deadline | Interrupted8second sleep at2seconds; job empty and process handle signaled | 2.000s |
| Child rejection | Fixed child creation rejected, WinError1816; owned cleanup confirmed | 0.094s |

Both limits were queried:64MiB per process and96MiB per job. The allocation
case primarily exercises the lower process ceiling; it does not independently
stress a different aggregate job ceiling. These small fixtures do not qualify
a model, a CPU runtime closure, larger job limits or whole-system stability.

`windows_job.py` is a standard-library module for Windows10/11 x64. Importing
it starts nothing. It has no CLI, service, model downloader, runtime installer,
admission policy or engine integration. Existing hardware/resource guards,
artifact verification and authorization remain the caller's responsibility.

The native child is created suspended and atomically assigned to a new unnamed
job using `PROC_THREAD_ATTRIBUTE_JOB_LIST`. Before resuming, the wrapper checks:

- Explicit process and job committed-memory ceilings read back from Windows.
- Kill-on-job-close, no breakaway permissions and a one-process active limit.
- Original process/thread handles, PID/TID, creation FILETIME, image path and
  membership in that exact job.
- A finite deadline and the caller's optional bounded monitor callback.

Only the fresh log and NUL-input handles are inherited, using an explicit
handle list. The job and native ownership handles are not inherited. No shell
is involved; an absolute `.exe` is supplied as the application name. There are
no retries, process-name kills or reopening of PIDs for termination. Limits
apply at process creation; polling is not a substitute for the commit ceiling.
Nested-parent-job restrictions may be stricter; assignment failure stops the
attempt instead of enabling breakaway. The one-process limit intentionally
rejects tools that need child processes.

## Interface and evidence

`run_bounded(argv, *, cwd, output, limits, timeout_seconds, environment, monitor)`
accepts `Limits(process_bytes, job_bytes)`, an explicit environment mapping and
an absent output directory whose physical parent already exists. Arguments
must name a physical absolute `.exe`. Observable symlinks/junctions in paths
are rejected; this is not a defense against concurrent filesystem mutation.
The caller must serialize preparation and pin the complete runtime closure.

The module creates `process.log`, a flushed `events.jsonl`, and a final fresh
`receipt.json`. The receipt contains queried limits, native start identity,
exit code, cleanup observations, elapsed time and argument/environment hashes.
It omits raw prompt arguments/environment values; the child log can still
contain sensitive output, so campaign evidence belongs under ignored
`local-data/`. An existing output directory is never reused or overwritten.

Statuses are `exited`, `deadline`, `observer-stop`, `failed`, or
`cleanup-required`. A caller must require `exited`, exit code0, confirmed empty
job/exited native handle and no cleanup errors before accepting a preparation
stage. A nonzero exit is **not automatically an OOM or model-quality result**.
The module has no memory-limit notification port and says so in its receipt.
Closing the job is the final kill-on-close backstop; unconfirmed cleanup stays
visible and must stop further stages. Successful asynchronous job termination
must be followed by both job-empty and original-process-signaled observations.
A direct original-handle termination fallback is allowed only when terminating
the job failed; failures retain their operation and numeric error even if the
fallback succeeds.
The adapter constructs `OSError(GetLastError(), operation)`; its native Windows
error number can therefore appear in the receipt's `errno` field while
`winerror` is null. Interpret that number as the captured Win32 error, not as
an established POSIX errno.

The <=600s execution deadline includes setup after creating the fresh directory;
cleanup has a separate15s bound. Win32 setup calls and filesystem operations
are synchronous and cannot be interrupted by this loop. The monitor must itself
use bounded calls; a blocking callback can delay deadline handling. The helper
does not bound log disk usage or all system/kernel/file-cache memory. It does
not restrict filesystem/network access and is not a sandbox for model code.

## Validation before a real candidate

The new `tests/test_windows_job_stage.py` uses only fake native APIs and temporary
text files. It checks limit-query order, suspended membership, identity failure,
pre-resume monitor stops, deadlines, termination fallback, fresh outputs and
receipt privacy. It does not start processes, allocate a stress buffer, call a
model or prove Win32 enforcement. Run it only after the coordinator releases
the current build/inference slot, using the existing project Python:

```powershell
E:\llm\python\Scripts\python.exe -m unittest discover -s tests -p test_windows_job_stage.py -v
```

Verify the actual local interpreter path before using that illustrative command.
Then review the source and perform separately recorded **harmless native** tests:

1. Run an existing verified native Python executable printing one fixed marker;
   confirm exact image/start identity, output and normal owned cleanup.
2. Under a small but sufficient baseline limit, allocate fixed-size chunks only
   up to a bounded modest total; confirm allocation rejection under the job
   ceiling and record peak process/job commit. Do not infer enforcement solely
   from an exception. Avoid globally stressing RAM; use a harmless reviewed
   fixture and current admission floors.
3. Run a sleeping harmless child under a short wall deadline; confirm the
   owned process disappears and the receipt says deadline.
4. Exercise setup/association failure, unexpected monitor exception, child
   creation rejection and parent-job nesting; confirm no unowned process is
   touched and no suspended process survives.
5. Check x64 ctypes structure sizes against the SDK and both inherited handle
   and job-list attributes against actual behavior. A passing fake-API suite
   cannot substitute for these checks.

The four revised harmless native validations above passed. No model load or
controller integration is claimed; the original deadline failure remains
separate evidence.

### Fixed harmless native probes (coordinator only)

`validate_native.py` only invokes the reviewed `probe_child.py` fixtures. It
uses the existing native `sys._base_executable`, avoiding the Windows virtualenv
redirector's extra process. No model, arbitrary command or source is accepted.
Each case uses a64MiB process commit ceiling and96MiB job ceiling, verifies x64
structure sizes and saves independent checks in `validation.json`. The source
and receipt hashes are retained. The allocation fixture attempts at most192MiB
in4MiB chunks, releases its buffers after rejection and reports that observation;
expected observed peak commit must remain within the configured ceilings.

Run from the repository root only after other workload slots are released and
existing host admission checks pass. The parent directory below must exist;
each leaf must be absent. Inspect each receipt and stop on any nonzero result.
Do not paste this as an unattended queue or retry an existing directory.

```powershell
E:\llm\python\Scripts\python.exe experiments\cpu-memory\validate_native.py --case marker --output E:\llm\local-coding-lab\local-data\2026-12-02-expansion\job-marker-a
E:\llm\python\Scripts\python.exe experiments\cpu-memory\validate_native.py --case allocation --output E:\llm\local-coding-lab\local-data\2026-12-02-expansion\job-allocation-a
E:\llm\python\Scripts\python.exe experiments\cpu-memory\validate_native.py --case deadline --output E:\llm\local-coding-lab\local-data\2026-12-02-expansion\job-deadline-a
E:\llm\python\Scripts\python.exe experiments\cpu-memory\validate_native.py --case child-rejection --output E:\llm\local-coding-lab\local-data\2026-12-02-expansion\job-child-rejection-a
```

Normal cases have a10second cap; the deadline fixture sleeps8seconds under
a2second cap and must record its sleep-entry marker before owned termination.
Child rejection remains a scoped observation because a stronger parent job or
system policy could also reject creation. These checks do not enumerate every
inherited handle or qualify a future model/runtime. Native failures and actual
validation results must be documented before enabling CPU preparation stages.

## Primary API references

- [Committed-memory and peak-accounting fields](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information).
- [Job memory, active-process and kill-on-close flags](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_limit_information).
- [Atomic job-list and explicit inherited-handle attributes](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-updateprocthreadattribute).
- [CreateProcessW application, command line and handle semantics](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessw).
- [Job association and nested-job restrictions](https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-assignprocesstojobobject).
- [ResumeThread suspend-count return contract](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-resumethread).
