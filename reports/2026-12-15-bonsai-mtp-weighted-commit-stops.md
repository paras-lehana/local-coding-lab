# Bonsai external MTP: four weighted startup controls

The pinned external draft initialized natively in all three MTP layouts.
The server logged its **1,536-token draft allocation** with
`--spec-draft-window 1024`. The target used one 4,096-token CPU slot.
Each run stopped at the existing **8 GiB available commit floor**
before the collector sent the frozen coding prompt. These rows establish
which layouts reached a listener and how much commit headroom remained.
[Structured native receipts](2026-12-15-bonsai-mtp-weighted-commit-stops.json)

| Profile | Last verified milestone | Commit free at admission | Lowest sampled commit free | Peak sampled private memory |
|---|---|---:|---:|---:|
| Plain decode | Target graph reserved, no listener | 9.04 GiB | 7.85 GiB | 1.10 GiB |
| Head loaded, proposals blocked | Draft initialized and server listening | 9.13 GiB | 7.60 GiB | 1.45 GiB |
| One proposal | Draft initialized and server listening | 9.11 GiB | 7.60 GiB | 1.45 GiB |
| Three proposals | Draft initialized and server listening | 9.17 GiB | 7.43 GiB | 1.74 GiB |

The target kept f16 KV in RAM, mmap prefetch disabled and slot
checkpoints at zero. The default CPU scheduler was active. The
earlier successful greeting logged **256.00 MiB active KV** and
**149.62 MiB recurrent state** in this same target configuration.
Both stayed allocated when slot snapshots were disabled.
[Greeting memory and latency](2026-12-15-bonsai-prism-weighted-loader-controls.md)

The first launcher refused the 1,360-second scope because it supports
at most 600 seconds. An overbroad exception handler initially reported
those four rejections as capacity deferrals. The retry used a separately
verified helper that accepts the single longer Job deadline and retains
the same memory and process rules. The HTTP request itself is limited
to **1,200 seconds**, with up to **384 output tokens**. All four weighted
startups closed their owned Jobs with identical before and after Windows
event captures.

The next comparison enables the already verified single-CPU scheduler
allocation change. The normal CPU dynamic backend, model weights,
source prompt, sampler, KV and deadlines are identical. Require the
native compact-arena log before issuing the request. A draft speed
claim still requires attempted and accepted tokens and a frozen code
grade. [Matched scheduler controls](2026-12-15-bonsai-prism-patched-paired-dry.md)

## Compact scheduler plain arm

The first weighted coding request with the compact scheduler passed
startup and processed the **352-token** prompt. The server logged up to
**344 generated tokens at 0.36 tok/s** before the 20-minute request
deadline. The archived stream shows first visible text after **251.25 s**.
The model opened a Python fence, started the requested function and
validated the list container. Most of the remaining text restated the
implementation plan as comments. The response never closed the fence
or finished implementing the behavior. The worker wrote no terminal
response body, so the run remains unscored. Keep the original prompt
for MTP matching. A later separate prompt variant can test whether
requesting no docstring or explanatory comments improves useful code
delivery. The sampled process peaked at **0.570 GiB
private memory**, compared with **1.096 GiB** in the plain startup
control. The follow-up stayed above its resource floors throughout
the request, with at least **3.04 GiB free RAM** and **8.44 GiB available
commit**. The owned server closed cleanly. The remaining compact MTP
profiles used the same memory and deadline settings.

## The proposal-blocked control

The live head-loaded control logged draft position 127 at the end of
the 352-token prompt. A depth limit of one admits the first physical
prefill batch because it includes position zero, then skips proposal
processing on later batches and keeps generation drafting disabled.
The warning is expected for this particular control under that gate.
Check actual draft position, proposals and accepted tokens separately
with depth zero before diagnosing an active-drafting fault.
[Pinned server depth and process gates](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/tools/server/server-context.cpp#L4298-L4313)

The head-loaded, proposal-blocked arm also reached the 20-minute
request limit without a terminal reply. First visible content took
**256.42 s**. It recorded **378 visible chunks at 0.40 tok/s**, with
its first **344 fragments byte-for-byte identical** to the plain
arm. The remaining text continued the plan in comments. The owned
Job peaked at **0.860 GiB private** and stayed above **2.89 GiB free
physical RAM** and **8.20 GiB available commit**. This arm measures
overhead from loading the draft while proposals are restricted.
It provides no speculative speedup measurement or code grade.


## One proposal at a time

The one-proposal arm processed the same prompt and reached the
20-minute limit with **366 visible chunks**. First visible text took
**267.27 s**, and the last decode average was **0.39 tok/s**. The
original **344-chunk prefix matched the plain arm**. The remaining
text still described steps in comments. No complete answer or native
draft acceptance summary was written. The run did clear the memory
floors, with **2.90 GiB free RAM** and **8.12 GiB available commit** at
their observed minima. The draft-position warning from the blocked
arm was absent. A separate 64-output-token diagnostic is prepared
to collect terminal draft counters if needed.


## Three proposals and conclusion

The three-proposal arm delivered **179 visible chunks** before the
available-commit guard stopped generation. Its first visible text
took **257.86 s** and the last reported decode average was
**0.43 tok/s**. Available commit reached **7.994 GiB**.
The stream matched the shared plain prefix across all **179**
overlapping fragments. The Job closed cleanly.

The compact scheduler made all four full coding requests possible.
Three hit the time limit, and one hit the commit floor. The model
used most of the saved visible output for comments about its planned
solution. There are no final behavior scores or terminal draft
acceptance counters in this cohort. Use the separately pinned
64-token diagnostic for proposal counters. Keep the forthcoming
direct-source prompt experiment separate from these four arms.
