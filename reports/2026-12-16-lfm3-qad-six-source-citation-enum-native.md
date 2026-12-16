# Valid citation paths did not improve LFM3 QAD's source attribution

Restricting citation strings to the six actual paths produced **9/9
allowed citation-field values**. The original grounding score stayed at
**1/8**, with **9/9 facts** in both arms. The model named the Copilot
instructions for seven fields, including the one supported deletion
rule. It used the Claude router for the Hindi status and for the
absent API key citation, which needed JSON null.

| Citation format | Prompt tokens | Output tokens | First visible text | Final time | Facts | Grounded citations | API-key absence cited correctly |
|---|---:|---:|---:|---:|---:|---:|---|
| Any string, with null for the key | 2,400 | 542 | 56.28 s | 74.76 s | 9/9 | 1/8 | Yes |
| Six permitted paths, with null allowed for the key | 2,400 | 545 | 56.21 s | 74.71 s | 9/9 | 1/8 | No |

The request changed only the nine citation vocabulary lists. All six
tool-result strings, rendered bytes and token IDs exactly match the
literal Unicode control. A fresh single CPU slot used F16 K/V, seed
73, a 1,024-token output cap and a native 256-token reasoning budget.
The native stream recorded the grammar with all six permitted paths.
Its SHA-256 is
`6fed0d64420cb08e5a2d5339ef507eb50648ae1641f67e931a1c51fc9343cd21`.
The job finished naturally with 1.136 GiB peak resident memory.
The weighted observer resumed sampling after the job closed.

Both raw answers failed the full contract. The new arm cited the key
despite reporting a null key value and retained an unsorted inventory.
The original grade uses the unmodified reply and the original rubric.
This experiment replayed six already delivered fixture files with zero
new tool requests or file reads.

The next paired control changes one override tool result from success
to an explicit read error. Both arms use the same instructions and
allow null for effective values made unresolved by a failed override.
The known path remains allowed so a fabricated citation can still be
detected.

[Native evidence](2026-12-16-lfm3-qad-six-source-citation-enum-native.json)
? [Literal Unicode baseline](2026-12-16-lfm3-qad-six-source-unicode-native.md)
? [Tables](2026-12-16-experiment-tables-lfm3-qad-six-source-citation-enum-v1/index.md)
? [Adoption](2026-12-16-lfm3-qad-six-source-citation-enum-adoption.json)
