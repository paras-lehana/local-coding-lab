# Frozen coding response delivery and thinking budgets

13 December 2026 ? RTX 3080 Windows lab ? original native streams

Replayed all **156 original streams** across **13 deployment settings**. The replay matched the request and response SHA-256 pins and independently reconstructed final text, reasoning text, stop reasons, usage and timing counters. The fixture grades come from the archived coverage review. There were **141** visible starts, **121** visible answers ending normally, **114** complete isolated verdicts and **8** full passes. These are original runs, with zero new inference requests. [Per-task evidence and stream hashes](2026-12-13-frozen-coding-visible-delivery.json) ? [Frozen coverage and grade sources](2026-12-13-coherent-frozen-coding-coverage.md)

The time starts when the collector sends the request and excludes model startup. First answer means the first nonblank final-channel fragment. Complete means a nonblank answer and a normal stop. Medians include only observed first text or observed completion as appropriate. The full grading column counts answers that reached every frozen check and the pass column counts answers that passed every check. Partial and unscored deliveries remain visible in the individual rows. All twelve task requests are represented for each profile.

| Native deployment | Started | Completed | Complete within 60 s | Median first answer, s | Median completed, s | Fully graded | Passed all |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3 1.7B Q6 ? GPU16K ? thinking off | 12 | 12 | 12 | 0.094 | 1.62 | 12 | 0 |
| Qwen3 1.7B Q6 ? GPU16K ? 512 reasoning ceiling | 12 | 10 | 10 | 2.09 | 3.31 | 9 | 0 |
| Qwen3 1.7B Q6 ? GPU16K ? uncapped reasoning | 0 | 0 | 0 | ? | ? | 0 | 0 |
| Qwen3 4B Instruct Q6 ? GPU16K | 12 | 12 | 12 | 0.163 | 2.98 | 12 | 0 |
| Qwen3.5 4B Q6 ? CPU4K ? thinking off | 12 | 10 | 2 | 5.20 | 118.35 | 9 | 0 |
| Qwen3.5 4B Q6 ? GPU33 4K ? thinking off | 12 | 10 | 10 | 0.281 | 13.73 | 10 | 1 |
| Qwen2.5-Coder 7B Q4 ? GPU5 16K | 12 | 12 | 5 | 7.12 | 62.13 | 12 | 0 |
| Qwen3.5 0.8B Q8 ? CPU16K | 12 | 9 | 8 | 1.33 | 25.06 | 8 | 0 |
| Qwen3.5 2B Q6 ? GPU25 16K | 12 | 11 | 11 | 0.226 | 5.89 | 10 | 0 |
| Dhir 2B Q4 ? CPU4K ? stock repack | 12 | 12 | 12 | 1.23 | 19.11 | 12 | 0 |
| Dhir 2B Q4 ? CPU4K ? no repack | 12 | 12 | 12 | 1.38 | 17.00 | 11 | 0 |
| Qwen4 35B Q4 ? four GPU expert layers ? default high | 9 | 8 | 0 | 316.48 | 397.10 | 7 | 7 |
| LFM3 1.7B Q4 ? CPU8K ? thinking off | 12 | 3 | 3 | 1.56 | 42.17 | 2 | 0 |

## What the controls establish

- **Qwen3 1.7B Q6.** All three runs use the same weight and runtime, GPU29, 16K f16 K/V, the same 2,048-token total output ceiling and the same sampler. The two thinking-enabled groups use the identical server profile. Their request-level difference is the 512-token reasoning ceiling. The uncapped group exhausted the total output ceiling in every task after 8.16?8.42 seconds, with no answer text. The ceiling restored first answer text in 12/12 and a complete answer in 10/12. Thinking off gave 12/12 complete answers. All three arms achieved zero complete task passes, with different numbers of actual verdicts. Changing thinking off also changes the template that the model sees. This control shows that the 512-token setting rescues delivery for this model and output limit. It provides no evidence of improved coding correctness.
- **Dhir 2B Q4.** The twelve paired requests match on weight, runtime, settings and inputs. The launch difference is `--no-repack`. Removing repacking increased decode throughput on ten requests, from a median of 11.79 to 12.64 tok/s, and shortened seven complete requests. Both profiles delivered 12/12. Neither produced a full passing fixture result. These two runs do not measure between-run timing variability or any change to long-context capacity.
- **Qwen4 35B Q4.** This default-high profile had the most full passes among these 13 deployments. Six answers completed within ten minutes and eight within twenty. CSV streaming, the multi-file invoice, and JavaScript worker pool exhausted the 3,072-token total cap without visible text. JavaScript merge began answering at 566.50 seconds but ended at the cap. The later matched Qwen4 ceiling study has separate settings and outcomes. [Targeted effort and cap controls](2026-12-13-qwen4-q4-matched-reasoning-ceiling-review.json)
- **LFM3 1.7B Q4.** Every task began responding within 60 seconds, yet nine reached the 3,072-token ceiling before a normal stop. First text is an insufficient admission criterion for file-heavy coding. Report all-request delivery, fixture pass coverage and cold/warm IDE results alongside the first visible response.

The runtime exposed total completion-token counts and separate reasoning text on 36 requests. It supplied no native reasoning-token denominator on these streams. As a result, the report uses the configured ceilings and observed reasoning channel and leaves native reasoning token counts empty. The Qwen4 sample uses a different output limit and native deployment from the compact models. These are descriptive cohorts, with a separate control for attribution. No live VS Code behavior, long-context reliability, higher-quant quality or post-restart stability was measured in this replay.
