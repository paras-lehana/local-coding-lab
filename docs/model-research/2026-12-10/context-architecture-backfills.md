# Context backfills for the 64 GiB Windows host

The first purpose of these three candidates is to test what happens when the same six-file and edited-history task runs on dense attention, a recurrent hybrid, and a sparse attention model. The exact GGUF prefixes and converter revisions passed the remote check. The installed llama.cpp source recognizes each architecture. Full transfers, backend load and actual response scores remain open. [Exact hashes and source pins](../../../reports/2026-12-10-granite-qwen32-k2-pinned-backfill.json)

| Checkpoint | First variant | Minimum E: free with existing reserve | First distinguishing test |
|---|---|---:|---|
| IBM Granite 4.0 H-Small, 32B / 9B active | IQ2_XXS, 7.59 GiB | 20.09 GiB | Measure attention K/V and separate recurrent snapshots through identical 4K and 8K cold, repeated and edited histories. Verify exact instructions and citations before trying a higher quant. |
| Qwen3-32B dense | IQ2_XXS, 8.40 GiB | 20.90 GiB | Pair capped thinking and off in the same 4K slot. Compare the short and six-file fixtures against Qwen3-14B, preserving the quant difference. |
| IFM K2 Horizon MoVA 36B / 4B active | Publisher Q4_K_M, 20.83 GiB | 33.33 GiB | Verify native choice of reasoning marker and exact file tool wire. Compare repeated and edited 8K history with Qwen4 and the hosted/model-card claims kept separate. |

## Granite 4.0 H-Small

IBM's pinned `config.json` sets **131,072** positions, **four** attention layers and **36** Mamba layers. The community GGUF advertises **1,048,576** tokens. Use 128K as the publisher configuration for capacity reporting. Measure smaller actual occupied inputs first. The four attention layers should use substantially less attention K/V than a 64-layer dense model at the same head geometry. Native allocation must still include recurrent state and checkpoint snapshots. Assess factual freshness after a middle edit and `UNKNOWN` when a mandatory file is omitted. Start with the normal template, whose inspected fields do not advertise a Qwen-style thinking switch. [IBM pinned config](https://huggingface.co/ibm-granite/granite-4.0-h-small/resolve/b8c0982bab7fde4eb48110f5a069527c008fab39/config.json) · [IBM model card](https://huggingface.co/ibm-granite/granite-4.0-h-small)

The exact template's offline b13016 render preserved the source body and whitespace. Null and empty tool-call content rendered identically. The explicit developer instruction also survived. The serialized model prompt omitted the client call ID, so start with one file tool per turn and verify parallel association separately. Removing the tool response removed its source text. Native file retrieval and answer quality remain open. [Offline prompt and tool evidence](../../../reports/2026-12-10-granite4-hsmall-tool-render.json)

## Qwen3-32B dense

The publisher and inspected GGUF declare **32,768** native context. Qwen documents YaRN for up to **131,072**. Keep that scaling out of the short baseline, where it can change behavior. Test the publisher's recommended sampler separately from the deterministic comparison. Fit and correctness of the low-bit file need their own evidence before making a size-only recommendation. [Qwen publisher guidance](https://huggingface.co/Qwen/Qwen3-32B) · [Pinned quant](https://huggingface.co/bartowski/Qwen_Qwen3-32B-GGUF/tree/533fbb1ae5f2ce96c9171acc169e1f68f9352eca)

The two remaining 32B Qwen2-family checkpoints have same-converter IQ2_XXS files within **832 bytes** of each other. Qwen2.5-Coder-32B-Instruct takes **9,028,250,592 bytes** and DeepSeek-R1-Distill-Qwen-32B takes **9,028,249,760 bytes**. Both need about **20.91 GiB free** with reserve. The two exact prefixes identify `qwen2`. Compare deterministic Python, SQLite and TypeScript answers at the same native slot and time budget, then test the R1 reasoning policy separately. This holds disk footprint nearly constant while comparing the coding and reasoning checkpoints. [Exact pair and transfer pins](../../../reports/2026-12-10-dense-coder32-r1-distill32-lowbit-alternatives.json)

## K2 Horizon MoVA

The exact publisher Q4 header declares **524,288** context and marks both `enable_thinking` and `reasoning_effort`. The publisher's public series begins at Q4_K_M for this final checkpoint. Native effort parsing, tool routing and the memory curve still require testing. K2 follows the smaller architecture pair if fresh storage supports the full artifact. [Publisher model](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) · [Exact publisher conversion](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF/tree/ee39be74ac2cfe841af7895b5a420a105ad1b9a8)

The publisher uses high effort, temperature 1.0 and top-p 0.95 and lists XML, typed XML and JSON tool formats. The first local 2K diagnostic keeps the lab's deterministic short prompts and a 128-token thinking ceiling. Compare the publisher sampler and each actual tool serialization after the first supported native load. [Publisher API settings](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B#api-usage)

The backfill worker is queued after the already staged candidates' compact retries. It checks the exact weight and current E: free bytes independently for each candidate. Each short CPU trial uses a single 2K slot, a fresh RAM and commit sample and a fixed 600-second request limit. Longer occupied-context and higher-precision work follows the first real response.
