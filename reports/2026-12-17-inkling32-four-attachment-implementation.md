# Compact32 Inkling on the four-file merge implementation

Compact32 returned the complete requested Python file and passed **6/6**
isolated behavior checks in **315.09 s**. The same guest reproduced **6/6**
for the authored solution and **0/6** for the original buggy source. The
response preserved the signature, supplied raw Python and stopped within
the original 1,200 s deadline. The owned Job closed without a change in
the monitored Windows events.

| Configuration | Native input | First visible | Whole request | Outcome |
|---|---:|---:|---:|---|
| Compact32 Inkling, 3K CPU F16, 128 reasoning, 1.50 GiB resident | 574 | 142.31 s | 315.09 s | Raw Python, 6/6 |
| Bonsai PTQ1_0, 4K CPU F16, thinking off, MTP1, 3.50 GiB resident | 501 | 368.91 s | 789.98 s | Raw Python, 6/6 |
| Stock LFM3 Q6, 4K CPU F16, 128 reasoning, 1.50 GiB resident | 499 | 14.91 s | 168.03 s | Incomplete at the 2,048-token cap |

The source messages and 2,048-token allowance match. The runtimes, templates,
context, residency and reasoning controls differ. On this fixture Compact32
reached correct final code **2.51 times faster** than Bonsai. Its own prefill
took 79.98 s and decoding took 235.04 s, including a verified exhausted
128-token reasoning budget. The observed available RAM and commit minima
were 6.250 and 10.044 GiB. This is an API result with supplied source bodies.
Actual file reads, live editor freshness and saved edits retain their own
test requirements.

The next Compact32 control lowers the native reasoning cap to 32 and keeps
the context, exact input, 2,048 output allowance, CPU placement and deadline
fixed. Its 3K profile still requires 11 GiB available commit before loading.

[Native report and independent grade](2026-12-17-inkling32-four-attachment-implementation-native.json) ·
[Bonsai comparison](2026-12-17-bonsai-four-attachment-implementation.md) ·
[LFM3 paired output results](2026-12-17-lfm3-q6-implementation-output2048.md) ·
[Ledger adoption](2026-12-17-inkling32-four-attachment-implementation-adoption.json)
