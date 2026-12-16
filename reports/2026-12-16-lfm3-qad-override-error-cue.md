# LFM3 QAD checks the override tool result

The cue improved unknown handling after a failed read from **1/7 to 4/7
required null values**. Exact null citations stayed at **0/7**. On a
successful read, the cue reduced **9/9 facts and 7/8 grounded citations**
to **3/9 and 1/8**. Both new replies completed. The cue is unsuitable as
a default for the two cases.

| Override result | Original wording | With status cue | Final time |
|---|---|---|---|
| Read succeeded | 9/9 facts, 7/8 grounded citations | 3/9 facts, 1/8 grounded citations | 77.36 to 85.59 s |
| Read failed | 1/7 required null values, 0/7 null citations | 4/7 required null values, 0/7 null citations | 75.18 to 75.93 s |

After the failed read, both replies left the Hindi status unknown.
The cue also cleared service, endpoint and cache directory. Both replies
still supplied unsupported values for retries, enabled and timeout. In
the successful arm the cue made the Hindi status null and produced
incorrect non-null values for the other five lost facts. The coding
workflow should verify the successful tool return before using those
settings in an edit.

Both failed-read replies listed the unavailable file among successful
reads. The new reply also cited that file. The cue asked the model to
inspect the override tool result for an error or returned content.
It added 38 input tokens to each arm. Matching requests kept the same
tool results, typed JSON schema, 4K CPU slot, F16 K/V, 256-token native
reasoning budget, 1,024-token output cap and sampling controls.

All four native streams captured the same grammar. Each unresolved
value and its citation had an explicit literal `null` alternative in the
grammar. The controlled run replayed archived tool results. Live file
retrieval and accepted edits remain open.

A fresh launch check admitted the unchanged CPU profile at **5.161 GiB**
of available RAM. The Job peaked at **1.141 GiB resident**, closed
cleanly and passed the serial slot to the 18,421-token cache comparison.
The ledger preserves **2,594** earlier seals and now records
**2,596 attempts across 2,050 configurations**.

[Native replies and grades](2026-12-16-lfm3-qad-override-error-cue-native.json)
[Grammar evidence](2026-12-16-lfm3-qad-override-error-cue-grammar.json)
[Original paired comparison](2026-12-16-lfm3-qad-six-source-failed-override-native.md)
[Configuration tables](2026-12-16-experiment-tables-lfm3-qad-override-error-cue-v1/index.md)
