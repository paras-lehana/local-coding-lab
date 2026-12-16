# Bonsai 2.5 completes the extended CPU TTL/LRU test

The extended one-proposal CPU run completed the cache implementation
in **26m 26s** and passed all **34/34 frozen behavior checks** in the
isolated evaluator. The request had 164 rendered input tokens and the
same launch as the bounded one-proposal run. It allowed 1,536 output
tokens and 3,600 seconds. The model ended naturally after 788 tokens.
Keep this result in the extended cohort.
[Native request, stream and grade](2026-12-17-bonsai-extended-frozen-ttl-lru-native.json)

| Metric | Observed |
|---|---:|
| First visible text | 123.58 s |
| Decode rate | 0.538 tok/s |
| Draft tokens accepted | 383/404 |
| Allocated CPU K/V | 256 MiB target, 6 MiB draft |
| Peak sampled model working set | 2.750 GiB |
| Minimum available physical RAM | 4.281 GiB |
| Minimum available commit | 10.510 GiB |
| Minimum free VRAM | 6,417 MiB |

The whole reply was fenced despite the raw Python requirement. The
unchanged implementation accepted a Boolean capacity and a NaN
lifetime. The NaN entry remained readable after the clock advanced
to one million. A positive fractional lifetime still expired at the
exact boundary. These are supplemental constructor results. The older
GPU30 Bonsai reply also retained the NaN entry, but rejected the Boolean
capacity.
[Extended constructor checks](2026-12-17-bonsai-extended-frozen-ttl-lru-constructors.json) ·
[Archived comparison](2026-12-16-ttl-constructors-across-archive.md)

The owned Windows Job closed empty and its monitored event history
was unchanged. Physical availability was 8,384 MiB in the post-exit
sample, with 11.97 GiB available commit and 6,457 MiB free VRAM. This is
a whole-system sample taken after closure. Recheck it at admission.
The serial queue can now evaluate the Qwen4 changed-rule workflow first
and select the Strata four-token probe when its own entry limits pass.
[Next exact probe](2026-12-17-strata-233-inkling-exact-prefix-registration.md) ·
[Ledger seal](2026-12-17-bonsai-extended-frozen-ttl-lru-adoption.json)
