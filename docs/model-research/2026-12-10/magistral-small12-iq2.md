# Magistral Small 1.2 24B 2509 · UD-IQ2_XXS

**11 December · isolate the thinking cue.** Magistral's embedded default system text explicitly asks for [THINK] blocks. Supplying a system message replaced that default. The 128-token ceiling remained configured in both native Jobs. Only the default-system replies activated it and emitted a distinct reasoning channel. Offline Jinja reproduced all four served prompt hashes. A new concise instruction restores the thinking markers in 181 and 353 rendered bytes for the greeting and Hindi request, respectively. Its inference is queued under the same CPU profile after Qwen3's capped-file retry. The separate Windows offline renderer exited with 0xC0000409. The new render evidence comes from the byte-verified Jinja comparison. [Exact render evidence](../../../reports/2026-12-11-magistral-concise-thinking-render.json)

**11 December · matched short system result.** The concise explicit system message changed native input from **124 to 21 tokens** for READY and from **145 to 42** for the Hindi path at the same 1.5 GiB cap, 2K slot and 128-token reasoning budget. The greeting improved from **181.77 to 22.16 s**. Hindi improved from a **600 s** reasoning-only deadline to an exact path in **33.30 s**. [Matched native pair](../../../reports/2026-12-10-mistral-m40-cpu2k-1p5-system-pair.json)

**11 December · Magistral default-system results.** At **1.5 GiB** resident, the original default-system greeting returned exact `READY` in **181.77 s**. The Hindi path reached the **600 s** deadline after emitting **423 reasoning characters** and zero visible answer characters. The native 128-token reasoning budget activated for both requests. Both used the same **320 MiB** f16 CPU KV allocation, and available Windows RAM stayed above **3.84 GiB**. The separate concise-system result is above. [Native receipt](../../../reports/2026-12-10-mistral-m40-cpu2k-1p5-default.json)

Magistral Small is Mistral's reasoning-tuned member of the dense 24B comparison. Its pinned template encodes `[THINK]` and `[/THINK]`. This trial tests the native reasoning budget and the separation of deliberation from the final answer. The model's vision and agentic behavior have independent checks. [Publisher](https://huggingface.co/mistralai/Magistral-Small-2509) · [Matched family](mistral-family-low-bit.md)

The verified **6.29 GiB** GGUF first deferred at **7.01 GiB** available system RAM against **8 GiB** required. The compact b13016 retry used four CPU generation and batch threads, a 2K slot, f16 K/V (**320 MiB**), mmap without initial prefetch, no GPU and a **3.5 GiB** peak working-set ceiling. It became ready in **7.03 s** and minimum available host RAM was **8.42 GiB**. Both replies stopped normally and the owned Job closed with identical monitored events. [Preload deferral](../../../reports/2026-12-10-magistral-small12-iq2-cpu2k-preload.json) · [Exact native settings and measurements](../../../reports/2026-12-10-magistral-small12-iq2-cpu2k-compact.json)

| Default-system input with native reasoning budget 128 | Input | First visible final | Total | Output | Exact |
|---|---:|---:|---:|---:|---|
| English `READY` | 124 tokens | 92.36 s | 98.00 s | 27 tokens | Yes |
| Hindi `logs/आज.txt` | 145 tokens | 390.83 s | 401.72 s | 135 tokens | No |

The Hindi reply translated the required path to `logs/today.txt`. The server activated the 128-token budget for both requests and forced the thought-closing sequence on the Hindi turn. Separate reasoning text was present in both requests. Sampling was greedy with seed 73 and 192 total output tokens. Hindi prefill was only **30.60 s** of the **401.72 s** run. The most useful contrast with Mistral Small is that a shorter embedded prompt still gave a much slower Hindi final when the model chose to deliberate. The model scored **1/2** on raw literal accuracy. [Mistral Small matched CPU setup](mistral-small32-iq2.md)

| Remaining check | Planned control |
|---|---|
| System text and reasoning | Compare the same two literals with a short explicit system message and retain cap 128. Then compare lower, default and higher native budgets on the six-file and held-out code tasks. Record first visible output separately from the first reasoning event. |
| Tools and changed instructions | Exercise the native Mistral messages with one real file call per turn. Grade the six exact source deliveries, facts, grounded citations, facts from an updated file and abstention. |
| Coding, editor and precision | Run the frozen shared code suite and verify the saved edit from the dedicated VS Code workbench. Repeat the best two settings with Q4 after sufficient disk admission. |
| Vision and occupied context | Establish the pinned projector with the shared screenshot and omitted-image controls. Measure context reservations and actual recall at larger slot sizes. |
