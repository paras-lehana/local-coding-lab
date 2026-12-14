# Inkling 2 Mini 8 GB GGUF ladder for the RTX 3080

The **32K** file is the first candidate from this ladder. It had the lowest
tested logit divergence of the three, and its published coding sample reached
visible output. Its answer ended inside a Python docstring. The other two
packs delivered no visible code. All three used the same prompt, requested
`reasoning_effort: none` and hit the **700-token** ceiling. The publisher ran
each pack at its labeled context, so these samples leave quantization and
context effects combined. [Exact sample and header evidence](2026-12-14-inkling-mini-8gb-ladder-windows-preflight.json) ·
[Publisher sample replies](https://huggingface.co/drofn/Inkling-2-Mini-8GB-GGUF/tree/1101a9e52698296910262e191abde703e4f9e2ea/measurements/sample_replies)

| Pack | Weights on disk | Published four-set KLD, lower is better | Visible code bytes at 700 tokens | Host disk needed with reserve |
|---|---:|---:|---:|---:|
| 32K | 6.82 GiB | 0.085892 | 288, incomplete Python | 19.32 GiB |
| 48K | 6.48 GiB | 0.103496 | 0 | 18.99 GiB |
| 64K | 6.17 GiB | 0.130261 | 0 | 18.67 GiB |

For each file, the publisher's b12622 control reproduced the custom
build's KLD and top-token agreement on **one** identical text set. The
four-set KLD values summarize different evidence. The six archived replies
support an output-delivery check. Executable coding performance still
needs a complete response and independent tests.
[Pinned measurements](https://huggingface.co/drofn/Inkling-2-Mini-8GB-GGUF/tree/1101a9e52698296910262e191abde703e4f9e2ea/measurements)

## Native memory and placement

The three bounded header reads confirmed **24** physical expert-down
tensors stored as Q2_0 and **40** F32 expert-scale tensors. All retain the
same chat template as the earlier Unsloth IQ2_XXS trial and the `[6, 18)`
core with three passes. The pinned
b13016 source shares the physical weights after loading the scales and
keeps separate logical attention state. The prior projection reproduced
the publisher's measured q8_0 KV allocations exactly at **650.25 MiB**
for 32K, **922.25 MiB** for 48K, and **1,194.25 MiB** for 64K.
[Prior cache calculation](2026-12-10-inkling-mini-loop-kv-projection.json) ·
[Earlier template pin](2026-12-10-inkling-mini-compact-preflight.json) ·
[Upstream scale and loop fix](https://github.com/ggml-org/llama.cpp/pull/32704)

The publisher's RTX 4060 had its display connected to another GPU. Its
long probes reached 26,334, 37,894 and 49,105 occupied input tokens,
respectively. On this RTX 3080, **6,308 MiB** was free at the recorded
snapshot. At a 2K slot, the full-offload weight and q8 KV estimates are
**6,879**, **6,535** and **6,211 MiB**, excluding compute, driver overhead
and convolution state. The weight-and-KV arithmetic alone would require
moving the first **3**, **2** or **0** physical expert layers to CPU. These
counts are lower bounds. The 64K pack's remaining margin at that reading
was under 100 MiB even before workspace allocation. Confirm dedicated
and shared GPU memory during prefill before choosing an offload setting.
[Publisher Windows configuration](https://huggingface.co/drofn/Inkling-2-Mini-8GB-GGUF/blob/1101a9e52698296910262e191abde703e4f9e2ea/README.md)

## Next qualified runs

1. Use the **32K artifact at one 2K slot** first, with q8_0 K/V, drafting
   off, mmap and a measured CPU-expert placement. Confirm the exact bare
   reply and a finite-reasoning control before increasing context.
2. Deliver the same frozen coding and linked-source tasks on each admitted
   variant with matched sampler and output budgets. Compare native `none`
   with verified `minimal` plus a **128-token per-block** ceiling. Score
   complete code and behavior. The earlier portable IQ2_XXS cap completed
   SQL delivery and the query still scored **0/20**.
3. Extend occupied context and test DSpark separately once a supported
   engine, artifact and memory window qualify. Measure edit-aware recall,
   prefill time and shared GPU usage at each context. Keep LookAtMyQuant
   and Strata in their own runtime comparisons.

E: was **12.72 GiB free** during this check. The first transfer needs
another **6.61 GiB** before scratch. No model weights were installed and
no native model request was sent. [Earlier isolated Inkling SQL grade](2026-12-11-inkling-mini-sql-cap128-780s-reviewed.json)
