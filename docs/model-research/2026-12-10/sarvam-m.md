# Sarvam-M 24B · local multilingual control

Sarvam-M is Sarvam AI's instruction-tuned derivative of Mistral Small 3.1 24B Base. It gives the lab a comparison between a multilingual post-training choice and the Mistral Small/Devstral family on the same Windows host. The publisher documents binary thinking for the local checkpoint. Its hosted API labels `low`, `medium` and `high` all enable the same mode. Start with native off/on and matched deterministic sampling before trying the publisher's two temperatures. [Publisher card and sampling](https://huggingface.co/sarvamai/sarvam-m)

| Step | Condition and score |
|---|---|
| First transfer | Verify the exact 7,207,034,944-byte IQ2_XS and retain the 12.5 GiB E: reserve. It needs 19.21 GiB free for a cold transfer. |
| First native comparison | Windows llama.cpp b13016 no-prefetch mmap, one 4K CPU f16 slot, four threads, seed 73 and 512 output tokens. Run identical English and Hindi literal pairs with `enable_thinking` off/on and temperature 0. |
| Publisher sampler | On the same artifact and context, compare temperature 0.2 off and 0.5 on with the deterministic controls. Track first visible answer and marker parsing independently. |
| Real instructions | Supply the exact six frozen sources and grade nine facts, eight citations and the absent field. The inspected Q2 and Q4 chat templates have no native tool syntax. Report any client-mediated file read separately from a supplied-source replay. |
| Coding and languages | Preserve identifiers such as `logs/आज.txt` and test local-language comments without renaming APIs. Use isolated tests for the bilingual Python, TypeScript and SQL tasks. Repeat with the pinned Q4_K_M if space permits. |
| Context and editor | Measure 4K occupancy first and then native repeat, changed-middle rule and omitted-source cases. A saved edit through the dedicated workbench requires actual source delivery and disk evidence. |

**Queue status.** The exact IQ2_XS comes after the owned LFM3 QAD retry. If E: lacks the precise transfer budget, the only staged rotation contingency is the inactive reported Dory Q5_K_M file, and only when its 3,673,288,864 bytes close the measured gap. The rotation verifies restoration, full file hash and deployment ownership before removing a file. The Dory model's remaining comparisons and original evidence stay on its record. No Sarvam-M native result is recorded yet. [Exact Sarvam weights](../../../reports/2026-12-10-indic-lower-quant-and-patram-artifacts.json) · [Template details](../../../reports/2026-12-10-indic-gguf-template-and-context-preflight.json) · [Dory current results](../../tasks/2026-12-07-dory-4b/dory-4b-q5.md)
