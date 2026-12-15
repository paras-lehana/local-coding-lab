# LFM2.5 24B QAD Q2 fit and tokenizer qualification

The publisher's QAD Q2_K_L file is **8.88 GiB**, **3.77 GiB smaller**
than the tested QAD Q4_0. A native CPU tokenizer replay found one
input difference. Q2 disables automatic BOS explicitly. Q4 and Q8
let the runtime add BOS by default. All three embedded chat templates
already begin by emitting `bos_token`.

Twelve contained b13016 jobs tokenized the same code and Hindi path
with two settings. Each used a zero-tensor GGUF and closed cleanly.
The highest process commit was **106.11 MiB**.

| Input and tokenizer option | QAD Q2_K_L | QAD Q4_0 | Q8_0 |
|---|---:|---:|---:|
| Plain text, default | 31 | 32 | 32 |
| Plain text, `--no-bos` | 31 | 31 | 31 |
| Text with explicit BOS, default | 32 | 33 | 33 |
| Text with explicit BOS, `--no-bos` | 32 | 32 | 32 |

Token **124894**, `<|startoftext|>`, accounts for every difference.
All 31 content IDs matched, including Hindi and whitespace. Verify
the actual server-rendered input has the same token sequence and one
BOS before comparing coding outputs. The tokenizer check leaves
live chat behavior open.
[Exact native vectors and Job receipts](2026-12-16-lfm25-qad-q2-tokenizer-and-fit.json)

## Fit on the 3080

All three official files have the same 428 tensor names and shapes.
Bounded 12 MiB ranges checked publisher-linked object lengths and
SHA-256 pins. The vocabulary, merges, special IDs and chat template
were byte-identical. Q2 adds explicit false values for automatic BOS,
automatic EOS and space cleaning. Q2 mixes Q2_K, Q4_K, Q8_0 and F32.
The QAD file comparison includes the publisher's distillation as well as
packing differences. No full weight transfer or response was run.
[Publisher release](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF/tree/d790f111166905bfb36a81e12a403701ac23a1ca)

| Variant | File GiB | Routed expert spans below block 28, GiB | Other spans, GiB | E: free needed with reserve, GiB |
|---|---:|---:|---:|---:|
| QAD-Q2_K_L | 8.88 | 5.50 | 3.37 | 21.38 |
| QAD-Q4_0 | 12.65 | 8.23 | 4.41 | 25.15 |
| Q8_0 | 23.74 | 15.54 | 8.20 | 36.24 |

The historical QAD Q4 run reported **4,517.30 MiB** of GPU weights at
that placement. The tensor span table is a sizing estimate. At 32
early expert blocks the Q8 remaining tensor spans drop to **5.81 GiB**.
Qualify that common placement before testing all three artifacts at it.

All three have ten attention layers with 512 K and 512 V values per
layer and token. The attention-only Q8 K/V projection is **42.5 MiB at
4K**, **170 MiB at 16K**, **680 MiB at 64K** and **1,360 MiB at 128K**.
The 64K value matches the archived QAD Q4 CUDA measure. F16 gives
**80**, **320**, **1,280** and **2,560 MiB** respectively. State,
compute buffers and other processes have separate costs.
[Historical memory record](../docs/tasks/2026-10-20-lfm25/2026-10-20-lfm25-24b-a2b-qad-q4-v0.10.0.md#hardware-placement-and-conditions)

E: had **12.96 GiB free** at the header check. Q2 requires **8.42 GiB**
more before transfer scratch space with the existing 12.5 GiB reserve.
The live Qwen4, LFM3 and compact Qwen3.5 queue retains priority.

## Next admitted comparison

1. Verify each full download. Start at one 4K slot with exact English
   and Hindi literals. Use the shared publisher sampler and a fixed seed.
   Verify actual server prompt IDs and the single BOS.
2. Compare source-grounded answers and a saved edit with the same
   runtime, expert placement, K/V, prompt, sampler and output limits.
   Verify absent-file behavior and independent coding tests.
3. Test reasoning ceilings separately. The old QAD Q4 private attempt
   hit 1,200 seconds after its caller overrode the sampler. The public
   result was 48/60 and six of twelve coding tasks passed. Q2 and Q8
   await generation.
4. Extend the changed-source task to actual longer input. Record
   occupied tokens, cache allocation and dedicated VRAM and RAM.

[Download catalog](../catalog/models.json) ? [Live sequence](../docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md)
