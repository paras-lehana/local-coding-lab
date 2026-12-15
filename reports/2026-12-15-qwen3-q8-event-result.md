# Qwen3 0.6B Q8_0 on event reconciliation

The matched thinking-on preflight produced the same native input for
plain thinking, high and xhigh. The standalone 384-token and unrestricted
reasoning cases now wait for admission. [Reasoning controls](2026-12-15-qwen3-q8-event-reasoning-controls.md)

**15 December 2026.** Qwen3 0.6B Q8_0 returned a syntactically valid Python function in **23.984 seconds**. Its extracted implementation passed **1 of 12** behavior groups. Empty input passed and eleven groups raised errors. The answer used a Markdown fence where the caller requested bare source. [Frozen checks and input contract](../benchmarks/checks/event-reconciliation-v1/README.md) · [Exact hashes and WASI grades](2026-12-15-qwen3-q8-event-result.json)

| Setup or metric | Observed result |
|---|---|
| Runtime | llama.cpp b11838, CPU only, mmap, four threads, one 2,048-token slot, q8_0 K and V, thinking off |
| Request and completion | 341 input tokens, 425 generated tokens, natural stop, 90-second case limit and 1,024-token request cap |
| Timing | First visible content at 3.156 s. Prompt processing at 110.34 tokens/s and generation at 20.35 tokens/s. |
| Memory | 0.780 GiB peak sampled working set and 0.227 GiB peak sampled private memory. Windows had at least 3.397 GiB physical RAM available while sampled. No CUDA device was assigned. |
| Score | 1/12 behavior groups. Python syntax valid. Source-only delivery failed. No console write during grading. |

The initial field checks use truthiness, so valid `False`, zero cents and revision zero can trigger rejection. With an input that clears those checks, the function calls `.get` on a list. The code also returns per-event rows and carries forward a reused account value. That structure fails the requested per-account reconciliation even if the early exceptions are repaired. The isolated grader ran the exact bytes between the fences, with all three guest boundary checks passing. [Authored controls and isolation setup](2026-12-15-event-wasi-packet-controls.md)

The serial HotRod direct arm ended after **597 samples** with no launch. Maximum available RAM was **4.825 GiB** against 7 GiB required. Maximum free VRAM was **6,219 MiB** against 7,000 MiB required. The borrowed Q8 observer also closed with zero requests. The standalone CPU Q8 observer verified both closures and matched its two RAM admission samples before sending the prompt. Q4 has the identical prompt token vector and still awaits an actual reply. [Matched Q4 preflight](2026-12-15-qwen3-q4-event-ready.md)

The speed makes this Q8 profile suitable for short literal checks. The event result rules it out as the default for this repository's coding tasks. A Q4 score will measure the comparison on the same prompt. The Q8 grade alone says little about quantization quality across different checkpoint sizes.
