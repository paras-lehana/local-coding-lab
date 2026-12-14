# Qwen3 0.6B Q8 Indic format and output-cap controls

**JSON object mode fixed delivery in all five selected cases.** Exact
answers rose from zero raw passes to **2/5**. Those two replies already
contained correct values inside fences. The false/zero case, the known
health path and the inline precedence case still gave wrong values.
[Exact matched streams and grades](2026-12-14-qwen3-q8-indic-format-and-length.json)

| Only changed setting | Cases | Finished | Strict JSON | Result |
|---|---|---:|---:|---|
| JSON object mode | Five formerly fenced cases | 5/5 | 5/5 | Numerals and negation pass. The three factual misses persist. |
| Output cap from 64 to 192 | Literal identifiers and bilingual code | 2/2 | 0/2 | The identifiers appear in formatted prose. The code is identical to the prior draft, including its failed `None` default. |

The exact prompts, Q8 weights, CPU runtime, 2K slot, thinking setting,
seed and 12-second deadline were held fixed. The translation case sat out
this replay. Its baseline outcome remains separate.
[Eight-case baseline](2026-12-14-qwen3-q8-indic-during-bolt-vision.md)

The first follow-up deferred before load at **4.202 GiB** available RAM.
The second used 192 MiB of additional startup headroom and admitted at
**4.456 GiB** on the same **4.25 GiB** model load floor. The CPU Job closed
empty in **33.109 s**, preserved all 25 Windows stopping records and
restored Bolt's observer. Both controls are separate sealed ledger rows.
[Canonical adoption](2026-12-14-qwen3-q8-indic-controls-canonical-adoption.json)
