# Qwen4-35B-A3B · matched Q4_K_M and NVIDIA-derived GGUF

**Keep Q4_K_M for source-based coding.** The two builds each met three of four changed-rule contracts. Across those four, Q4 took 1,239.19 s and generated 890 tokens. The conversion took 2,274.06 s for 673 tokens. That is 83.5% longer here despite 24.4% fewer generated tokens. One trial per cell, always Q4 first. These timings cannot predict native Blackwell W4A4 or GPU inference. [Per-turn measurements and hashes](2026-12-28-qwen4-paired.json) · [Pinned files](2026-12-23-qwen4-nvfp4.json) · [Qualification](2026-12-23-qwen4-nvfp4-local-qualification.md)

## What actually reached the model

The 23 December queue used saved Continue messages with verified tool returns. Each pair had byte-identical request bodies. The six-file control also matched the template and token-vector hashes at 1,765 tokens. These are final-request replays. The original editor supplied the reads. Neither model performed new reads or saved an edit here. The 1,200 s ceiling covers the replay alone. The original whole-task leaderboard is unchanged.

| Request | Q4 seconds | NVIDIA-derived seconds | Interpretation |
|---|---:|---:|---|
| Greeting, cold / repeat | 9.33 / 3.52 | 12.06 / 6.28 | Both exact READY twice. Both reported zero cached tokens even on repeat. |
| Active, fresh | 464.53 | 718.70 | Both identified ORCHID_42 from the Claude instruction, the active policy file and 800 ms at attempt 3. |
| Active, retained | 342.00 | 724.45 | Both explicitly superseded CLOVER_17 and used the revised rule. |
| Withdrawn, fresh | 201.89 | 425.44 | Exact NO_CURRENT_RULE twice. |
| Withdrawn, retained | 230.75 | 405.47 | Both recognized removal but added prose. Both failed exact output. |
| Six-file answer | 566.88 | 1,200.00 | Q4 emitted a literal tool tag with no structured call. Conversion hit deadline with zero answer deltas and no terminal event. Both unscored. |

## Reproduction and limits

CPU-only b13016 with the lab prefetch opt-out, mmap, 3 GiB working-set target, four threads, 256/64 batches, one 8,192-token slot, Q8_0 CPU K/V, no draft, no warmup. Greetings requested thinking off and 32 reply tokens. The other replays used high effort, a 512 reasoning budget, 1,024 total output, seed 73, temperature zero and tool choice none. The API setting alone does not establish an enforced thinking cap. The [earlier 9/9 facts and 8/8 citations](../docs/model-comparison.md) remain a different configuration.

| Build | Decode range on four revisions | Peak working set | Peak Job commit | Lowest free RAM / commit |
|---|---:|---:|---:|---:|
| Q4_K_M | 1.517–1.549 t/s | 3.00 GiB | 0.97 GiB | 8.83 / 13.13 GiB |
| NVIDIA-derived | 0.482–0.493 t/s | 3.00 GiB | 1.25 GiB | 8.50 / 12.64 GiB |

Review on 28 December reconstructed visible output from 13 complete streams, checked the interrupted 14th, compared receipts with each pair, and confirmed all 12 owned Jobs closed without cleanup errors. All retained the 28 historical stop records. Peak working set describes resident process pages. Mapped files and system file cache extend beyond that number.

## Retirement checklist

- [x] Full 44,307,306,528-byte text artifact verified at transfer and independently before rotation. Recovery revision and filename in the JSON, HTTP 206 first 4,096 bytes matched. Q4_K_M stays.
- [x] Record inputs, settings, timeouts, answer defects, memory, strict outcomes, unresolved checks and recoverable weight identity. No quality improvement justifying keeping the extra file on this disk.
- [ ] Unrun for the conversion — fresh saved edit, long actual inputs, sustained CUDA, high versus xhigh, larger final allowance, projector and draft. Reacquire by pin if a runtime change makes this competitive. The official Blackwell deployment remains a separate path. No promotion and no completed model-wide checklist.

The independently verified conversion was retired on 28 December. Free disk increased from 15,903,723,520 to 60,211,032,064 bytes before Muse allocation. [Retirement measurements](2026-12-28-tool-schema-cost.json)
