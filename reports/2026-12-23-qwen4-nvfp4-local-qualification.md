# Qwen4 NVFP4 qualification on the RTX 3080

**23 December 2026.** The NVIDIA-derived GGUF remains first in the
[experiment plan](../docs/tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#current-position).
The exact CPU and SM86 binaries passed two small arithmetic checks.
Storage rotation made room for the 44.31 GB text file. The transfer
still needs its full SHA-256 check. The installed Q4_K_M answered
two short requests using the planned CPU configuration. The new
checkpoint has yet to generate an answer here.

[Measurements and recovery pins](2026-12-23-qwen4-nvfp4-local-qualification.json) ·
[Publisher and conversion comparison](2026-12-23-qwen4-nvfp4.md) ·
[Revised instruction fixture](2026-12-23-linked-revision.md)

## Runtime and hardware

The independent crash log reports stock CPU settings since the
planned December 18 evening boot. At both completed operator probes,
the review retained 164 System records including all 28 prior
stopping records. There was no new stop. The interrupted Inkling
request remains quarantined. Tiny probes exercise the library paths.
Full-model placement, latency and long-duration host stability
require their own measurements.

The CPU probe used the exact b13016 no-prefetch Haswell backend with
one thread. The CUDA probe loaded the pinned CUDA 12.4 backend on the
RTX 3080 (SM86). A hand-calculated vector was used for each operation.

| Test | CPU | RTX 3080 |
|---|---:|---:|
| FP8 E4M3 lookup, 256 output values | Exact | Exact |
| NVFP4 routed expert multiplication, four outputs and non-unit weight scales | Maximum error 0.03125 | Maximum error 0.03125 |
| Rounded result | 31.998, −63.996, 383.977, −511.969 | Same |
| Peak Windows Job commit | 11.1 MiB | 608.9 MiB |
| Owned processes closed | Yes | Yes |

The initial venv wrapper exited because the Job allowed one process.
Relaunching the underlying Python interpreter fixed that setup issue.
The unscaled multiplication helper then rejected NVFP4 as designed.
The corrected probe uses the explicit expert scales. The CUDA result
demonstrates the selected Ampere runtime path. NVIDIA's separate
Blackwell W4A4 deployment numbers remain applicable to its own test.

## Storage

| Reviewed artifact | Files rotated | Logical GiB reclaimed |
|---|---:|---:|
| Sarvam 30B official Q4 | 6 | 18.23 |
| Bonsai 2.5 27B Q2, PQ2 and PTQ1 | 3 | 19.49 |
| Inkling Compact32 | 1 | 6.82 |
| **Total** | **10** | **44.53** |

Rechecked all ten exact file hashes and confirmed the pinned public
download matched each first 4 KiB. Each removed file had one link.
Preserved all reports, open checklist items, draft weights, the
quarantined run's evidence and the Q4_K_M baseline. Free space
increased from **10.63 to 55.16 GiB**. The download and 12.50 GiB
reserve require **53.76 GiB**. The transfer uses checked HTTP
ranges and a resumable journal. Its planned stop and hash validation
apply to the exact text file. The projector and draft are separate.

## First native control

In the CPU-only Q4_K_M arm, both requests asked for exactly
`READY` and received it. The server used mmap, an 8,192-token single
slot, CPU Q8 K/V, four threads and a 3 GiB resident cap. This greeting
disabled thinking to establish basic usability. The cold prompt made
30 input tokens, produced its first visible text in **9.48 s** and
finished in **10.44 s**. The same prompt finished in **3.81 s** on
repeat, with zero reused prompt tokens. The repeat followed a loaded
server and warmed system caches. Both prompts ran during the model
transfer. This timing qualifies the baseline under that workload.

The server allocated **106.25 MiB** of CPU KV buffers and **63.09 MiB**
of recurrent state. Its working set reached the configured 3 GiB
limit and the Job peaked at **0.97 GiB of commit**. Those measurements
describe the controlled greeting. File-backed mappings have a separate
cost. See the original [Qwen4 history](../docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md)
for longer tasks.

The [fresh linked-rule replay](2026-12-23-linked-revision.md) then ran
with high effort and a 512-token reasoning budget. The 1,313-token
input took 161.15 s to prefill. First user-visible text took 366.94 s.
The response ended cleanly in **512.53 s** at **1.40 tokens/s** decode
and cited the current revision from the Claude instructions, attempt 3
and the correct 800 ms delay. It received the actual tool returns
captured earlier. The replay performed no live reads or edits. A new
informational System entry raised the reviewed count to 165 with the
same 28 stopping events. This one correct response was collected during
the download. The queue repeats it in the quiet paired comparison.

## Active continuation

A one-time local queue waits for the byte-verified NVIDIA-derived
file and runs the matched greeting. It then tests retained and fresh
history, active and withdrawn rules, and the frozen six-file prompt.
Each native stage uses its own loopback port ownership checks, pinned
dependencies, verified file delivery, resource floors and a bounded
Windows Job. If a run stops early, preserve the reason and leave the
quality result open. The initial probes ran under short diagnostic
limits. The queue repeats both greetings after transfer closes and
allows 1,200 seconds per instruction request. Any saved edits still need
a dedicated editor trial and independent tests. The queue stops on a
new hardware event or failed admission and has no reboot trigger.
