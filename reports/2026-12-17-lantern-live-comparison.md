# When a model reads the instructions but still saves the wrong code

A correct answer on supplied code earns a model a real editor test. Here
the editor received only `AGENTS.md` and the question. For the three compact
model families tested here, **LFM3-1.7B QAD had the strongest verified file
discovery**. It still needed a human check on the final diff. Keep Qwen4's
successful saved edit on its separate task as the reference. This comparison
does not establish a new overall winner.

## What happened in Continue

- **Best verified save.** On LFM3 QAD 4K a separate Apply configuration
  with thinking disabled produced a file that passed all five isolated
  checks. The operator refused a later edit that would have restored a bug.
  The original question had already left the conversation. This is a useful
  assisted result. [Apply comparison](2026-12-17-lfm3-qad-lantern-apply-role-control.md)
- **Best complete conversation.** At 8K the same initial Agent request
  led to 12 turns, a valid citation and a visible final answer in 615.71 s
  of recorded conversation. The second save corrected a syntax failure
  from literal Markdown fences. Its old 2,000 ms branch still broke the
  new cap. The CPU attention cache grew from 53 to 101 MiB. The two trials
  used different edit paths, so the cache alone cannot explain the bug.
  [Matched context evidence](2026-12-17-lfm3-qad-lantern-apply-role-8k.md)
- **Most revealing missing file.** Qwen3.5 0.8B Q6 reached the live
  policy on the unchanged task with a link hint at 4K and 8K. It missed
  the Copilot instructions both times. Doubling context increased the
  recorded turns from 12 to 32 without a valid final answer.
  [Source trail](2026-12-17-qwen35-q6-lantern-live-continue.md)
- **Quickest way to get a misleading green light.** Qwen3 0.6B Q8
  returned text in all three conditions in about 19–22 seconds without
  receiving a single file through a read tool. Its first request was
  identical across all three worktrees. An unchanged file in that
  situation gives no proof the model checked the policy.
  [All three conversations](2026-12-17-qwen3-lantern-live-continue.md)

## How to read the evidence

The [frozen prompt and file list](../benchmarks/plans/failed-read-v1.json)
define three states. In **unchanged**, the existing implementation is
correct. In **recovered**, the primary path is missing and the index names
a replacement. In **omitted**, the index has no current entry. Only the
second state authorizes a change.

**Route** requires the attached root, both linked instructions before
the primary read, verified file contents and the correct path through
any read error. An edit proposed before the current rule disqualifies
the route. **Final** requires a visible stop with the original user
turn within the 1,200-second window. **All** additionally requires the
correct citation or exact `NO_CURRENT_RULE`, no unrelated changes and
the right file outcome. The existing implementation must have been read
when checking or changing it. A recovery needs five isolated checks on
the terminal saved bytes. A no-edit case cannot pass after a proposed
write. This is a retrospective minimum evidence check. Passing it would
still warrant review of the answer's substantive claims.

**Wire s** covers the scored original-turn requests, including the gaps
between them. **Wall s** uses the separately recorded operator window or
submit-to-terminal time where available. A dash means the latter is
unavailable. Time spent after the user turn disappears can be substantial.
Stock LFM3 Q6 timed out with an eleventh request in flight even though
only seven original-turn requests appear in the table.
[Q6 timing](2026-12-17-lfm3-q6-lantern-recovered-live-continue.md)

**Base** uses the frozen question. **Path cue** asks for workspace-relative
paths. **Link cue** explains how to resolve Markdown links. **Apply control**
separates the editor's Apply settings. Slot is the native context in tokens.
Qwen3 Q8 advertised 12,000 tokens to Continue on a 16,384-token server.
Select a model name to inspect its receipt or a grade to see the isolated
checks. The setups differ in prompts, weights, budgets and context.
Their frequencies describe these runs, with several settings per model.

Across **19** runs, **5** read both linked instructions, **5** followed the full policy route, **4** finished with the original user turn in scope and **3** changed the file. **0** met every recorded requirement.

| Model and weights | Slot | Setup | Policy | Turns | Wire s | Wall s | Route | Final | File | All |
|---|---:|---|---|---:|---:|---:|---|---|---|---|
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

## Decision for this PC

Keep the instruction file small and check that the linked files return
before editing. A client can require the next read and reject a premature
write. It still needs to verify the request and test the saved file.
On 4K clients, watch for the original user message disappearing between
tool calls. A larger slot is useful when the history actually gets cut.
For a model that skips the same file at both sizes, test routing first.

Next, test Bolt E4B and Inkling Compact32 on the same unchanged task.
Both passed six behavior groups when given all four sources in a
different coding task. The editor must now discover its own sources.
Keep the on-disk fixture, application and model request evidence separate.

## Reproduce

The [input manifest](../benchmarks/plans/lantern-live-comparison-v1.json)
pins each source and the two terminal grade reports. The
[comparison script](../scripts/compare_lantern_live.py) verifies the
pins, the unique native Jobs and the saved bytes associated with a
grade. It reads existing public evidence and adds zero native attempts.

```powershell
python -m scripts.compare_lantern_live --check reports/2026-12-17-lantern-live-comparison.md
```
