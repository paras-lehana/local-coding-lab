# Where the six-file workflow runs out of time or output

Six of the eight reviewed deployments sent all six required file bodies
to the model and delivered zero visible answer characters. LFM3 used its
entire 1,024-token output allowance in reasoning. GPT-OSS low and medium
spent part of the remaining deadline on additional tool searches. The
next LFM3 comparison targets final-token allocation. The next GPT-OSS
comparison targets tool calls after full source delivery.
[Request and stream evidence](2026-12-15-six-file-completion-after-source-delivery.json)

## Matched settings and outcomes

Source time is the sum of completed wire durations before the first
request carrying the six verified files. It excludes controller gaps.
Search time includes only completed `search_tools` turns after that
boundary. For GPT-OSS the remaining stream ended at the deadline.

| Deployment | Exact files in last request | Source time | Later search time | Last generation |
|---|---:|---:|---:|---|
| LFM3 1.7B Q4, eager-3 | 6/6 | 66.73 s | 0 s | 1,024 tokens, 3,244 reasoning characters, no visible text |
| LFM3 1.7B Q4, eager-16 | 6/6 | 102.75 s | 0 s | 1,024 tokens, 3,886 reasoning characters, no visible text |
| LFM3 1.7B Q4, deferred-3 | 6/6 | 132.36 s | 0 s | 1,024 tokens, 3,987 reasoning characters, no visible text |
| LFM3 1.7B Q4, deferred-16 | 6/6 | 127.58 s | 0 s | 1,024 tokens, 3,987 reasoning characters, no visible text |
| GPT-OSS 20B MXFP4, low | 6/6 | 744.31 s | 285.69 s, one search | Deadline, 489 reasoning characters, no visible text |
| GPT-OSS 20B MXFP4, medium | 6/6 | 748.91 s | 207.20 s, three searches | Deadline, 757 reasoning characters, no visible text |
| GPT-OSS 20B MXFP4, high | 3/6 | — | — | Deadline, 163 reasoning characters, no visible text |
| Qwen3 0.6B Q8_0 | 5/6 | — | — | Completed, 3/9 facts and 0/8 grounded citations |

The GPT-OSS high-effort report lists **two files in completed turns**.
The fourth request added the exact `.claude/CLAUDE.md` return and its
archived stream emitted reasoning. The stream had no finish marker or
complete usage, so the third file receives credit only in the captured
request count. Low and medium each had enough information to attempt a
final at the boundary. Their observed search durations measure time
spent there. They leave the final quality and latency of a tool-free
request open. [Original effort comparison](2026-12-12-gpt-oss-harmony-file-efforts-terminal.json)

## Implications for the resumed runs

- **LFM3.** Use eager-3 for the next matched file comparison. It reached
  exact source delivery first among the four observed catalogs. Keep the
  original file calls fixed and apply **256 reasoning tokens** or a
  **2,048-token total output allowance** only after the sixth verified
  return. Both controls left all **56** earlier request-and-setting
  combinations unchanged. All **8** eligible
  controls changed the intended field alone. All **16** controls with
  a missing or altered return kept the baseline. [Existing native queue](2026-12-13-lfm3-final-budget-activation-queue.json)
- **GPT-OSS.** Test the final-only arm after confirmed source delivery
  against the original catalog at the same effort, input bytes and
  deadline. A prior native no-catalog attempt retained the exact six
  archived returns but reached its 3 GiB RAM stop with zero stream
  events. The complete final and correctness comparison are still
  due. Requiring more effort on every tool turn would leave the earlier
  high-effort source-delivery failure unresolved. [Earlier matched attempt](2026-12-12-gpt-oss-harmony-post-read-pair-verified.json)

The replay matched 55 completed request and stream pairs and three
partial GPT-OSS streams to their original pins. Qwen3's terminal request
and visible text also matched its prior report. The exact source checks bound returned bodies
to their original calls in each request. The 18 existing file-probe tests
passed. This work used zero new generation requests and adds no quality
score for incomplete replies. [Qwen3 reference](2026-12-10-qwen3-06b-q8-cpu4k-six-file-grounding.json)
