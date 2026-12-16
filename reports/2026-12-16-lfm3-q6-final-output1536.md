# LFM3 1.7B Q6 with a 1,536-token answer allowance

LFM3 used all **1,536 output tokens in 189.65 seconds** and returned
**zero visible text**. The earlier 1,024-token run on the same
2,117-token input also returned zero visible text in 110.26 seconds.
Both reached their output limit. The larger allowance produced more
reasoning and still yielded no usable file-grounded answer.

The run replayed six verified archived tool results in one 8K CPU
slot. It executed no fresh file reads. Peak working set was 1.50 GiB.
The owned process exited cleanly, and the Windows event inventory
remained identical. The configuration has a recorded output limit
with the facts, citations and correctness grades left unset.

The six weighted profiles carried forward under a fresh observer.
That release admitted the previously deferred Qwen3.5 Q4/Q4 replay at
18,421 actual input tokens with the same command and resource checks.
Its first request started. The ledger has **2,601 attempts across
2,055 configurations**.

[Exact LFM3 result](2026-12-16-lfm3-q6-final-output1536-native.json)
? [Verified weighted and long-context handoff](2026-12-16-lfm3-to-qwen35-long-context-renewed-admission.json)
? [Ledger adoption](2026-12-16-lfm3-q6-final-output1536-adoption.json)
? [Configuration tables](2026-12-16-experiment-tables-lfm3-q6-final-output1536-v1/index.md)
