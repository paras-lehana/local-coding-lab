# LFM3 QAD inventory behavior across three matched seeds

**Seeds 73 and 74 both passed 13/18 carried-stock checks. Seed 75 passed
9/18.** All three completed the inventory implementation. Every reply
used a Markdown fence despite the raw Python instruction.

| Seed | Frozen | Carried stock | Native wall time |
|---|---:|---:|---:|
| 73 | 9/10 | 13/18 | 29.30 s |
| 74 | 9/10 | 13/18 | 23.56 s |
| 75 | 8/10 | 9/18 | 26.72 s |

Seeds 73 and 75 incorrectly accepted an unknown SKU requested with zero
quantity. Seed 74 raised `KeyError` on that case. Seed 75 also left a
stock decrement behind after rejecting a mixed-SKU request. The
carried-stock fixture preserved that state across subsequent calls.

The two new requests changed only the seed from the earlier run. Both
reused the identical 170-token input vector, with one 2K CPU slot, F16
K/V, temperature 0.3 and a 1,024-token output ceiling. The native server
logged activation and completion of the 128-token reasoning limit in each
case. Both replies reached a natural stop. The owned Job closed empty,
the hardware event inventories matched and the weighted watcher resumed.
The unchanged isolated grader verified the frozen and carried-stock
controls before scoring the archived replies.
[Exact native and guest receipts](2026-12-16-lfm3-qad-inventory-matched-seeds-native.json)
· [Seed-74 result](2026-12-16-lfm3-qad-inventory-verified-effort-native.json)

The audit also found two older Q6_K and QAD configuration rows carrying
sampler fields from their inherited greedy anchor. The native evidence
shows seed 74, temperature 0.3, top-k 20 and top-p 0.95. The correction
records point to the original requests and retain their existing scores.
[Verified metadata corrections](2026-12-16-lfm3-inventory-sampler-metadata-corrections.json)

QAD's 13/18 median is the strongest observed three-seed result in this
compact inventory comparison. These runs use QAD training, a larger
output allowance and a verified reasoning cap. Testing all three seeds
with the same cap on each stock quant would isolate the weight variant.
[Earlier compact cohorts](2026-12-16-inventory-matched-seed-cohorts-audit.md)
