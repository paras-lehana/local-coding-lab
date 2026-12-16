# Typed JSON gives LFM3 QAD a file answer, with 2 of 9 facts

The native JSON schema prevented the visible tool detour and
produced a parseable object. Only **2/9 facts** and **1/8 grounded
citations** were correct. The final inventory listed the six supplied
paths in read order and failed the required sorted order. This
continuation used earlier verified tool results. It performed zero
new reads.
[Native response, settings and exact rubric counts](2026-12-16-lfm3-qad-six-source-typed-final-native.json)

| Same six-source history | Wall time | Native result | Facts | Citations |
|---|---:|---|---:|---:|
| Tools available | 57.33 s | Irrelevant lookup request | Unscored | Unscored |
| Final-only tool choice | 57.64 s | Same lookup as literal markup | Unscored | Unscored |
| Final-only with native typed JSON | 76.41 s | Parseable JSON, wrong values and inventory order | 2/9 | 1/8 |

All three used **2,440 input tokens**, the same 4K CPU profile and
verified **256-token reasoning budget**. The typed case generated
537 tokens and first visible content arrived at **56.60 s**. Its Job
closed normally, with matching monitored event records and a fresh
weighted admission sample.

Several typed fields contained fragments of escaped text or reasoning
instead of the values from the supplied files. It also returned
negative retries and timeout values. It honored the deletion restriction
and returned null for the absent key. The schema enforces the JSON
object shape and types. It leaves the model responsible for evidence
and values.

The next replay uses literal Unicode in three of the historical tool
results. It verifies that the decoded JSON objects, source bodies and
file paths are identical. This tests whether encoding affected the
answer independently of the model weights, schema and reasoning budget.
[Unrestricted continuation](2026-12-16-lfm3-qad-six-source-continuation-native.md)
· [Final-only continuation](2026-12-16-lfm3-qad-six-source-final-only-native.md)
· [Tables](2026-12-16-experiment-tables-lfm3-qad-six-source-typed-final-v1/index.md) · [Adoption](2026-12-16-lfm3-qad-six-source-typed-final-adoption.json)

The Unicode-only follow-up verified the same decoded values in all six
tool results. Available memory fell below its reviewed entry floor after
the observer claimed the slot. The worker exited before native review
and the weighted observer resumed. The Unicode accuracy comparison
remains open. The compact Qwen3.5 Q4 checkpoint has the next matching
typed continuation at its own reviewed memory floor.
[Prelaunch receipt](2026-12-16-lfm3-qad-six-source-unicode-admission.json)
