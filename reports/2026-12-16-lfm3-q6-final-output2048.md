# LFM3 Q6 file continuation at 2,048 output tokens

LFM3 1.7B Q6_K used all **2,048 output tokens** in **224.73 seconds** and
produced **zero visible answer characters**. The stream ended with `length`.
The final usage event and reconstructed response matched, including 7,654
reasoning characters and no visible text. The facts and citations are
ungraded. [Independent length-stop audit](2026-12-16-lfm3-q6-final-output2048-limit-audit.json)

| Output allowance | Time observed | Terminal | Visible final |
|---|---:|---|---|
| 1,024 | 110.26 s | Length | None |
| 1,536 | 189.65 s | Length | None |
| 2,048 | 224.73 s | Length | None |

The biggest request used the exact same 2,117-token rendering and six
archived source returns in the same 8K CPU slot, with 1.50 GiB peak
working set. No fresh source reads were part of this continuation.
The earlier 1,024- and 1,536-token attempts keep their separately recorded
deadlines. The new stream's first event appeared at 26.83 seconds and the
length terminal appeared at 224.73, within the 330-second request limit.
The owned Windows Job closed with the same monitored event inventory.

The larger allowance extended an answer already exhausting its budget in
reasoning. To measure a different condition, compare a bounded-reasoning
or explicitly final-only continuation against the frozen source files and
score it only when it returns complete visible output. The general file
and editor checklist remains open.

[Native evidence](2026-12-16-lfm3-q6-final-output2048-native.json)
· [Previous 1,536-token case](2026-12-16-lfm3-q6-final-output1536.md)
· [Ledger adoption](2026-12-16-lfm3-q6-final-output2048-adoption.json)
· [All configurations](2026-12-16-experiment-tables-lfm3-q6-final-output2048-v1/index.md)
