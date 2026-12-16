# Qwen3 0.6B Q8 inventory bug fix under three sampling seeds

Greedy passed **6/10** frozen Python checks. The three sampled seeds and
the exact repeat passed **2/10** each. All five returned a Python function
with valid syntax inside a fence and failed the raw source-only requirement.
All five passed only **3/18** when balances carried forward across calls.
[Verified native settings, grades and guest receipts](2026-12-16-qwen3-q8-inventory-seeds-native.json)

| Request | Temperature | Seed | Frozen | Carried balances | Reset balances | Stock unchanged on rejection | First visible |
|---|---:|---:|---:|---:|---:|---:|---:|
| Greedy | 0 | 73 | 6/10 | 3/18 | 5/18 | 8/8 | 1.04 s |
| Sample | 0.3 | 73 | 2/10 | 3/18 | 11/18 | 1/8 | 0.96 s |
| Sample | 0.3 | 74 | 2/10 | 3/18 | 11/18 | 1/8 | 1.12 s |
| Sample | 0.3 | 75 | 2/10 | 3/18 | 7/18 | 6/8 | 1.27 s |
| Exact repeat | 0.3 | 75 | 2/10 | 3/18 | 7/18 | 6/8 | 1.03 s |

The greedy function checks `qty is not int` and rejects every ordinary
integer quantity. Its unchanged stock on rejected calls hides that
failure unless the test also checks the returned value and expected
balance. The sampled functions decrement stock while walking requests.
They can leave a partial write when a later request fails. Their prose
claims about validation and aggregation go beyond what their code does.
The unchanged correct control passed 10/10 frozen and 18/18 carried
checks. The mutate-first control passed 3/10 and 3/18.
[Held-out fixture and larger-model results](2026-12-14-inventory-transaction-holdout-wasi.md)

All calls used the same 164-token frozen prompt, a single 2,048-token CPU
slot, Q8_0 weights, q8_0 K/V in RAM and reasoning off. The server allocated
119 MiB for KV. All calls processed zero cached prompt tokens. The b11838
server's terminal stream confirmed the sampler, including seed, temperature,
top-k 20, top-p 0.95, min-p 0 and the 512-token cap. The sampled payloads
differed only by seed. The repeated seed-75 payload and its visible answer
matched byte for byte. The repeat is a fifth inference and shares an
identical extracted function with its first run.

Whole replies took **8.13–9.84 s** at **19.95–23.97 tok/s**. The process
peaked at **0.780 GiB resident** and **0.228 GiB private commit**. Available
physical RAM reached **3.83 GiB**. The Windows Job closed, the monitored
event inventories matched and the weighted observer resumed. WASI grading
ran after inference closed. Two admission attempts exited before starting
a guest because the weighted observer had its existing console helper.
The completed attempt verified that exact helper and retained the bounds
for the interpreter, memory and guest capabilities.

Record one compact diagnostic with four settings and five attempts.
Synthetic starts, timeout checks and isolated grading add zero native
requests. Qwen4 Q4 and Qwen2.5-Coder 14B Q4 retain their previous 18/18
carried-state results. Keep Qwen3 0.6B as a fast benchmark control.
[Table](2026-12-16-experiment-tables-qwen3-inventory-seeds-v1/index.md) · [Ledger adoption](2026-12-16-qwen3-inventory-seeds-adoption.json)
