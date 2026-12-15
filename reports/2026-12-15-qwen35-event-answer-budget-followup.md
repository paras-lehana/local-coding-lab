# Qwen3.5 0.8B — answer budget and serial follow-up

The exact authored Python reference that passed **12/12** isolated
checks takes **470 tokens** with the pinned Qwen3.5 tokenizer. The same
bytes wrapped in a Python Markdown fence take 475 tokens. The tokenizer
reproduced the full archived native vector for the 352-token question.
The reference fits inside the original 1,024-token answer allowance.
This establishes that an implementation fits. It leaves open whether
these model configurations can produce one within that allowance.
[Isolated authored controls](2026-12-15-event-wasi-packet-controls.md)
· [Original native comparison](2026-12-15-qwen35-2k-matched-event-native.md)

## Registered next cases

| Order when admitted | Profile | Entry and limit |
|---|---|---|
| 1 | Qwen4 stock and compact CPU runtime qualification | 7 GiB available RAM and 12 GiB available commit |
| 2 | LFM3 Q6 six-file grounding | 5 GiB available RAM and 12 GiB available commit |
| 3 | Qwen3.5 Q8 exact retry | 1,024 output tokens, 90 s request, 180 s Job |
| 4–6 | Qwen3.5 Q6, Q4, Q8 extended | 1,536 output tokens, 150 s request, 240 s Job |

Every compact arm uses the same 2,048-token slot, and the native
runtime must reproduce the same 352 input token IDs before sending
the request. The 1,536-token setting leaves **32 unused positions**
after the existing 128-token margin. Preserve the single CPU slot,
q8_0 K/V on CPU, reasoning off, original sampling, and 1 GiB working-set
cap. The established native load minima remain 4.25 GiB available RAM
and 6.75 GiB available commit, with live stops at 3 GiB and 6 GiB.
Admission includes the earlier 4.50 GiB pre-review margin and
12.50 GiB disk reserve. The extended settings change both the answer
allowance and the deadline. Treat them as an extended diagnostic for
completed source, with code execution confined to the isolated grader.
At the observed Q4 decode rate of 16.61 tokens/s, 1,536 tokens would take
about 92 seconds of generation, plus prefill. The 150-second limit keeps
the original 90-second deadline from cutting off this setting first.

The new observer waited on the exact first observer's Windows process
handle and terminal report. It can start a weighted profile only when
the predecessor left that profile unattempted. Both observers were
verified live with zero child processes after registration.
They used 54.9 MiB of private memory combined. The new observer had
sent zero requests, and the process scan found no loaded lab engine.
Desktop apps stayed open. A selector rehearsal covered 12 memory and
priority cases, and stubbed dispatch verified the four exact compact
configurations and both weighted routes. Three simulated handoffs
verified waiting for process release, carrying forward only the
unattempted weighted profiles, and stopping when the predecessor
requires further review. The held-out reference and grader stay
outside the model prompt.

At **00:03 IST on 16 December**, the first observer closed after 415
samples. Available RAM peaked at **4.97 GiB**, and available commit
peaked at **8.00 GiB**. The original Q6/Q4/Q8 sequence ran in that window.
Qwen4 and LFM3 had zero qualifying samples. The successor independently
verified the old closure and carried both weighted profiles forward.
Its first sample found **2.86 GiB RAM and 4.94 GiB commit** available,
below admission for the registered native cases.

[Exact report and plan hashes](2026-12-15-qwen35-event-answer-budget-followup.json)
· [Frozen source task](../benchmarks/fixtures/event-reconciliation-v1/prompt.md)
