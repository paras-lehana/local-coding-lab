# Qwen3-14B IQ3_XXS on the compact CPU profile

**10 December 2026.** This is the **44th distinct response-observed checkpoint**. The exact 5.53 GiB converter file passed full SHA-256 and loaded in **5.94 s** with one 4K CPU slot. The b13016 no-prefetch profile uses **640 MiB** of f16 K/V and a **4.5 GiB** working-set ceiling. Peak residency was **4.50 GiB**, peak private commit **0.81 GiB**, and observed available RAM fell to **2.96 GiB** during the last case. The owned Job closed with unchanged monitored events. [Sealed native report](../../../reports/2026-12-10-qwen3-14b-iq3-xxs-cpu4k-first-qualification.json) · [Exact verified artifact](../../../reports/2026-12-10-qwen3-14b-iq3-xxs-weight-verified.json)

| Case | Input tokens | Completion tokens | First visible text | Whole reply | Result |
|---|---:|---:|---:|---:|---|
| Greeting, thinking off | 19 | 2 | 4.59 s | 7.22 s | Exact `READY` |
| Greeting, thinking on with cap 256 | 15 | 106 | 236.28 s | 238.31 s | Exact `READY` |
| Hindi path, thinking off | 87 | 6 | 13.13 s | 24.61 s | Exact `logs/आज.txt` |
| Hindi path, thinking on with cap 256 | 83 | Unmeasured | Unmeasured | Resource stop | The native reasoning budget activated. Available RAM crossed the running floor before a terminal response. |

The enabled and disabled profiles both use the publisher's per-mode sampler, so the comparison changes the sampler alongside thinking. The greeting first emits hidden output at **3.20 s** with thinking enabled. Most of its 238.31 s wall time passes before visible text. Its visible reply agrees exactly with the easier setting. The admitted process at 4.5 GiB was decoding the greeting at roughly **0.4 tok/s**. The large sampled fault count includes soft faults and cannot establish SSD traffic. [Publisher controls](https://huggingface.co/Qwen/Qwen3-14B#best-practices) · [Native timings and memory](../../../reports/2026-12-10-qwen3-14b-iq3-xxs-cpu4k-first-qualification.json)

| Checklist item | Current evidence |
|---|---|
| Identity and provenance | Trained release, converter revision, exact full artifact and separate official Q4 pins recorded. |
| Native qualification | Three exact literal replies. Fourth case stops on host RAM pressure with no finished answer. |
| Source grounding | The next matched run requests six actual files with the fixed question and rubric. Compare thinking off with cap 256, preserve actual returned bodies and do not fill an interrupted final grade. |
| Common coding | Pending original Python, JavaScript, TypeScript, SQLite and linked-file patch cases. |
| Context and KV | Actual f16 allocation at 4K. Test Flash Attention off and on at f16, then q8_0 at the same slot and request, followed by occupied 8K and a changed rule. |
| Precision and effort | Compare IQ3_XXS and IQ4_XS or official Q4 with matched requests. Verify the reasoning budget and test the same sampler at both settings when data is available. |
| Hindi and exact identifiers | Exact path in thinking-off. Paired thinking-on result remains open. |
| Live editor and decision | Explicit greeting works through the API. Real saved edits, stale/fresh file reads and production suitability remain open. |

The tested 14B profile is eligible for source and coding checks. Use the fast literal profile for a greeting. File correctness with and without thinking will decide whether this denser model earns a place beside the current Qwen4 deployment.
