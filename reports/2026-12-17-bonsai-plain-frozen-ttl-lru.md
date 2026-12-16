# Bonsai on the frozen TTL/LRU prompt with drafting off

The plain CPU run reached **383 tokens** before the 1,200-second
request deadline. Their visible bytes matched the complete
383-token prefix from the one-proposal run. One proposal reached
that boundary **274.58 seconds sooner**, a **22.9%** decrease in
elapsed time in this pair.

| Matched boundary | Drafting off | One proposal | Visible bytes |
|---|---:|---:|---|
| First token | 115.19 s | 138.86 s | Identical |
| 32 tokens | 203.00 s | 202.56 s | Identical |
| 128 tokens | 475.13 s | 401.38 s | Identical |
| 256 tokens | 838.11 s | 666.55 s | Identical |
| 383 tokens | 1,199.02 s | 924.44 s | Identical |
| Last observed | 383 tokens at 1,199.02 s | 512 tokens at 1,179.13 s | Same through the common boundary |

The wire payload, seed 73, 164 rendered tokens, 512 output allowance,
1,200-second request deadline, 4K slot, F16 cache and compact CPU
scheduler matched. Native arguments differed only in draft settings.
Plain ended at the deadline without a terminal answer. The earlier
one-proposal arm reached its output cap with the implementation
unfinished. Both remain unscored for frozen code behavior.

Plain allocated **256 MiB** of CPU K/V and peaked at **2.750 GiB**
working set and **0.571 GiB** private memory. The minima were
**4.884 GiB** available physical RAM and **10.932 GiB** available
Windows commit. The owned process Job closed empty and tracked
Windows events were unchanged. The next observer gives Qwen4 first
priority and otherwise retries the one-proposal prompt with the
registered larger output and wall limits.

[Plain native closeout](2026-12-17-bonsai-plain-frozen-ttl-lru-native.json) ·
[Exact common-prefix measurements](2026-12-17-bonsai-plain-frozen-ttl-lru-matched-prefix.json) ·
[One-proposal baseline](2026-12-17-bonsai-one-proposal-frozen-ttl-lru.md) ·
[Extended registration](2026-12-17-bonsai-extended-coding-registration.md) ·
[Ledger seal](2026-12-17-bonsai-plain-frozen-ttl-lru-adoption.json)
