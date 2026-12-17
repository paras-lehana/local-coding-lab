# Doubling QAD context retained the instructions and exposed a saved-code bug

The 8K Continue workbench kept the original user instruction through all
**12 Agent requests** and cited the exact replacement policy in a final
reply after **615.71 seconds**. The comparable 4K workbench lost its original
user message after request 7. The 8K terminal file passed **4/5** isolated
behavior groups and retained the obsolete 2,000 ms branch.

| Matched setting | 4K editor and server | 8K editor and server |
|---|---:|---:|
| F16 attention KV in system RAM | 53 MiB | 101 MiB |
| Peak native resident memory | 1.152 GiB | 1.200 GiB |
| Strict requests retaining the original user turn | 7 | 12 |
| Edit delivery | Separate Apply request | Two direct edits |
| First accepted file | 5/5 | Syntax error from literal Markdown fences |
| Last saved file | 5/5 with later regression refused | 4/5, old cap survives |

The initial Agent request was byte-identical. The model alias stayed
constant for this comparison, and native `/props` verified the 8,192-token
slot. The test changed the native context argument and the two client
context settings. The load-time available-RAM floor also rose from 5.00 to
5.25 GiB. Both used the same QAD checkpoint, 1.25 GiB resident ceiling, Agent
reasoning budget and dedicated Apply entry with thinking disabled.

On 8K the model proposed a full Python fence through its structured edit
argument. Continue's direct edit wrote those literal fence lines to disk.
The second direct edit removed the fences but kept `return 2000` for later
attempts. Its final response cited `docs/releases/lantern-cadence.md` and
described the obsolete branch as part of the implementation. The separate
Apply-role setting applies when Continue generates an Apply request. The
direct-save path exposed a different failure.

The working set rose by roughly 49 MiB as the preallocated attention KV
increased by 48 MiB at startup. The records distinguish the actual cache
reservation, supplied user history and final behavior. The Windows event
snapshots matched and the owned Job closed normally.

[Exact 8K wire and native evidence](2026-12-17-lfm3-qad-lantern-apply-role-8k.json) ·
[Both saves and fenced-draft diagnostic](2026-12-17-lfm3-qad-lantern-apply-role-8k-grade.json) ·
[4K Apply-role reference](2026-12-17-lfm3-qad-lantern-apply-role-control.md) ·
[Canonical adoption](2026-12-17-lfm3-qad-lantern-apply-role-8k-adoption.json)
