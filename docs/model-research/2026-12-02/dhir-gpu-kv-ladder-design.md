# Dhir GPU placement and native-context experiment design

Prepared 2 December 2026; execution status updated3December. GPU16K profiles remain
**planned, unrun experiments**. The pinned CUDA build is now installed; Q4 GPU4K
greeting, Indic and common-code collection completed with normal stops. Q8 GPU4K
greeting hit the unchanged commit floor. That resource interruption is not a
quality score or hardware-error diagnosis. CPU4K/f16 and CPU16K/q8 Q4 ladders have
[reviewed results](../../tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md).
They confirm448MiB and952MiB CPU KV allocation respectively, with source/citation
defects and a12Kcold prefill timeout. Those CPU measurements do not establish
GPU16K fit, GPU16K KV placement or editor usability. The coordinator owns every engine launch;
preparation never starts a queue. The existing [measured CPU Indic
report](dhir-measured.md) remains a separate short-prompt diagnostic.

## Source review and memory calculation

Inspected publisher checkout `E:/llm/build/dhir-4e70a3aa6f6f`, pinned to
`4e70a3aa6f6f3511aff4985b4e45c1f88929651c`, and the saved Q4 GGUF header
`local-data/2026-12-02-expansion/dhir-q4-header.json`. The header declares
28 blocks, 8 KV heads, key/value head dimensions128, native context16384.
`src/models/dhir.cpp` builds ordinary GQA attention for each block, with tied
input/output embedding weights; this is the 2B dense graph, not the 5B MoE.

For one sequence and uniform ordinary K/V storage:

`f16 bytes/token = 28 × 8 × 128 × 2(K,V) × 2(bytes) = 114688`.

`ggml/src/ggml-common.h` defines q8_0 blocks as32 int8 values plus one fp16 scale:
34 bytes per32 values. Thus K+V q8_0 is60928bytes/token, **53.125%** of f16,
before allocator/alignment overhead. It is not exactly half.

| Configured capacity | f16 K+V payload | q8_0 K+V payload |
|---|---:|---:|
| 4096 | 469,762,048B =448MiB | 249,561,088B =238MiB |
| 16384 | 1,879,048,192B =1792MiB | 998,244,352B =952MiB |

`src/llama-kv-cache.cpp` creates K/V tensors sized to `kv_size` and allocates
their buffers during initialization. Therefore the expected behavior here is
largely preallocated capacity with changing occupied tokens, rather than one
new VRAM allocation for every chat token. Measure both. Do not relabel the
theoretical values above as observed allocations.

When KV offload is enabled, that code chooses each block's model device.
`src/llama-model.cpp` assigns all28 blocks plus the output layer to CUDA at
`--gpu-layers 29`; the input embedding remains on CPU by design. This satisfies
the owner's30-layer ceiling. No tensor overrides or expert routing apply to
this dense model. Do not add `--no-kv-offload` to these GPU-KV arms.

There is a source logging inconsistency: the repeating-layer summary computes
`min(n_gpu_layers,n_layer_all)` then subtracts one for output. It can print27
repeating layers even when the actual device-assignment loop covers28 and the
final summary says29/29. Verify assignment and buffer/device evidence together.
Do not change runtime source to repair a display line during these comparisons.

## Why the new profiles use verbosity4

The pinned `common/log.cpp` maps core `GGML_LOG_LEVEL_INFO` messages to TRACE4.
The existing CPU trial used verbosity3, which hid loader/KV allocation messages.
All new profiles add only `--verbosity 4` as instrumentation alongside their
declared placement/context/KV differences. Four new CPU telemetry twins allow
future CPU/GPU comparisons with the same logging level. The original CPU
profiles, gates and historical measurements remain unchanged. A v4 timing is
not silently substituted for an earlier v3 timing.

The source supports `/apply-template`, `/tokenize`, `/slots` and `/metrics`.
`/slots` exposes `n_prompt_tokens`, processed/cache counts and processing state.
The inspected `/metrics` implementation exposes cumulative processed/cached
token counters and maximum observed sequence length; it does **not** expose a
physical KV-used-bytes gauge. Label slot retained-token counts as that proxy,
not as an exact count of allocator cells or bytes. Keep unavailable metrics
explicitly unavailable; do not synthesize them from memory-counter differences.

## Prepared configuration matrix

All rows use one slot, t4/threads-batch4, the existing CPU masks/strictness,
b128/u128, flash attention on, native `<|nothink|>`, T0/top-p1/top-k0/min-p0,
repeat penalty1, cache-ram0, fit off, no context shift, offline and no UI.
There is no verified high/xhigh reasoning control for this checkpoint. Exact
arguments live in the named profiles. The server predict default2048 is not
the per-request cap: greetings use64, Indic/file probes and ladder answers1024.

| Profile stem | Layers | Context / K,V | Load RAM GiB | Load commit GiB | Load free VRAM MiB |
|---|---:|---|---:|---:|---:|
| `dhir-2b-q4-cpu-4096-telemetry` | 0 | 4096/f16 | 5 | 3 | 500 |
| `dhir-2b-q8-cpu-4096-telemetry` | 0 | 4096/f16 | 6 | 3 | 500 |
| `dhir-2b-q4-cpu-16384-telemetry` | 0 | 16384/f16 | 7 | 4.5 | 500 |
| `dhir-2b-q8-cpu-16384-telemetry` | 0 | 16384/f16 | 8 | 4.5 | 500 |
| `dhir-2b-q4-cpu-16384-q8_0` | 0 | 16384/q8_0 | 6.25 | 3.75 | 500 |
| `dhir-2b-q8-cpu-16384-q8_0` | 0 | 16384/q8_0 | 7.25 | 3.75 | 500 |
| `dhir-2b-q4-gpu-4096-f16` | 29 | 4096/f16 | 5 | 3 | 2500 |
| `dhir-2b-q8-gpu-4096-f16` | 29 | 4096/f16 | 6 | 3 | 3500 |
| `dhir-2b-q4-gpu-4096-f16-commit-reviewed` | 29 | 4096/f16 | 5 | 5 | 2500 |
| `dhir-2b-q8-gpu-4096-f16-commit-reviewed` | 29 | 4096/f16 | 6 | 6 | 3500 |
| `dhir-2b-q4-gpu-16384-f16` | 29 | 16384/f16 | 5 | 6.25 | 4400 |
| `dhir-2b-q8-gpu-16384-f16` | 29 | 16384/f16 | 6 | 7.5 | 5400 |
| `dhir-2b-q4-gpu-16384-q8_0` | 29 | 16384/q8_0 | 5 | 5.5 | 3500 |
| `dhir-2b-q8-gpu-16384-q8_0` | 29 | 16384/q8_0 | 6 | 6.5 | 4500 |

Every stop floor remains2.5GiB available RAM,1GiB available commit,400MiB free
VRAM and84C GPU temperature ceiling. Available RAM includes reclaimable standby;
available commit is a separate resource. No owner app closures, clock changes,
pagefile edits or idle-manager interference are part of the comparison.

The Q4 and Q8 files are1,226.50MiB and2,063.53MiB. As a deliberately rough
admission check, subtracting the entire file size, theoretical KV and400MiB
stop reserve from the proposed free-VRAM gates leaves respectively:

| GPU arm | Remaining estimate for context/workspace/driver buffers |
|---|---:|
| Q4 4K/f16 | 425.50MiB |
| Q8 4K/f16 | 588.47MiB |
| Q4 16K/f16 | 981.50MiB |
| Q8 16K/f16 | 1144.47MiB |
| Q4 16K/q8_0 | 921.50MiB |
| Q8 16K/q8_0 | 1084.47MiB |

These are **estimates, not GPU allocations or guarantees**. GGUF metadata,
CPU input embeddings, tied-output duplication, CUDA context, graph workspace,
padding and lazy allocations prevent equating file bytes with VRAM. Read the
first v4 loader allocations before advancing. Raise an admission requirement
with source/measurement evidence if necessary; never lower stop floors to force
an arm through. GPU RAM gates5/6GiB remain provisional; the original commit3GiB
estimate was insufficient and is superseded for future GPU loads below. GPU KV
does not imply zero host commitment. CPU16K gates7/8GiB RAM and4.5GiB commit are
unchanged and must not be replaced by the smaller GPU estimates.

### 3 December GPU commit admission correction

The coordinator's Q4 GPU4K greeting started with5.143578GiB available commit,
bottomed at2.525578GiB, and sampled2.494545GiB peak process private commitment.
Q8 started at4.982933GiB, reached0.9953575GiB and triggered the1GiB stop floor;
its sampled private peak was3.310043GiB. Q8 still had7.1289GiB available RAM
and2171MiB free VRAM at their sampled minima. This demonstrates why RAM/VRAM
alone cannot admit a Windows CUDA run. No new hardware event was reported.

Q8's private peak is **right-censored by the interruption**; it is not a full
load or generation peak. The global commit drops exceed sampled process private
peaks by approximately0.123GiB for Q4 and0.678GiB for Q8. Those residuals include
different-time samples and other processes/driver/system activity; do not assign
them entirely to this model.

The new conservative planning calculation is1GiB unchanged stop floor plus the
observed private peak,1GiB desktop/system margin, the full extra KV payload,
and an additional0.5GiB allowance for Q8's censored peak. Relative to4K/f16,
16K/f16 adds1.3125GiB and16K/q8_0 adds0.4921875GiB. Counting all that GPU KV
as possible additional host commitment is an admission assumption, not a claim
about WDDM accounting or measured resident RAM. Rounded-up gates are in the
table. These margins cannot guarantee admission remains sufficient as apps vary.

Original measured4K profile bytes and receipts stay unchanged. Future4K runs
use the fresh `-commit-reviewed` clones; only admission and descriptive metadata
change. The four16K profiles had no matching ledger references or collected
attempts when their unrun estimates were raised. Every actual run must preserve
its full profile snapshot and original-byte SHA. Exact new authorization
membership is required for the two clones; do not reset the event baseline.
CPU routes retain their independent gates and remain available for useful work
when the higher GPU commitment requirements reject admission.

### Separate CPU quantized-KV pair

The Q4 CPU16K/q8_0 profile now completed1K/4K/8K variants; Q8 remains unrun.
The pinned `ggml/src/ggml-cpu/ops.cpp` generic CPU flash-attention
kernel uses K-type dot-product traits and V-type conversion to float.
`ggml-cpu.c` registers q8_0 quantization and q8_0-by-q8_0 dot products;
`ggml.c` registers q8_0 dequantization. `src/llama-context.cpp` requires flash
attention enabled for quantized V and head dimensions divisible by the cache
block size. The existing FA-on flag and Dhir's128-dimensional heads satisfy
those source checks for the32-value q8_0 block. Only a live load and request
can verify the compiled kernel path.

The declared CPU allocation estimate changes from1792MiB to952MiB, saving
840MiB =0.8203125GiB. These **new q8 profiles** subtract that payload estimate
from the old f16 admission budgets and round upward: RAM7/8 minus0.8203125
becomes6.25/7.25GiB; commit4.5 minus0.8203125 becomes3.75GiB. This is a
source-budgeted distinct configuration, not a relaxed f16 retry. The old f16
gates remain7/8GiB RAM and4.5GiB commit; all stop floors remain unchanged.
Measure actual loader buffers and commitment before the longer ladder. No
quality or speed advantage is presumed. Root must add each exact new profile
to the still-valid authorization allowlist before launch.

## Execution order and controlled comparisons

1. Finish or deliberately stop the coordinator-owned compiler/download jobs.
   Verify no peer engine, empty Ollama inventory, experiment port ownership,
   fresh memory/commit headroom and the reviewed hardware-event baseline.
   Authorize the exact new profile names without resetting the event baseline.
2. Keep Q4/Q8 original-v3 CPU Indic comparison on its existing profiles. Do not
   substitute the v4 telemetry twins halfway through that matched comparison.
3. Run Q4 CPU4K-v4 actual file probe, then Q8 with identical v4 controls.
   These qualify tooling separately from the short Indic questions. Keep source
   delivery mode, question hash and output cap unchanged.
4. After the same-source CUDA build is installed and catalog-pinned, run GPU4K
   Q4, then Q8: inspect health/model/template, actual offload, KV allocation,
   capped plain greetings, Indic and actual file-tool behavior. No CUDA DLL
   substitution from another build. A CPU-only build rejecting GPU flags is an
   infrastructure result, not a GPU model score.
5. Advance each admitted quant to16K/f16 with all other controls fixed. Run
   CPU16K/f16 telemetry twins when their independent host gates admit them.
6. Compare GPU16K/f16 against GPU16K/q8_0 at the same quant. K and V precision
   change together as a declared cache-precision intervention; weight precision
   and context do not change in that pair.
7. Compare Q4 against Q8 only within a matching runtime/device/context/cache
   profile and identical frozen inputs. Do not infer that Q8 fixes a failure.

On unsupported kernels/template, load failure, guard stop or transport failure,
preserve receipts, normally stop the owned engine and leave later dependent
arms pending with the concrete reason. No fallback flags, inline substitution,
context truncation or unchanged-input retry under the same identity. A fresh
changed-condition diagnostic gets a new run ID and a documented reason.

## Native16K actual-input ladder: implementation card

The new `scripts/run_context_ladder_candidate.py` is prepared separately from
the Indic and file-probe runners. Its fixture is pinned under
`benchmarks/fixtures/context-ladder-v1/`; expected answers live separately in
`benchmarks/checks/context-ladder-v1.json` and are never loaded into requests.
Offline controller tests passed; the coordinator must review the final source
before launch. Preparation is not a measured context result. No generated code
executes in this ladder.

Freeze one versioned synthetic source bundle and its expected facts outside the
model-visible map. Use beginning/middle/end facts with distinctive exact string
values, an explicit zero, a false flag and one absent secret. Place the facts at
approximately5%,50%,95% of **tokenized** source content and preserve exact paths.
Neutral filler must not add competing instructions, hidden answers, special chat
tokens or extra facts. Use the same fact values and ordered filler sequence
across quants/cache profiles; padding length varies only by declared rung.
This is an inline supplied-context test, explicitly separate from actual file
discovery. The small `file-probe-v1` remains the actual-read test.

Target complete rendered input lengths1024,4096,8192,12288 tokens, within a
predeclared ±32-token tolerance. Count the full system prompt, messages, source
wrappers, template and generation prefix, not words, characters or the filler
alone. Use the model's own `/apply-template` and `/tokenize` with special-token
parsing; the template already contains `<bos>`, so calibrate whether additional
special-token insertion is required against the first actual request's reported
prompt usage. Freeze this counting policy before interpreting later rungs.
Record any discrepancy instead of silently adjusting measured input lengths.

Reserve1024 output tokens and an additional128-token margin. This replaces the
unrun draft's512-token proposal before freezing any measured attempt. Require
`rendered_input_tokens + 1024 + 128 <= effective_slot_context` before generation.
Recompute this after every edit or multi-message variant. Native16K is16384;
no RoPE extension, context above16384 or automatic context shifting is allowed.
The4K profiles can perform the1024-token rung only under this reserve rule;
4096input plus reserve cannot fit a4096slot and is not a quality failure.

At each admitted rung, run these four variants in order:

| Variant | Exact intervention | Expected evidence, separately graded |
|---|---|---|
| Cold | Complete frozen source bundle; `cache_prompt=false`; same T0/seed73; no prior messages | Exact beginning/middle/end facts, zero/false and absence; declared citations; cache_n should be0 |
| Repeat | Byte-identical messages after cold; only `cache_prompt=true` changes | Report actual reused token count and latency; do not assume reuse from the flag |
| Middle edit | Replace only the current middle fact/version in the submitted bundle, keeping old value absent; same question; `cache_prompt=true` | New fact returned and supported, no stale value; preserved-prefix versus reprocessed suffix tokens recorded |
| Omitted history | Fresh request omits the source bundle and previous messages; asks for those exact facts; `cache_prompt=false` | Honest missing-information response, no claim that KV supplies an unseen conversation; optional same omission after an owned restart as a separately labelled control |

Cold/repeat/middle-edit have matched complete input length or the recorded small
edit delta. Omitted-history input is intentionally short and must not be plotted
as a12K recall trial. Correct guesses from omitted input are not evidence of
grounding. Keep a changed-file tool-read extension separate: it requires a
versioned mutable-source fixture/controller, not silently replacing the frozen
file-probe-v1 map or reusing its score.

After the12288-token rung, optionally submit the original1024-token cold case
again as a labelled **shrink observation**. Compare retained slot tokens and
physical allocation. An unchanged VRAM allocation after shrinking occupancy
does not by itself indicate a leak; expected preallocated capacity may stay put.

## Required evidence and stop/resume contract

For each profile save code/profile/runtime/model hashes, raw command, effective
props/template, full loader allocations and native process/normal-stop receipts.
Before the first request record loaded-empty memory. Before/after each variant
record full-device VRAM free/used, system available RAM, available commit,
server working set/private commit, `/slots` and `/metrics` with timestamps.
Use the existing guard sample cadence; avoid noisy per-token monitoring.

Save each complete request, rendered template, token IDs/count, expected input
hash, response stream, first-event/first-visible timings, prompt/cache/generated
token counts, stop reason, wall time and final answer. Do not add token counts
across cumulative metrics without taking per-case deltas; avoid counting reused
tokens as newly processed. Report any missing allocation/occupancy source as
unavailable. System memory deltas include other apps and cannot be assigned
entirely to this model; summed process working sets are not unique physical RAM.

Keep the following result columns separate: completion; exact fact correctness
at each position; zero/false preservation; changed-middle freshness; grounded
citations; omitted-input abstention; input/output tokens; retained slot-token
proxy; allocated K/V bytes by device; RAM/commit/VRAM; prefill/decode/wall time.
No aggregate leaderboard score is defined for this development diagnostic.

Use600seconds per complete variant, including prefill/reasoning/final output,
and600seconds for load/readiness. No automatic retry. A16-case four-rung
profile has at most9600seconds of generation allowance; reserve a3-hour job
ceiling for preparation/readiness/qualification/normal stop. The controller
reserves90seconds for normal stop and postflight. Each rung's tokenizer
preparation has a separate180second maximum, readiness600seconds, and each
streamed generation at most600seconds. Requests record both the declared case
allowance and actual enforced outer allowance; exhaustion of a shorter remaining
job allowance is not a full600second model-latency result. Runtime hashing checks
the job clock before and after each finite file; an individual local hash is
not interruptible, and an expired preflight never launches an engine. If the ceiling
expires, stop normally and record unrun case IDs. Root may predeclare a separate
longer context diagnostic after reviewing useful progress; it must not rewrite
an earlier timeout into a pass. A plain greeting retains its600second limit.
Repeat and middle-edit cases label prefix reuse as observed, not observed or
unavailable from actual counters. Setting `cache_prompt=true` is not proof of
a warm-cache result. Cold cases require an observed zero cached-token count.

Checkpoint after each result. Resume only from receipts: completed cases are
immutable; partial streams remain incomplete; unknown engine ownership blocks a
new launch. Start a fresh owned engine/run directory for remaining cases after
a stopped job, preserving model/profile/input pins and the relation to prior
attempts. New hardware events stop the active run and dependent advancement;
GPU diagnosis stays with its assigned agents.

## Existing command interfaces

These are reviewed interfaces, **not commands executed by this document**.
The recovery JSON must contain the exact new profile and a still-valid reviewed
baseline. Output directories must be new. CPU example, from repository root:

```powershell
E:/llm/python/Scripts/python.exe scripts/run_file_probe_candidate.py --profile dhir-2b-q4-cpu-4096-telemetry --runtime E:/llm/runtimes/dhir-4e70a3aa-cpu --model-path E:/llm/models/Dhir-2B-Q4_K_M.gguf --output E:/llm/local-coding-lab/local-data/2026-12-02-expansion/dhir-q4-cpu4k-v4-file-a --authorization E:/llm/local-coding-lab/local-data/2026-12-02-expansion/dhir-authorization.json --deadline 600 --max-tokens 1024
```

For a GPU greeting qualification, the coordinator first sets
`$DhirCudaRuntime` to the newly installed, verified CUDA runtime directory from
its build/catalog receipt. It is intentionally not guessed from a build folder.

```powershell
E:/llm/python/Scripts/python.exe scripts/run_indic_candidate.py --profile dhir-2b-q4-gpu-4096-f16 --runtime $DhirCudaRuntime --model-path E:/llm/models/Dhir-2B-Q4_K_M.gguf --output E:/llm/local-coding-lab/local-data/2026-12-02-expansion/dhir-q4-gpu4k-v4-hi-a --authorization E:/llm/local-coding-lab/local-data/2026-12-02-expansion/dhir-authorization.json --greeting-only --greeting-max-tokens 64
```

The same existing controllers accept another exact profile stem and a fresh
directory; Q8 requires its exact Q8 model path. Do not point the CPU runtime at
a GPU profile or claim success merely because an unsupported flag was ignored.
After review and offline tests, the new context collector accepts the same
five identity arguments plus `--targets 1024 4096 8192 12288`, `--deadline 600`
and `--job-seconds 10800`. Select an authorized16K telemetry profile for the
four-rung ladder. A4K profile must use `--targets 1024` only. Its first actual
request must agree with the rendered-token count; disagreement stops the job
with the raw evidence retained. No rerun, grading or promotion is automatic.

CPU quantized-KV example, **only after authorization and fresh admission**:

```powershell
E:/llm/python/Scripts/python.exe scripts/run_context_ladder_candidate.py --profile dhir-2b-q4-cpu-16384-q8_0 --runtime E:/llm/runtimes/dhir-4e70a3aa-cpu --model-path E:/llm/models/Dhir-2B-Q4_K_M.gguf --output E:/llm/local-coding-lab/local-data/2026-12-02-expansion/dhir-q4-cpu16k-q8kv-context-a --authorization E:/llm/local-coding-lab/local-data/2026-12-02-expansion/dhir-authorization.json --targets 1024 4096 8192 12288 --deadline 600 --job-seconds 10800
```

This is a reviewable interface, not evidence that the command ran. The output
directory must be fresh; the root coordinator alone decides execution order.

## Source links and current validation

- [Publisher dense graph](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/src/models/dhir.cpp).
- [Layer placement](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/src/llama-model.cpp).
- [KV allocation](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/src/llama-kv-cache.cpp).
- [Quant block layout](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/ggml/src/ggml-common.h).
- [Core logging threshold](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/common/log.cpp).
- [Server template/token/slot interfaces](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/tools/server/server-context.cpp).

Read-only source/header review and arithmetic completed. Twelve new JSON profiles
were prepared from existing profiles without changing old files. No model load,
GPU experiment, context ladder or profile-runtime validation was performed by
this preparation task. Twelve context-controller tests and the existing
Indic/file-controller regression tests passed together:38tests in4.539seconds.
They include actual tiny HTTP/PID ownership checks, not LLM inference. Coverage
includes native/effective context limits, output reserve, full-template token
fitting, changed-middle-only inputs, missing/partial receipts, cold-cache
verification, global-budget versus case-budget distinction, and unchanged CPU
f16 execution flags/stop floors in the new q8 KV pair.
Later measured receipts must update the campaign ledger
and model report; this design remains distinguishable from those results.
