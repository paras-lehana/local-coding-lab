# LFM3 1.7B Q4 inventory follow-up at 1,024 tokens

Both replies reached **1,024 output tokens** and ended mid-thought.
Greedy seed 73 and sampled seed 74 exactly extended their earlier
512-token visible replies. Both started with a literal `<think>` in
the visible response, with no closing tag. The separate reasoning
field was empty. The template rendered the thinking-disabled suffix,
and the visible output still contained the unclosed tag.
[Native follow-up](2026-12-16-lfm3-q4-bounded-inventory-extended-native.json) · [Exact prefix and field audit](2026-12-16-lfm3-inventory-visible-thought-audit.json)

| Request | Output | First visible | Wall time | Finish |
|---|---:|---:|---:|---|
| Greedy 73 | 1,024 tokens | 1.51 s | 62.84 s | Length |
| Sample 74 | 1,024 tokens | 1.51 s | 63.23 s | Length |

The request increased the reply cap from 512 to 1,024 and the
deadline from 55 to 95 seconds. It kept the same 171-token prompt,
seed, sampler, template, Q4 weight, b13016 CPU runtime, single 2K
slot and F16 K/V in RAM. The process peaked at **1.159 GiB resident**
and **0.181 GiB private commit**. Available physical RAM stayed at or
above **3.663 GiB** and available commit at or above **4.828 GiB**. The
Windows Job closed with identical monitored event inventories.

These two requests provide no complete source to grade. Enlarging
the budget produced more analysis under the same template behavior.
The next LFM3 diagnostic should check whether the runtime recognizes
and caps the actual generated reasoning stream, then measure the final
source and the elapsed time separately. This distinction matters for
configured thinking effort in the editor.
[512-token baseline](2026-12-16-lfm3-q4-bounded-inventory-native.md)
· [Coverage table](2026-12-16-experiment-tables-lfm3-q4-bounded-inventory-extended-v1/index.md) · [Adoption](2026-12-16-lfm3-q4-bounded-inventory-extended-adoption.json)

The weighted observer remained suspended after its cleanup receipt.
A read-only thread check identified the mismatch. Resuming the exact
owned process produced a fresh admission sample. The successor
remained waiting on the same process identity.
[Verified observer recovery](2026-12-16-weighted-observer-thread-resume.json)
