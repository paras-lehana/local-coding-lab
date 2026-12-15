# Lantern retry rules on the b11838 CPU profile

Qwen3 0.6B Q8 completed **five native requests**. The nested schema
removed the fences and enforced a five-item array. Both typed replies
still named the wrong rule and returned **0/5** correct delays. When
the rule was absent, the model put `NO_CURRENT_RULE` inside a fenced
object. The fixture required the bare literal.
[Native requests, answers, grades and cleanup](2026-12-16-qwen3-q8-lantern-nested-schema-native.json)

| Rule state | Response mode | Input tokens | Full reply | Source cited | Delay matches |
|---|---|---:|---:|---|---:|
| Primary present | Plain | 405 | 4.50 s | `src/retry.py` | 0/5 |
| Primary present | Nested typed | 405 | 4.66 s | `src/retry.py` | 0/5 |
| Primary missing, replacement present | Plain | 480 | 5.80 s | `docs/rules/current.md` | 0/5 |
| Primary missing, replacement present | Nested typed | 480 | 5.18 s | `docs/rules/current.md` | 0/5 |
| No current rule | Plain | 412 | 3.77 s | Fenced `NO_CURRENT_RULE` | — |

All five visible replies match their archived b13016 counterparts byte
for byte. The new typed requests used a nested wrapper on b11838. The
earlier typed requests used a flat wrapper that b13016 supports. On both
builds, the typed schema kept the source path as an unrestricted string.
The recovered reply named the primary file even though the supplied read
result said it was missing. The plain recovered answer returned six
numbers. The typed answer returned five by dropping its final `1800`.
[Cross-runtime hashes and timing scope](2026-12-16-lantern-native-cross-runtime-proof.json) · [Parser audit](2026-12-16-response-schema-version-audit.md)

The new Job used the reviewed 2K CPU profile, four threads, q8_0 K/V,
thinking off, seed 73, temperature zero and a 160-token cap. The process
peaked at **0.780 GiB resident** and **0.227 GiB private commit**. Windows
events matched before and after and all owned processes closed. The
requests supplied archived source reads and exercised no live tools or
editor saves. A formatting pass alone leaves the source and behavior
checks open.

The 4K window closed after **291** readings and zero model requests. It
reached **5.11 GiB available RAM** against its 5.25 GiB floor. The weighted
observer resumed, and a verified standby can take over if the current
window expires with no dispatches. This batch brings the ledger to
**2,502 attempts across 1,961 configurations**.
[Admission and standby evidence](2026-12-16-lantern-native-cross-runtime-proof.json) · [Ledger adoption](2026-12-16-qwen3-lantern-nested-schema-adoption.json)
