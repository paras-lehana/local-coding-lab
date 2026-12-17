# What happened before Continue lost the original question

**Five Qwen3.5-0.8B Q6 sessions kept asking for the same file after
receiving identical text or an identical error.** With the same opening
request, the 4K and 8K runs asked for a missing index nine and 33 times
respectively. Neither answered. A larger window kept the question in
scope longer without changing the next action.

We checked 22 actual model conversations, including three Inkling-2-Mini
Compact32 sessions previously reported separately. This is a secondary
analysis of recorded local inference. The [earlier 19-session table](2026-12-17-lantern-live-comparison.md)
remains intact. The later interrupted cold replays, synthetic client
controls and this analysis add no native scores.

## Same path, same tool content

We screened the scored portion of each session for three consecutive
single `read_file` requests with the same literal path. We found five
sessions and checked their complete private recordings. We verified the
request and response hashes, reconstructed each stream through its final
delimiter and matched each unique call ID and path to the next tool
result. The counts below require the **exact same returned UTF-8 text**
through the entire consecutive run. Separate tool calls have different IDs.

| Qwen3.5 Q6 condition | Repeated argument | Returned content | Identical reads | Calls after third | Later request time | Input tokens at third → last |
|---|---|---|---:|---:|---:|---:|
| 4K baseline, unchanged | `src/retry.py` | Implementation | 6 | 3 | 8.562 s | 1,779 → 2,253 |
| 4K link cue, unchanged | `docs/rules/index.md` | Read error | 9 | 6 | 11.906 s | 1,731 → 2,265 |
| 8K link cue, unchanged | `docs/rules/index.md` | Read error | 33 | 30 | 63.610 s | 1,731 → 4,401 |
| 4K link cue, rule absent | `docs/rules/index.md` | Explicit absence in the index | 10 | 7 | 12.001 s | 1,688 → 2,143 |
| 4K link cue, replacement rule | `.` | Invalid path error | 8 | 5 | 8.484 s | 1,875 → 2,245 |

Of 83 successful HTTP responses requesting a read, 66 belong to these
five sequences. **51 requests and 104.563 seconds** followed the third
identical result. These are observations of time spent. A different
action might take longer, and we did not measure the effect of a live
intervention. Four extra 8K requests lie beyond the original 32-call
grading limit. They are counted only in this diagnostic. Three HTTP 500
retries per session carried identical request hashes within that session
and no user message. They are excluded from both time and read counts.

The original user message was identical throughout every successful
request within each of these five recordings. The repeated behavior
was already present while the model could still see the task. The
question disappeared in the subsequent rejected requests. This order
matters when diagnosing a stalled editor.

## Interpretation by model

- **Qwen3.5-0.8B Q6.** An unchanged index can carry a real instruction
  or an error. The same repetition occurred with both. The 8K case grew
  from 1,731 to 4,401 rendered input tokens during the loop. The
  [previous matched test](2026-12-17-qwen35-q6-lantern-live-continue.md)
  measured CPU KV reservations of 25.5 and 51 MiB. Rendered length,
  reserved memory and useful progress are separate measurements.
- **Inkling-2-Mini Compact32.** All three sessions read both linked files.
  Two reached the governing policy in the required order. The 4K setting
  retained the question longer. Every session reached the 1,200-second
  window without a valid final answer. The last fully scored request
  can finish hundreds of seconds before a stalled turn ends.
  [Timing and checkpoint comparison](2026-12-17-inkling32-lantern-live-cache.md)
- **LFM3-1.7B.** Its QAD configuration still has the best assisted save
  here. The 5/5 file followed a separate Apply step and an operator
  rejected a later regression. The 8K finished conversation saved a
  4/5 implementation. Re-reading a file after a write is meaningful
  and must reset any repeated-read warning.
- **Qwen3-0.6B Q8.** Three short replies finished without verified file
  reads. They cannot establish whether the correct policy was used.

## How to use this finding

After three consecutive reads with the same literal argument and
identical returned content, flag the pattern for review. Confirm
whether the answer actually needs a different source, a valid
relative path, a saved edit or an explicit report of missing evidence.
Reset on a new user instruction, a write, a different path, a different
result or another operation. Never infer that an inaccessible source
does not exist. This is a retrospective warning threshold chosen after
looking at these examples. No automatic stop or editor change was applied.
A different sequence of paths could also loop.

## Expanded comparison

| Model family | Runs | Read both | Followed route | Finished | File changed | Full pass |
|---|---:|---:|---:|---:|---:|---:|
| LFM3-1.7B across three packs | 11 | 5 | 5 | 1 | 3 | 0 |
| Inkling-2-Mini Compact32 | 3 | 3 | 2 | 0 | 0 | 0 |
| Qwen3-0.6B Q8 | 3 | 0 | 0 | 3 | 0 | 0 |
| Qwen3.5-0.8B Q6 | 5 | 0 | 0 | 0 | 0 | 0 |

The [machine-readable table](2026-12-18-lantern-read-repetition-cohort.json)
retains each setup and file grade. A null repetition field means the
three-read screen did not select that run for the content audit. The
arms are uneven. Use the groups to locate failure modes. They cannot
estimate population success rates.

The [frozen worktrees](../benchmarks/plans/failed-read-v1.json) test an
unchanged policy, a missing primary with an authoritative replacement
and a missing rule with no replacement. A full pass requires both
linked instructions, correct routing, an answer within the original
turn, citation or explicit abstention and the correct file outcome.
Only the replacement arm authorizes an edit. A dash means no measured
isolated grade or time in that column. Use wall time when available.
Raw streaming attempts and final user-scoped turns are different.

Across **22** runs, **8** read both linked instructions, **7** followed the full policy route, **4** finished with the original user turn in scope and **3** changed the file. **0** met every recorded requirement.

| Model and weights | Slot | Setup | Policy | Turns | Wire s | Wall s | Route | Final | File | All |
|---|---:|---|---|---:|---:|---:|---|---|---|---|
| [Inkling-2-Mini Compact32](2026-12-17-inkling32-lantern-unchanged-live-continue.json) | 3,072 | Checkpoints off | unchanged | 4 | 1179.28 | 1200.02 | no | no | unchanged | no |
| [Inkling-2-Mini Compact32](2026-12-17-inkling32-lantern-checkpoint2-live-continue.json) | 3,072 | Two checkpoints | unchanged | 5 | 500.14 | 1200.02 | yes | no | unchanged | no |
| [Inkling-2-Mini Compact32](2026-12-17-inkling32-lantern-checkpoint2-4k-live-continue.json) | 4,096 | Two checkpoints | unchanged | 5 | 484.46 | 1200.02 | yes | no | unchanged | no |
| [LFM3-1.7B QAD Q4_0](2026-12-17-lfm3-qad-lantern-apply-role-control.json) | 4,096 | Apply control | recovered | 7 | 171.77 | — | yes | no | [5/5](2026-12-17-lfm3-qad-lantern-apply-role-control-grade.json) | no |
| [LFM3-1.7B QAD Q4_0](2026-12-17-lfm3-qad-lantern-apply-role-8k.json) | 8,192 | Apply control | recovered | 12 | 615.71 | 618.50 | yes | yes | [4/5](2026-12-17-lfm3-qad-lantern-apply-role-8k-grade.json) | no |
| [LFM3-1.7B QAD Q4_0](2026-12-17-lfm3-qad-lantern-relative-cue-live-continue.json) | 4,096 | Path cue | unchanged | 6 | 217.95 | — | yes | no | unchanged | no |
| [LFM3-1.7B QAD Q4_0](2026-12-17-lfm3-qad-lantern-relative-cue-recovered-live-continue.json) | 4,096 | Path cue | recovered | 7 | 189.79 | 1005.78 | yes | no | changed, ungraded | no |
| [LFM3-1.7B QAD Q4_0](2026-12-17-lfm3-qad-lantern-relative-cue-omitted-live-continue.json) | 4,096 | Path cue | omitted | 7 | 241.57 | 316.35 | yes | no | unchanged | no |
| [LFM3-1.7B Q6_K](2026-12-17-lfm3-q6-lantern-recovered-live-continue.json) | 4,096 | Path cue | recovered | 7 | 738.61 | 1202.54 | no | no | unchanged | no |
| [LFM3-1.7B Q4_K_M](2026-12-17-lfm3-lantern-rooted-read-live-continue.json) | 4,096 | Base | unchanged | 1 | 19.44 | — | no | no | unchanged | no |
| [LFM3-1.7B Q4_K_M](2026-12-17-lfm3-lantern-recovered-live-continue.json) | 4,096 | Base | recovered | 1 | 19.98 | — | no | no | unchanged | no |
| [LFM3-1.7B Q4_K_M](2026-12-17-lfm3-lantern-omitted-live-continue.json) | 4,096 | Base | omitted | 1 | 24.24 | — | no | no | unchanged | no |
| [LFM3-1.7B Q4_K_M](2026-12-17-lfm3-lantern-relative-cue-live-continue.json) | 4,096 | Path cue | unchanged | 1 | 21.84 | — | no | no | unchanged | no |
| [LFM3-1.7B QAD Q4_0](2026-12-17-lfm3-qad-lantern-rooted-read-live-continue.json) | 4,096 | Base | unchanged | 1 | 31.71 | — | no | no | unchanged | no |
| [Qwen3-0.6B Q8_0](2026-12-17-qwen3-lantern-unchanged-live-continue.json) | 16,384 | Base | unchanged | 1 | 21.63 | 21.95 | no | yes | unchanged | no |
| [Qwen3-0.6B Q8_0](2026-12-17-qwen3-lantern-recovered-live-continue.json) | 16,384 | Base | recovered | 1 | 19.06 | 19.28 | no | yes | unchanged | no |
| [Qwen3-0.6B Q8_0](2026-12-17-qwen3-lantern-omitted-live-continue.json) | 16,384 | Base | omitted | 1 | 19.98 | 20.21 | no | yes | unchanged | no |
| [Qwen3.5-0.8B Q6_K](2026-12-17-qwen35-q6-lantern-baseline-live-continue.json) | 4,096 | Base | unchanged | 9 | 47.26 | — | no | no | unchanged | no |
| [Qwen3.5-0.8B Q6_K](2026-12-17-qwen35-q6-lantern-link-cue-live-continue.json) | 4,096 | Link cue | unchanged | 12 | 43.46 | — | no | no | unchanged | no |
| [Qwen3.5-0.8B Q6_K](2026-12-17-qwen35-q6-lantern-link-cue-recovered-live-continue.json) | 4,096 | Link cue | recovered | 13 | 43.31 | — | no | no | unchanged | no |
| [Qwen3.5-0.8B Q6_K](2026-12-17-qwen35-q6-lantern-link-cue-omitted-live-continue.json) | 4,096 | Link cue | omitted | 13 | 43.39 | — | no | no | unchanged | no |
| [Qwen3.5-0.8B Q6_K](2026-12-17-qwen35-q6-lantern-link-cue-8k-live-continue.json) | 8,192 | Link cue | unchanged | 32 | 88.81 | — | no | no | unchanged | no |

## Reproduce

- `python -m scripts.compare_lantern_live --manifest benchmarks/plans/lantern-live-comparison-v2.json --check reports/2026-12-18-lantern-read-repetition.md`
- `python -m scripts.review_lantern_reads` verifies the public joins
  and recomputes repeated sequences from the [content digests](2026-12-18-lantern-read-repetition.json).
- `python -m unittest discover -s tests -p "test_lantern_reads.py"`
  checks stream completion, reply identity, changes, edits, cohort
  integrity and counts.
- With the original trusted local recording, append `--wire-dir PATH`
  and `--report BASENAME` to the second command. This also verifies
  each private body. The public material contains only digests and
  outcomes. It cannot independently recreate private responses.

[Manifest](../benchmarks/plans/lantern-live-comparison-v2.json) ·
[Read audit](../scripts/review_lantern_reads.py) ·
[Tests](../tests/test_lantern_reads.py)
