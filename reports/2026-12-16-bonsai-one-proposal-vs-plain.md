# Bonsai 2.5 plain streaming versus one MTP proposal

The same 35-token input produced the same 32 visible tokens in both
arms. The external proposal head accepted **15 of 15** proposals.
Total wall time improved **10.48%**, while first text arrived
**6.29 s later**.
[Exact comparison](2026-12-16-bonsai-one-proposal-vs-plain.json) · [Plain stream](2026-12-16-bonsai-plain-stream-native.json) · [One-proposal stream](2026-12-16-bonsai-one-proposal-stream-native.json)

| Measurement | Plain CPU | One MTP proposal |
|---|---:|---:|
| First visible text | 26.90 s | 33.20 s |
| 32-token wall time | 116.53 s | 104.32 s |
| Native decode throughput | 0.346 tok/s | 0.436 tok/s |
| Drafted and accepted | Unavailable in plain mode | 15 drafted, 15 accepted |
| Peak model working set | 2.750 GiB | 2.750 GiB |
| Lowest available system commit | 8.941 GiB | 8.858 GiB |

Both requests reached their deliberate length cap. They used the same
Prism CPU build, PTQ1_0 weights, input, CPU KV settings,
sampler and stream timing flag. The head and its proposal settings were
the launch changes. Windows resource availability differed between
the two starts. Both Jobs closed with unchanged tracked Windows events.
The result measures the output prefix and its timing. The exact
repository edits, long history and code behavior checks remain separate.
The next controls load the head with proposals blocked and then permit
three proposals.
