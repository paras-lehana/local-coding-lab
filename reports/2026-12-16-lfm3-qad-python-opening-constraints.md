# LFM3 QAD · a structured reply can still contain invalid Python

The native JSON-schema constraint removed the echoed filename and led to
a completed JSON reply in **38.06 s**. The returned Python stopped after
comments inside an `else` branch. The parser reported a missing indented
block on line 17. The code could not reach any of the six behavior tests.

| Output constraint | Observed result |
|---|---|
| Original JSON schema and explicit source-only cue | Valid JSON with an echoed filename. The original buggy function followed it and failed to load with `NameError`. |
| Direct GBNF grammar with a Python opening | The server streamed reasoning, then returned HTTP 500 with an empty grammar stack at 19.20 s. No usable final. |
| Python opening in the native JSON schema | Valid JSON and a `def` opening, with no filename prefix. The 17-line Python response stopped naturally after 445 generated tokens, including reasoning. It failed syntax review. |

The controls used the same QAD Q4_0 weights, 548 rendered tokens, 128-token
reasoning budget, 2,048-token output allowance and 1.25 GiB working-set
cap in one 4K CPU slot. The closed runs preserved the exact input tokens
and the monitored Windows event history. Preserve both constraints as
diagnostics. Require valid syntax and an executable patch before giving
the model credit for applying all four source documents.

[Exact comparison and receipts](2026-12-16-lfm3-qad-python-opening-constraints.json)
· [Native schema response and syntax review](2026-12-16-lfm3-qad-four-source-schema-python-start-native.json)
· [Previous source-only cue](2026-12-16-lfm3-qad-four-source-schema.md)
