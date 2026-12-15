# Lantern source and arithmetic reminder on Qwen3 Q8

A short reminder improved the primary-rule case from **0/5 to 4/5 correct
delays**. The model still cited `AGENTS.md`. It missed every delay after
the documented fallback and returned invented delays when no rule was
available. All three requests finished, and none passed the full case.
[Native request hashes, outcomes and memory samples](2026-12-16-qwen3-q8-lantern-read-and-calculate-native.json)

| Case | Matched baseline | After the reminder |
|---|---|---|
| Primary present | Wrong path, 0/5 delays | Wrong path, 4/5 delays. At attempt 5, returned 1,600 ms instead of 2,000 ms. |
| Primary missing, replacement present | Cited missing primary file, 0/5 delays | Cited `AGENTS.md`, 0/5 delays |
| No current rule | Fenced the requested abstention literal | Cited `AGENTS.md` and returned five unsupported delays |

The only request change was a reminder to treat failed reads as absent,
cite the successful policy file, calculate delays and return the bare
literal when needed. Every file block and its order stayed identical.
Q8 weights, b11838, the 2K CPU slot, sampler, schema and 160-token output
cap matched the verified baseline. The reminder added 50 input tokens to
each request. Whole replies took **5.27–5.62 s**. Process memory peaked at
**0.781 GiB resident** and **0.229 GiB private commit**. The owned Job
closed and the monitored Windows event inventory matched.
[Exact same-runtime baseline](2026-12-16-qwen3-q8-lantern-nested-schema-native.md)

The arithmetic improvement applies to the direct-rule case. Keep the
required citation, fallback and abstention checks for larger models.
This replay used supplied reads and left live file discovery and editor
saves open. The ledger holds **2,505 attempts across 1,964 configurations**.
[Updated table](2026-12-16-experiment-tables-qwen3-lantern-read-and-calculate-v1/index.md) · [Ledger adoption](2026-12-16-qwen3-lantern-read-and-calculate-adoption.json)
