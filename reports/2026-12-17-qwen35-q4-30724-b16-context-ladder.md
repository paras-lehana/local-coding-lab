# Qwen3.5 0.8B Q4 completes the 30,724-token context ladder

The same 32K CPU slot returned **7/7 facts and 3/6 citations** for the
cold, exact-repeat and changed-source prompts. The repeat returned
byte-identical text in **15.09 seconds**. The edited answer returned the
new region and cited its source correctly. With the history omitted,
the model returned exactly **UNKNOWN**.

| Case | Actual input | Reused tokens | Wall time | Result |
|---|---:|---:|---:|---|
| Cold | 30,724 | 0 | 991.50 s | 7 facts, 3 citations |
| Exact repeat | 30,724 | 30,720 | 15.09 s | Same visible answer bytes |
| Changed middle source | 30,724 | 15,248 | 686.33 s | New region and correct region citation |
| Omitted history | 57 | 0 | 0.469 s | Exact `UNKNOWN` |

Both cold runs used the same request payload and 1,200-second allowance.
Batch 16 finished 109.17 seconds sooner than batch 32 in these two
runs. The output bytes differed and the parsed JSON was identical.
The matched 18K comparison previously favored batch 32. Keep the
batch effect associated with the measured input length and check a
second pair before choosing a default.

The CPU Q4/Q4 attention arena held at **108 MiB**. The runtime used
**19.27 MiB** recurrent checkpoints and restored the checkpoint before
the changed token. The server's sampled peaks were **0.798 GiB working
set** and **0.526 GiB private memory**. Windows reached **5.59 GiB
available physical RAM** and **9.93 GiB available commit** at their
respective minima. The owned Job exited cleanly and the tracked event
history stayed unchanged.

The matched prompts supplied their history inline. The three other
citations remain wrong, and the dedicated editor's file retrieval and
changed-file save still need their own evidence.

[Native cases, stream hashes and checkpoint markers](2026-12-17-qwen35-q4-30724-b16-context-ladder-native.json) · [Batch-32 cold comparison](2026-12-16-qwen35-q4-30724-batch32-cold.md) · [Matched 18K batch comparison](2026-12-16-qwen35-q4-18421-batch32.md)
