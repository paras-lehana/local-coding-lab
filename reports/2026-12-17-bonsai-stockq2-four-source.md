# Bonsai stock Q2_0 and PTQ1_0 on the same four files

The stock Q2_0 CPU profile delivered **the same 965 bytes of raw Python**
as the earlier PTQ1_0 profile. Both independent runs passed **6/6** frozen
behavior groups. Stock Q2_0 began writing **159.64 seconds sooner** and
finished **154.44 seconds later**. Its faster prefill was followed by
slower generation with drafting disabled.
[Stock Q2_0 exact stream and isolated grade](2026-12-17-bonsai-stockq2-four-source-native.json) ·
[Earlier PTQ1_0 trial](2026-12-17-bonsai-four-attachment-implementation.md)

| Same four-source task | Stock Q2_0 | Prism PTQ1_0 |
|---|---:|---:|
| Verified input / output | 501 / 214 tokens | 501 / 214 tokens |
| First visible source | **209.27 s** | 368.91 s |
| Total request | 944.42 s | **789.98 s** |
| Native prefill | 2.40 tok/s | 1.36 tok/s |
| Native decode | 0.290 tok/s | **0.506 tok/s** |
| CPU resident cap | 2.5 GiB | 3.5 GiB |
| Draft proposals | 0 | 1 per step, 104/109 accepted |
| Frozen isolated behavior | **6/6** | **6/6** |

Both arms rendered the identical **501-token** prompt, used thinking off,
held the same answer allowance at 2,048 tokens and stopped within the
same 1,200-second deadline. The response was identical down to its SHA-256.
The six groups cover independent mutable objects, scalar/dictionary
conflicts, false and empty values, invalid roots, unexpected nested keys
and repeated calls. The isolated guest also passed the authored control
and failed the original buggy code on all six groups.

The stock run used four threads and batch 16 on the b13016 CPU binary.
The PTQ1_0 run used six threads and batch 128 on the Prism variant. Use
these results to compare the two tested configurations. A controlled
draft-free pair at the same threads, batch and resident cap is still
needed to estimate the effect of packing and kernel differences. The
earlier PTQ1_0 3.5 GiB one-proposal configuration is the better measured
choice for complete turnaround on this task. Stock Q2_0 is a viable CPU
alternative when earlier visible output or lower resident memory matters.

Stock's peak working set was **2.50 GiB** and maximum sampled private
memory was **1.10 GiB**. Its 4K F16 CPU attention KV reserved **256 MiB**.
During the run Windows had at least **3.94 GiB** physical RAM available
and **8.04 GiB** unused commit capacity. The Job closed empty with
unchanged reviewed event history. The four file contents were supplied
directly. This exercise did not test whether an IDE agent independently
finds the files, follows a changed rule or applies a saved edit.
[Packing, context and pending editor plan](../docs/tasks/2026-12-11-december-article-review/2026-12-17-bonsai-packing-rotation.md)
