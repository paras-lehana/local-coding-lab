# Inkling Compact32 linked-file reasoning controls

With a 32-token per-block reasoning budget, Compact32 answered the
six-file fixture and recovered **7/9 facts** and **6/8 grounded
citations**. The original 128-token budget with twice the output
allowance spent much longer reasoning and stopped partway through its
answer. This matched pair favors reducing per-block effort for this
specific 3K task.

| Typed request | Finish | Generated tokens | First visible text | Wall time | Visible characters | Facts / citations |
|---|---|---:|---:|---:|---:|---|
| 128 reasoning, 384 output | Length | 384 | — | 481.77 s | 0 | Ungraded |
| 32 reasoning, 384 output | Stop | 375 | 294.66 s | 491.53 s | 751 | 7/9 and 6/8 |
| 128 reasoning, 768 output | Length | 768 | 632.88 s | 692.64 s | 220 | Ungraded |

Both controls used the identical rendered 1,796-token prompt and
same 3K CPU profile. The lower budget forced one reasoning exit and
had zero reactivations. The larger output control recorded five
forced exits and four reactivations. Its 220 visible characters came
after over ten minutes and did not form a complete answer.

The completed answer passed the requested JSON schema. It changed
the two exact Devanagari values for `cache_dir` and `hindi_status`, so
those assertions and their grounded citations failed. It listed all six
paths in a different order from the benchmark's exact inventory. The
separate frozen inventory check failed. It correctly left both the
absent value and its citation null. This case supplies the six file
bodies and grades the final answer. Live file discovery and saved edits
still require their own checks.

The owned Job closed with unchanged monitored Windows event history.
The next observer measured 8.10 GiB available RAM and 11.83 GiB available
commit at selection. Qwen4's pending editor profile needs 10 GiB and
12 GiB respectively. Bonsai's matched extended plain-decoding run
qualified using the lighter profile and reached native prefill on the
same 164-token frozen cache prompt used by the earlier MTP run. The
user apps stayed open.

[Native evidence and frozen grade](2026-12-17-inkling32-linked-budget-output-controls-native.json) ·
[Entry and handoff order](2026-12-17-after-inkling-linked-controls-registration.md) ·
[Matrix adoption](2026-12-17-inkling32-linked-budget-output-controls-adoption.json)
