# LFM3 QAD Q8 versus F16 cache on the same inventory request

Q8_0 reduced the CPU attention cache from **29.00 MiB to approximately
15.41 MiB** in this 2K slot. Both replies passed **9/10** frozen
inventory checks and **13/18** on the carried-stock holdout. They used
the same 170 input IDs, QAD weights, CPU runtime, sampler and verified
128-token thinking ceiling.
[Exact native and grading evidence](2026-12-16-lfm3-qad-inventory-q8-kv-native.json) · [Verified reasoning stream](2026-12-16-lfm3-qad-inventory-q8-kv-transport.json)

| Measurement | F16 K/V | Q8_0 K/V |
|---|---:|---:|
| Full attention arena | 24.00 MiB | 12.75 MiB |
| Sliding-window attention arena | 5.00 MiB | 2.66 MiB |
| Recurrent state | 0.61 MiB | 0.61 MiB |
| Generated tokens | 361 | 721 |
| Wall time | 23.56 s | 60.21 s |
| Frozen / carried inventory | 9/10, 13/18 | 9/10, 13/18 |

Both replies used a complete fenced function and failed the raw-source
instruction. The Q8 reply also added commentary and looked up an unknown
SKU with a zero balance before attempting to mutate it, so a zero-quantity
reservation for that unknown SKU could raise `KeyError`. The reduced
allocation did not eliminate that failure. This control covers one seed
and one short prompt. Validate longer inputs and changed-file retrieval
before applying the same cache precision to the user's editor profile.
