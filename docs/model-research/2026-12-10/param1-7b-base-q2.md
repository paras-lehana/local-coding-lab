# BharatGen Param-1-7B base Q2_K

**10 December 2026.** The distinct BharatGen 7B base checkpoint served four native completions on the 64 GiB Windows workstation. It is an additional response-observed identity. The publisher describes a pretrained 64-expert model with eight routed experts per token, approximately 1.04B active parameters and a maximum sequence length of 4,096. The exact GGUF uses llama.cpp's `llama` architecture and has no embedded chat template. The initial trial uses the raw completion endpoint with a 2K slot. [Publisher card](https://huggingface.co/bharatgenai/Param-1-7B/tree/a7da1cceb2e9f591c31b3a3a9be37fe63bc5e454) · [Pinned conversion](https://huggingface.co/arunmcops/Param-1-7B-GGUF/tree/0ebb0e7c8dfd47aaae14c257d87e7c35d7790e6d)

| Raw continuation | Whole request | Observed behavior |
|---|---:|---|
| English dialogue greeting | 0.531 s | Returned `Hi.` |
| Python integer addition | 0.484 s | Valid `return 0` syntax. This fails the requested addition behavior. |
| Copy the Devanagari filename | 0.578 s | Returned `logs/201401.txt` for `logs/आज.txt`. |
| Hindi sentence about India's capital | 2.063 s | Repeated a historical phrase and finished at the 48-token limit without naming Delhi. |

The **2.35 GiB** weight passed full SHA-256 before loading. The isolated b13016 CPU runtime reached readiness in **3.48 s**. Its f16 K/V allocation was **120 MiB**, working set peaked at **2.41 GiB**, and process private commit reached **0.23 GiB**. Available RAM stayed at or above **6.33 GiB** during the run. The native Job closed with unchanged monitored events. Short decode measured about **24 to 29 tok/s**. These small, deterministic completions establish fit and concrete failure modes. [Exact outputs, model file, configuration and native closure](../../../reports/2026-12-10-param1-7b-base-q2-cpu-first-qualification.json)

| Checklist item | Current state |
|---|---|
| Provenance and precision | Exact publisher and converter revisions plus full local Q2_K hash. Numerical parity to the publisher's native model remains unmeasured. |
| Native response | Three delimiter-stopped completions and one length-limited Hindi continuation. |
| Instructions and coding | Basic Python semantics and a filename copy fail. Full frozen programming tasks and source delivery remain open. |
| Context and cache | A native 2K CPU f16 slot, with short prompts only. Occupied 2K/4K and q8_0 comparisons remain open. |
| Model strengths | Try English, Hindi and another supported language with exact protected identifiers. Use completion-shaped prompts and an independently reviewed language rubric. |
| Tuning and editor | Compare the same prompts at Q4_K_M and with a small worked example. Continue integration and saved file behavior remain open. |

Keep this result in the base-model lane. The small CPU footprint warrants a matched Q4 and bilingual continuation comparison when the **16.30 GiB** direct transfer budget fits. Hindi path fidelity and Python behavior are necessary before considering it for an instructions-first coding workflow.

The exact tested Q2_K was rotated for Inkling Mini after its local SHA-256 and pinned publisher-converter restore source passed. The report stays available and the Q4 comparison remains open. [Rotation and restoration pin](../../../reports/2026-12-10-inkling-exact-rotation-and-flint-admission.json)
