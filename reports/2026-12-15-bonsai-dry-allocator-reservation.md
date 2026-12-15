# Bonsai dry target exceeds the diagnostic's memory cap

The Bonsai base's dry graph reservation requested **524.74 MiB** in
one allocation while its Windows Job allowed **256 MiB per process**.
This directly accounts for the allocator failure in the bounded probe.
The original base and external draft still pass their model loaders
with weight allocation disabled. The weighted comparison remains open.
[Allocation sizes and Windows Job receipts](2026-12-15-bonsai-dry-allocator-reservation.json)

The pinned Prism scheduler formula reconstructs the larger
**550,227,616-byte** target arena and the **103,500,240-byte** draft arena
exactly. It uses separate scheduler instances for their **27,232** and
**5,120** node capacities. A single-backend compact arena is a candidate
for a separate Prism test. Applying the equivalent formula predicts
about **622 MiB** less combined scheduler reservation.
[Prism scheduler source](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/ggml/src/ggml-backend.cpp#L2113-L2128)
· [Exact reconstruction of the archived requests](2026-12-15-bonsai-prism-scheduler-source-match.json)

The same 4K target context subsequently passed with a **704 MiB process
limit and 736 MiB Job limit**. Windows recorded **647.20 MiB** peak Job
commit. Model, KV and recurrent buffers remained at zero. The CPU-only
probe reached the context-ready marker and generated no tokens. A later
paired probe passed the target reservation and then reached the draft's
1K graph reservation.

| Probe | First failed allocation | Private commit at that point | Result |
|---|---:|---:|---|
| Known oversized aligned allocation | 320.00 MiB | 0.67 MiB | Returned null under the same Job |
| Plain Bonsai target, 4,096 context | 524.74 MiB | 116.16 MiB | GGML allocator assertion |
| Plain Bonsai target, 512 context | 524.74 MiB | 116.59 MiB | Same assertion |
| Bonsai external MTP draft, 1,024 context | — | — | Standalone context initialized without an allocation failure |

Both target probes used one CPU slot, batch and ubatch 128, f16 KV and
explicit Flash Attention. They logged the same 27,232-node reservation
and the same two denied sizes. The first request arrived just after the
graph node-budget log. Reducing the context from 4,096 to 512 left
this particular allocation unchanged. The probe used the CRT failure
callback to log requested bytes and private commit, then let the original
failure handling continue. All owned Jobs closed.
[Microsoft CRT failure callback](https://learn.microsoft.com/en-us/cpp/c-runtime-library/reference/set-new-mode?view=msvc-170)
· [Pinned reservation path](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/src/llama-context.cpp#L801-L846)

The observed standalone request and existing private commit add up to
**641.46 MiB** in the larger of the two readings. A fresh dry-run plan
therefore allows **704 MiB per process and 736 MiB for the Job**, with
two samples at **2.344 GiB available RAM** before entry. That accounts
for the existing 1.50 GiB running floor, the whole Job limit and a
128 MiB margin. The first observation window closed below admission.
The next window admitted the 4K target and verified its context. The
paired dry control initially deferred below its **2.406 GiB** entry
requirement. At its next admission, the 1K draft requested **98.71 MiB**
with **724.26 MiB** already committed. The resulting **822.97 MiB**
exceeds both the 768 MiB process and 800 MiB Job ceilings. The next
dry-only retry allows **864 MiB per process and 896 MiB per Job**. Its
window closed before two samples at **2.50 GiB** free RAM, so it
never launched. The weighted admission limits remain in place.
[Previous dry results and scope](2026-12-15-bonsai-prism-noalloc-loader.md)
· [Instrumented harness](../experiments/cpu-memory/prism_model_reservation_smoke.cpp)

The target's nominal f16 KV and recurrent state are **256.00 MiB** and
**149.62 MiB**, even though both buffers were zero in the dry run. Its
scheduler planned **134.76 MiB** of CPU compute storage. The separate
1K draft plans **4.00 MiB** of f16 KV and **126.50 MiB** of compute
storage. Adding these planning values to the declared weight bytes
gives about **6.10 GiB** for the target and **0.87 GiB** for the draft
before other runtime memory. Actual residency and startup peaks still
need a weighted measurement.
