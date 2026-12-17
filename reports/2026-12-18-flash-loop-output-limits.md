# Flash-Next's second pass helped most when the first one ran out of tokens

**On LiveCodeBench, 17 of 18 newly correct answers came from tasks
where the stock run hit 65,536 output tokens.** Across that suite the
two-pass variant recovered 18 answers and lost four. Among the 144
tasks both variants finished normally, the two-pass variant gained
one and lost three. A second pass is worth testing on long, unfinished
coding answers. I would keep the ordinary one-pass model for direct
code until a local comparison supports a change.

These are **publisher results recounted from 1,462 item records**.
We ran no inference and executed none of the generated programs.
The five suites include two settings of HumanEval+, so 731 paired
observations should not be read as 731 unique problems. The reported
FP8 evaluation used an NVIDIA H200 and vLLM 0.34.0. It supplies no
RTX 3080 timing or Windows compatibility result.

## Same item, different outcome

A win means the publisher marked the original wrong and the two-pass
answer correct. A loss is the reverse. T1 is stock. T2 uses the
original learned adapter to repeat layers 16 through 31 with zero
contrast adjustment. Keep the later merged variant separate.

| Suite | Pairs | Passes T1 → T2 | Hit limit T1 → T2 | Wins / losses | Both finished | Wins / losses when both finished |
|---|---:|---:|---:|---:|---:|---:|
| LiveCodeBench v6 | 175 | 136 → 150 | 30 → 11 | 18 / 4 | 144 | 1 / 3 |
| GPQA Diamond | 198 | 181 → 181 | 6 → 4 | 5 / 5 | 191 | 4 / 5 |
| AIME 2025 | 30 | 29 → 28 | 1 → 1 | 0 / 1 | 29 | 0 / 1 |
| HumanEval+ thinking | 164 | 135 → 136 | 0 → 0 | 5 / 4 | 164 | 5 / 4 |
| HumanEval+ direct | 164 | 138 → 131 | 0 → 0 | 1 / 8 | 164 | 1 / 8 |
| **All** | **731** | **619 → 626** | **37 → 16** | **29 / 22** | **692** | **11 / 21** |

| Stock ended | Two passes ended | Pairs | Correct T1 → T2 | Net change |
|---|---|---:|---:|---:|
| Normally | Normally | 692 | 617 → 607 | −10 |
| At limit | Normally | 23 | 0 → 18 | +18 |
| Normally | At limit | 2 | 2 → 1 | −1 |
| At limit | At limit | 14 | 0 → 0 | 0 |

The 39 pairs with at least one limit event contributed **+17**.
The other 692 contributed **−10**, giving **+7** overall. One capped
GPQA answer still earned credit. Counting every length stop as a
failed answer would change the result. The two passes can themselves
change how long the answer is. Selecting only completed pairs after
the experiment does not isolate the effect of the adapter on reasoning.
A longer baseline run on the same problems is a necessary control.

## Why the token saving did not translate to equal time savings

The recorded total fell from 8,099,925 to 5,327,600 output tokens
(34.2% fewer). Summed suite times fell from 13,455.88 to 13,175.37
seconds (2.1% less). Direct HumanEval+ used 12% fewer tokens and took
60.9% longer. Its thinking counterpart took 74.3% longer. The extra
computation per token can outweigh a shorter answer. These are whole
suite times. There is no per-task latency or time-to-first-word estimate.

There is a reproducibility issue. The [pinned model card](https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next/blob/9e1acb67fc6909cb568a539173da19e24df133e8/README.md)
describes sampling for thinking with temperature 1.0, top-p 0.95
and top-k 20, plus greedy direct generation. The [scoreboard](https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next/blob/9e1acb67fc6909cb568a539173da19e24df133e8/scoreboard.json)
describes the paired run as greedy. Per-item rows identify the pass
count and omega but do not resolve the decoding discrepancy. Treat
this as one recorded comparison. Neither statistical certainty nor a
specific local speedup follows.

## What to try on this PC

1. After a changed-condition hardware qualification, verify the exact
   Windows engine, compatible Flash-Next weights, original adapter
   hash and sidecar. Keep a clean stock condition and an adapter-loaded
   T1 control. Verify the effective pass count. Compare T2 with the
   same weights, template, sampling and draft state. Keep the
   [merged variant](2026-12-11-flash-loop-adapter-pinned-preflight.json)
   on a separate row.
2. Preselect tasks before seeing outcomes. Include direct code,
   instruction-heavy multi-file work, a known slow answer, a changed
   rule with a real saved patch and a case with an absent source.
   Compare all cases with the same answer allowance and the original
   1,200-second cutoff. Do not change output limits based on which
   arm is winning.
3. For a separate diagnostic repeat both arms at the higher supported
   allowance. Keep sufficient unused context for each answer. Identify
   output length, context exhaustion, editor cancellation, failed
   retrieval, transport failure and wall timeout independently. Report
   counts and exact grades for every case, even a capped correct one.
4. Record first visible output, prompt evaluation, tokens, total time,
   instruction citations, actual disk revision and isolated tests.
   Require a measurable improvement on held-out saved code before
   promoting T2. Do not apply this adapter to Qwen4-35B-A3B or treat it
   as a general reasoning slider.

## Recount the evidence

[Public item files](https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next/tree/9e1acb67fc6909cb568a539173da19e24df133e8/eval_flash_full) ·
[Source hashes and full counts](2026-12-18-flash-loop-output-limits.json) ·
[Verifier](../scripts/review_flash_loop_limits.py) ·
[Tests](../tests/test_flash_loop_limits.py)

The first command checks the stored tables. The second reads about
45 MB of pinned data into memory. It checks SHA-256, pairs items using
the suite and unique integer index, checks each arm's summary and
recomputes the published totals and finish groups. The publisher's
pass labels are used directly. An item index does not prove the
underlying prompt was byte-identical. No prompts or generations are
redistributed. A local folder with the twelve files by basename can
be used with `--directory` instead of `--fetch`.

```powershell
python -m scripts.review_flash_loop_limits
python -m scripts.review_flash_loop_limits --fetch
python -m unittest discover -s tests -p "test_flash_loop_limits.py"
```
