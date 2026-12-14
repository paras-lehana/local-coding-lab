# TTL/LRU behavior and work at larger live capacities

All **15** archived deployments that passed the frozen TTL benchmark also passed **9/9** checks here. They produced **13 distinct implementations**. The larger cases nevertheless exposed a scaling difference. When capacity grew from 32 to 512 live keys, every archived implementation performed substantially more Python work for the same 16 inserts. The authored expiry-heap control performed **128 traced Python lines** at all three capacities.

The three capacities are 32, 128 and 512. At each capacity the fixture fills the cache before tracing 16 new inserts, verifies eviction and the retained keys, and reads 32 live keys. A separate test makes older entries most recently used, advances the clock until that half expires, and verifies that inserting a new item preserves every live peer. The full-scan control passed the behavior cases. The control that only inspects the oldest entry lost a live peer at every capacity. Tracing counts executed Python source lines. Production latency, native library work and asymptotic complexity require separate measurements. [Reusable fixture](../benchmarks/checks/coding-v1/ttl_capacity_growth.py)

| Archived deployment | Behavior /9 | 16 inserts at 32 | At 128 | At 512 |
|---|---:|---:|---:|---:|
| Qwen3.5 4B Q6 GPU33, full suite | 9 | 656 | 2,192 | 8,336 |
| Qwen3.5 4B Q6 GPU33, qualification | 9 | 656 | 2,192 | 8,336 |
| Qwen3.5 9B Q4, common coding | 9 | 2,192 | 8,336 | 32,912 |
| Qwen3.5 9B Q4 CPU16K, reasoning cap 1,024 | 9 | 2,752 | 10,432 | 41,152 |
| Qwen3.5 9B Q4 CPU16K, reasoning cap 512 | 9 | 3,824 | 14,576 | 57,584 |
| Qwen3 8B Q4 CPU16K, thinking off | 9 | 720 | 2,256 | 8,400 |
| Qwen3 8B Q4 GPU37, native thinking | 9 | 1,184 | 4,256 | 16,544 |
| Qwen3 8B Q6 GPU28, native thinking | 9 | 1,216 | 4,288 | 16,576 |
| Qwen4 35B Q4, four expert layers and high/512 | 9 | 704 | 2,240 | 8,384 |
| Bonsai 2.5 PTQ1_0 GPU30 | 9 | 640 | 2,176 | 8,320 |
| Dory 4B Q5 CPU, reasoning cap 256 | 9 | 1,264 | 4,336 | 16,624 |
| K2 MoVA IQ2 CPU, high/512 | 9 | 656 | 2,192 | 8,336 |
| Bolt 74B official QAD CPU, thinking off | 9 | 640 | 2,176 | 8,320 |
| Flint 1.1 intact IQ2 CPU, 2.5 GiB resident ceiling | 9 | 3,920 | 14,672 | 57,680 |
| Flint 1.1 intact IQ2 CPU, 3.5 GiB resident ceiling | 9 | 3,920 | 14,672 | 57,680 |

The Qwen3.5 9B common-coding implementation scans for expired entries on **both puts and gets**. It used **65,888** traced lines for 32 successful hits at capacity 512. Its combined guest exhausted both fuel allowances. Running each capacity separately under the same host and guest memory limits and the same eight-second guest timeout verified all nine behaviors. Five implementations had exhausted the original fuel allowance. Four completed the unchanged combined packet with more fuel. These recovery runs retain their own receipts.

Qwen4 scans all entries during `put` and checks only the requested key during `get`. Flint 1.1 also scans to select a victim. A mapping for LRU order and a separate expiry index are worth testing in future generated-code comparisons where a cache must stay responsive as it fills. The sizing test is supplemental. Frozen 34/34 scores, previous NaN and integer-precision cases, and agent ranking criteria retain their original meanings.

The precompiled WASI grader reached a **110.94 MiB** maximum observed working set for these controls and archived replies. Available host RAM stayed at or above **3.36 GiB** during the recorded children. The reusable fixture reproduced all three authored control outputs and the Qwen4 archived verdict exactly. [Grader qualification](2026-12-14-wasmtime-python-aot-qualification.md)

[Per-request verdicts and resource receipts](2026-12-14-ttl-live-capacity-growth-aot.json) · [Matrix adoption](2026-12-14-ttl-live-capacity-growth-adoption.json) · [Original frozen cohort](2026-12-13-archived-ttl-cache.md)
