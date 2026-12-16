# Qwen3.5 0.8B Q4 stayed at three facts with citation constraints

Qwen3.5 returned only permitted paths, but cited the runtime defaults
for every field. Its score remained **3/9 facts and 1/8 grounded
citations**. The absent API key correctly had a null value and an
incorrect citation. It continued to omit `AGENTS.md` from the claimed
inventory and used defaults in place of the active overrides.

| Literal tool history | Input tokens | Output tokens | First visible text | Total time | Facts | Grounded citations |
|---|---:|---:|---:|---:|---:|---:|
| Unrestricted citation strings | 2,675 | 605 | 22.21 s | 34.78 s | 3/9 | 1/8 |
| Six paths, with null allowed for the key | 2,675 | 609 | 22.60 s | 35.65 s | 3/9 | 1/8 |

The original decoded file messages, rendered prompt and token IDs
matched the Qwen3.5 control. Only the nine citation vocabulary lists
changed. The Qwen and LFM3 constrained requests differ only in model
name. Their native rendered prompts differ by tokenizer and template.
On its own constrained arm LFM3 QAD reached 9/9 facts and 1/8
citations in 74.71 seconds. Both models satisfied the native path
vocabulary and failed the complete original contract.

A 4K CPU slot used F16 K/V, seed 73, 256 verified reasoning tokens and
a 1,024-token output cap. The scored reply stopped naturally at
0.689 GiB peak resident. The owned job closed with unchanged event
records and the weighted observer resumed. No new file read or edit
was performed. These results apply to the supplied six-file history.

[Native evidence](2026-12-16-qwen35-q4-six-source-citation-enum-native.json)
? [Unrestricted literal baseline](2026-12-16-qwen35-q4-six-source-unicode-native.md)
? [LFM3 constrained arm](2026-12-16-lfm3-qad-six-source-citation-enum-native.md)
? [Tables](2026-12-16-experiment-tables-qwen35-q4-six-source-citation-enum-v1/index.md)
? [Adoption](2026-12-16-qwen35-q4-six-source-citation-enum-adoption.json)
