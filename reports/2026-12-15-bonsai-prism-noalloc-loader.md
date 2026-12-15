# Bonsai external draft passes the Prism MTP context check

**Allocator follow-up.** Both target context sizes requested the same
524.74 MiB graph allocation under the original 256 MiB process cap.
The external draft context still passed. The same 4K target passed
in a larger diagnostic Job once the host admitted it. The weighted
comparison remains open.
[Exact requests and controlled follow-up](2026-12-15-bonsai-dry-allocator-reservation.md)

The pinned Prism loader accepted the exact installed Bonsai PTQ1_0 base
and compact external draft with weight allocation disabled. The external
file reported one MTP layer and then built its standalone **1,024-token
CPU MTP context**. The target's no-allocation context stopped on a GGML
allocator assertion before the paired probe could reach the draft context.
[Native results and Windows Job receipts](2026-12-15-bonsai-prism-noalloc-loader.json)

| Probe | Native result | Peak Job commit |
|---|---|---:|
| Target model loader | Accepted 5,982,713,856 declared weight bytes and zero MTP layers | 99.93 MiB |
| External draft model loader | Accepted 795,240,448 declared weight bytes and one MTP layer | 98.65 MiB |
| External draft context, alone | Built the 1,024-token f16 context at batch 128, with zero model and KV storage allocated | 189.04 MiB |
| Target context, alone | Stopped on the allocator assertion at both 4,096 and 512 context | 117.52 MiB and 119.09 MiB |
| Paired 4K context | Stopped during target reservation with both automatic and explicit Flash Attention | 191.98 MiB and 191.78 MiB |

The external context's scheduler reported **126.50 MiB** of CPU compute
buffer size. That is a runtime planning value. The table uses the
Windows Job's observed commit. The probe loaded one CPU backend from
a four-DLL closure with no CUDA DLL. No token generation ran. All of
the successful and interrupted Jobs closed empty.
[Artifact bytes and native GGUF directory](2026-12-15-bonsai-external-mtp-artifact.md)
· [Pinned context reservation code](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/src/llama-context.cpp#L815-L856)

The target-only control reproduces the same assertion without the draft
loaded. The paired failure therefore provides evidence about the
target's dry context reservation. The next reviewed weighted run begins
with the same base and drafting disabled, then checks the external
draft path and the matching draft-depth runs after the baseline works.
The existing GPU30 WHEA stopping record stays separate.
[Harness](../experiments/cpu-memory/prism_model_reservation_smoke.cpp)
· [Matched run conditions](2026-12-15-bonsai-external-mtp-artifact.md#next-matched-runs)
