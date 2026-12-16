# A 128-token reasoning cap exposes LFM3 Q6's analysis

The native reasoning cap activated and forced the end of the hidden reasoning
sequence. LFM3 Q6_K then continued its analysis in the visible response until
the **1,024-token overall output limit**. It produced **3,126 visible
characters** and never returned the requested JSON object.

| Final continuation | Hidden reasoning characters | Visible characters | First visible text | Total time |
|---|---:|---:|---:|---:|
| Original format, uncapped reasoning | 3,815 | 0 | | 110.26 s |
| Explicit reasoning format and control, uncapped | 3,815 | 0 | | 107.08 s |
| Same controls with 128 reasoning tokens | 568 | 3,126 | 36.18 s | 111.35 s |

All three native renders matched the original **2,117 input tokens**. Each
replayed the same six previously verified tool returns with zero cached input
tokens and no new reads. All three ended with `length`, so no final-answer
grades were assigned. The capped text quoted a task instruction and continued
working through precedence and Unicode when it stopped. Windows event history
was unchanged over the scope. The server peaked at 1.50 GiB working set,
with at least 3.26 GiB physical RAM and 5.07 GiB commit available. The weighted
queue resumed after the owned process exited.

For this model, first visible text can be misleading as a completion metric.
The next comparison changes only the overall output allowance on the uncapped
control. A separate typed-response arm can check whether the model delivers a
complete, correctly cited object under the same verified reasoning cap.

[Native continuation evidence](2026-12-16-lfm3-q6-final-budget-native.json)
· [Original live tool reads](2026-12-16-lfm3-q6-bounded-real-files.md)
· [Experiment tables](2026-12-16-experiment-tables-lfm3-q6-final-budget-v1/index.md)
· [Ledger adoption](2026-12-16-lfm3-q6-final-budget-adoption.json)
