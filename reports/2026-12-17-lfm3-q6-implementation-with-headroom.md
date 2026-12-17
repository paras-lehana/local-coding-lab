# Stock LFM3 Q6 implementation with more available RAM

The exact four-attachment implementation reached its 1,024-token output
limit in **84.80 s** at **12.95 decode tokens/s**. The reply left its
Python fence open and ended inside design notes. It did not deliver a
complete source file, so it has no behavior grade. The request and rendered
499 input tokens match the earlier RAM-stopped attempt byte for byte.

| Measurement | Earlier 1.50 GiB run | Current 1.50 GiB run |
|---|---:|---:|
| Available RAM at load | 7.256 GiB | 7.970 GiB |
| Lowest sampled available RAM | 3.073 GiB | 6.109 GiB |
| First visible token | 31.30 s | 15.64 s |
| Arrival of matching 3,542 characters | 125.09 s | 75.78 s |
| Stop | Available RAM floor | Output token limit |

One CPU slot held **4,096 context tokens**, with **f16 K and V**,
no GPU layers and the original 128-token reasoning budget. Peak server
working set was 1.487 GiB. The owned Job closed with no change in monitored
Windows events. Host memory and commit varied between runs, so the timing
comparison describes these two observed starts. The 2,048-token retry
varies only `max_tokens` and keeps the 7.75 GiB RAM entry check, 1,200 s
case allowance and original chat template.

[Native evidence](2026-12-17-lfm3-q6-implementation-with-headroom.json) ·
[Original 1.50 GiB run](2026-12-16-lfm3-q6-attachment-implementation-ws15.json) ·
[Ledger adoption](2026-12-17-lfm3-q6-implementation-with-headroom-adoption.json)
