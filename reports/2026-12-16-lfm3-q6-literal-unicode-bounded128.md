# LFM3 Q6 with literal Unicode in the six-file history

Literal Unicode shortened the active prompt by **40 tokens** and let
the model discuss the actual Hindi values. The reply still stopped
at **2,048 output tokens** while listing the files it had read. It
never delivered the requested JSON, so the original fact and citation
grades stay unset.

| Tool-result text | Active input | First visible text | Whole reply | Visible characters |
|---|---:|---:|---:|---:|
| Escaped Unicode | 2,117 | 37.29 s | 212.12 s | 6,575 |
| Literal Unicode | 2,077 | 37.21 s | 213.95 s | 7,534 |

The native template contained all six tool-result strings. An independent
check compared the decoded JSON values and found the three changed
strings carried exactly the same file data. Both requests used an 8K
CPU slot, fresh input, a 128-token reasoning limit and the 2,048-token
output cap. Native logs confirmed reasoning ended at the imposed limit.
The visible text kept analyzing the task through the length terminal.
Both Windows Jobs closed with unchanged monitored event inventories.
[Native case](2026-12-16-lfm3-q6-literal-unicode-bounded128-native.json)
[Independent stream check](2026-12-16-lfm3-q6-literal-unicode-bounded128-stream-audit.json)

On the literal input, test a typed JSON response format at the same
settings next. Compare natural completion and the strict original
rubric. The QAD sibling's previous 9/9 fact result used that format.
A syntax constraint still leaves source attribution and the exact
read inventory to test.
[QAD source comparison](2026-12-16-lfm3-qad-six-source-unicode-native.md)
[Escaped Q6 control](2026-12-16-lfm3-q6-bounded128-final2048.md)
[Ledger adoption](2026-12-16-lfm3-q6-literal-unicode-bounded128-adoption.json)
[All configurations](2026-12-16-experiment-tables-lfm3-q6-literal-unicode-bounded128-v1/index.md)
