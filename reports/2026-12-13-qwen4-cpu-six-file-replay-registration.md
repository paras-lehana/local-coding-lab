# Qwen4 six-file replay on the verified CPU profile

The original 4K CUDA profile's event check rejects the current Windows
history. The archived CUDA run remains the historical reference, and a new
CUDA comparison needs current GPU qualification. The queued CPU comparison
uses the Qwen4 Q4 profile that already returned both saved-history answers
and closed cleanly. Its independent incident check retains all **25**
reviewed stopping records and rejects an added or missing stopping record.
[Historical replay evidence](2026-12-12-qwen4-archive-thinking-retention-pair-closed.json)

| Setting | CPU replay |
|---|---|
| Runtime and placement | Pinned b13016 CPU-only build, zero GPU layers |
| Context and cache | One 8,192-token slot, CPU q8_0 for K and V |
| Working-set limit | 1.25 GiB |
| Startup admission | 7.25 GiB available RAM, 12 GiB available commit, 1,024 MiB available VRAM under the existing host admission check |
| Scored request | Default high, 512-token reasoning budget, 1,024-token reply allowance |
| Whole prompt | Up to 1,200 seconds per arm, including the primer when applicable |
| Arms | Cold and warm across automatic tools, final-only, catalog removal, and the closing cue |

The CPU model alias is the only change to the message payloads. The replay
verifies exact rendered bytes and token IDs before sending generation.
Every arm starts in a fresh owned process. It records uncached and reused
tokens and grades each terminal reply with the existing six-file rubric.
A warm attempt reporting zero reuse is recorded as a cache miss. The
original CUDA collector still requires positive reuse for its warm controls.
[Exact archived prompt calibration](2026-12-13-qwen4-six-file-native-token-calibration.md)

The live observer is waiting behind the existing compact recovery queue.
It verifies that queue and the preceding owners have closed, then checks
two consecutive admission readings before each arm. Five offline checks
covered the eight alias-only request controls, native token vectors,
handling of cache misses, the admission floors, and the incident guard.
The initial observer exited before registration because its launcher lacked
an import. The corrected observer started in a fresh scope and wrote the
expected waiting receipt. No CPU replay request has been sent yet.
[Registration, admission, and live process evidence](2026-12-13-qwen4-cpu-six-file-replay-registration.json)
