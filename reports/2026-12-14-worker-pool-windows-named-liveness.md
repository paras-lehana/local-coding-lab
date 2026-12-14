# Windows liveness replay of four archived worker-pool answers

The unmodified frozen evaluator exited cleanly without a verdict on all
four byte-verified replies. The earlier grading records on these exact
responses had the same missing-verdict disposition.

The replies came from Qwen4 35B Q4 capped CPU, Qwen3.5 9B Q4 CPU, Gemma 3
4B QAT Q4_0 GPU35, and Qwen3 1.7B Q6 GPU16K with the 512-token
reasoning cap. The individual conditions preserve their artifact,
runtime, input and output provenance.

## Scope and controls

The supplemental runner selects one original assertion per process and
gives its returned promise **250 ms** to settle. Each process uses a fresh
VM context within a zero-capability Windows AppContainer. The Windows
Job limits process memory and CPU time. The runtime is the already
verified Windows Node **v24.14.0** with 64 MiB old-space. The runner classifies a
promise that is still pending at the deadline separately from a callback
rejection, system termination, or missing process output.

The original authored solution passed **11/11**. An authored unhandled
rejection tripped the real Node process hook on its intended test. The
timed positive control completed, and the deliberately pending control
reached the 250 ms deadline. The original replies, evaluator, and
frozen missing grades are retained as separate evidence.
[Earlier archive with exact source and grade bindings](2026-12-13-archived-javascript-worker-pools.json)
· [Windows Node isolation checks](2026-12-14-worker-pool-native-windows-preflight.md)

## Serial safety and RAM

The archive grade waits behind the verified LFM3 prelaunch owner. A
brief telemetry child now resets archive admission and is polled through
exit. A real LFM3 worker marker or terminal owner ends that archive
window. Each new process requires the existing **3.35 GiB** archive
floor, and the **5.25 GiB** LFM3 load floor gives the model the next
native slot. Eight authored gate checks cover a transient helper, a
stale sample, native eligibility, worker dispatch, identity changes,
and both ends of the diagnostic RAM window.

One working-set trim targeted only the exact waiting LFM3 observer.
Its measured working set fell from **45.51 MiB** to **5.93 MiB**
after 13 seconds. Private commit stayed at **42.11 MiB**. Whole-host
available RAM moved **+43.17 MiB** at three seconds and **−37.41 MiB**
at 13 seconds. The same LFM3 PID continued to record admission samples.
The process measure establishes the resident reduction. System-wide
availability fluctuated over the same period.
[Exact RAM trim and live process samples](2026-12-14-lfm3-owned-observer-working-set-trim.json)
· [Windows working-set API](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-emptyworkingset)

## Results

| Exact archived condition | Passed | Assertions failed | Still pending at 250 ms | Failure-path behavior |
|---|---:|---:|---:|---|
| Qwen4 35B Q4 capped CPU | 8/10 | 0 | 2 | Passed the first-failure check without an unhandled rejection |
| Qwen3.5 9B Q4 CPU | 7/10 | 1 | 2 | The first-failure check stayed pending and Node reported two `p.reject is not a function` errors |
| Gemma 3 4B QAT Q4_0 GPU35 | 7/10 | 1 | 2 | Started additional work after the first observed failure |
| Qwen3 1.7B Q6 GPU16K cap512 | 6/10 | 0 | 4 | The first-failure and synchronous-throw checks stayed pending and each emitted an unhandled rejection |

All four reached the deadline in the order and bounded-parallelism case.
Qwen3.5 9B returned incorrect synchronous results. The other three never
settled in that case. Qwen4's separate three-case settlement supplement
scored **1/3**, which includes a running-sibling case that the ten named
checks do not measure.

The matrix adds four archive-grading attempts to the existing
configurations and preserves all **2,365** prior attempt seals. Four model
checklists pin the result. All original full-suite grades stay unset, and
this replay sent zero model requests. The closed staging copy of
`node.exe` was removed after its exact hash and inactive role were verified.

[Per-case outcomes and artifact hashes](2026-12-14-worker-pool-windows-named-liveness.json)
· [Matrix adoption](2026-12-14-worker-pool-windows-named-liveness-adoption.json)
· [Model checklist pins](2026-12-14-worker-pool-windows-named-liveness-checklists.json)
· [Separate three-case settlement test](2026-12-14-worker-pool-settlement-real-node.md)
