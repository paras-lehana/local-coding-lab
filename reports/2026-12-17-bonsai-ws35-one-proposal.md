# Bonsai drafting and CPU residency on the same coding task

All four configurations delivered the same **788-token Python answer**
and independently passed **34/34 frozen TTL/LRU checks**. The fastest
observed configuration used a **2.75 GiB working set and one draft
proposal**. Raising the working set to 3.5 GiB saved 6m 15s with
plain decoding. With one proposal, the higher cap took 8.08 seconds
longer in this pair.

| CPU working set | Decoding | Whole request | Native decode | Accepted / proposed |
|---|---|---:|---:|---:|
| 2.75 GiB | Plain | 39m 15.48s | 0.351 tok/s | — |
| 3.5 GiB | Plain | 33m 00.48s | 0.421 tok/s | — |
| 2.75 GiB | One MTP proposal | **26m 25.94s** | 0.538 tok/s | 383 / 404 |
| 3.5 GiB | One MTP proposal | 26m 34.02s | 0.534 tok/s | 383 / 404 |

All runs used the same rendered 164-token input, 4K context, F16
CPU K/V, 1,536 output-token allowance and 3,600-second deadline. The
two MTP runs used the same draft file, with 256 MiB of attention KV for
the target and 6 MiB for the draft. The 3.5 GiB MTP run delivered first
visible text in 121.56 s, compared with 123.58 s at 2.75 GiB. The
final response still used Markdown fences and accepted Boolean
capacity and NaN expiry in the separate constructor review.
[New native receipt](2026-12-17-bonsai-ws35-one-proposal-native.json) ·
[Earlier plain and MTP results](2026-12-17-bonsai-residency-launch-and-editor-handoff.md#final-result)

Use 2.75 GiB with one proposal as the Bonsai baseline for the next
matched task. It used less resident memory and finished within nine
seconds of the 3.5 GiB arm. Inference and the isolated grade both
closed cleanly. The 3.5 GiB MTP run held at least 3.48 GiB available
physical RAM and 10.08 GiB available commit. This test covers one
extended code prompt. Wider context, repository edits and further draft
depths still require their own comparisons.
[Earlier matched token windows](2026-12-17-bonsai-mtp-residency-prefix.json) ·
[New matrix row](2026-12-17-bonsai-ws35-one-proposal-adoption.json)
