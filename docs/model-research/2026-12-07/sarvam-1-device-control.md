# Sarvam-1 · local Indic completion control

**Queue position.** M23 is a separate trained identity in the existing roster. It follows the active Bonsai file, code and matched-cache work when the E-drive budget admits its pinned file. The candidate's purpose is to measure how efficiently a small model preserves and produces Indic script on this machine. The publisher describes Sarvam-1 as a base text-completion model with an 8,192-token context. Keep its results in a base-model cohort. Chat templates, instruction precedence, editing and native tool use require an instruction-tuned artifact with those features. [Publisher model card](https://huggingface.co/sarvamai/sarvam-1) · [Architecture config](https://huggingface.co/sarvamai/sarvam-1/blob/main/config.json) · [Current queue](../../tasks/2026-12-05-qwen4-35b-plan/2026-12-06-next-phase.md)

| Weight file | Exact bytes | SHA256 | Decision |
|---|---:|---|---|
| `sarvam-1-IQ4_XS.gguf` | 1,384,249,184 | `1d630290e6ea3b82de0812a0a5b8f3e05a7d5c8b418f5d5d7de60c1dffb6771e` | First fit check. At the 13.87 GiB E snapshot it leaves about 12.58 GiB before captured evidence and scratch space. Recheck physical space before acquisition. |
| `sarvam-1-IQ3_M.gguf` | 1,174,349,664 | `a953723a2f8513b2e706258e68edf711e3e1aaca88e9d771fd36c9978b1f1fc2` | Smaller fallback if the initial file and evidence allowance exceed free disk. |
| `sarvam-1-Q4_K_S.gguf` | 1,468,299,104 | `c5fd250a21a64226599c5f6d9a550f976a6e1c8b5791da54433fef5763d0c5d9` | Retain for a later precision comparison. Its margin above the 12.5 GiB floor was about 2 MiB in the snapshot. |
| `sarvam-1.Q6_K.gguf` | 2,073,810,528 | `6a28d7e5461dac25917ba5cf56bf2f697ed8823e4a239b148f74c49271e47b2d` | Existing roster pin. It needs storage rotation before acquisition under the current reserve. |

The IQ4, IQ3 and Q4 records are from the converter's revision `3bcf10bf1d019a55a8824cb648eb1b990a05ed41`. The Q6 comparison comes from a second converter and has a separate provenance gate. Local timing or quality differences across those files may reflect both quantization and conversion. Model weights are downloaded by participants from the pinned sources. The publisher labels the base model's license noncommercial. [Converter and quant choices](https://huggingface.co/bartowski/sarvam-1-GGUF) · [Pinned Q6 record](https://huggingface.co/RichardErkhov/sarvamai_-_sarvam-1-gguf/tree/a906fc534595f18deb69801385952ea9cf014a25)

| Step | Frozen plan and disposition |
|---|---|
| 1 · identity and fit | Verify the selected file's byte count and SHA256. Read its own GGUF architecture, tokenizer, layout and EOS/BOS metadata. Document any discrepancy from the publisher config. Expect 28 Llama-family blocks and eight KV heads. Qualify one 2K slot on the pinned native CUDA runtime with conservative host and VRAM floors. |
| 2 · native continuation | Start with the publisher's Hindi Karnataka-capital example using a raw completion endpoint, temperature 0 and a short output buffer. Include English and Hindi matched completion prompts and collect unchanged returned text, completion cutoffs and native timing. Observe response before adding any identity credit. |
| 3 · token efficiency | Retain the UTF-8 input, exact tokenizer IDs and token count on a shared set of Hindi and English strings, with numbers, English identifiers in Hindi lines and Unicode paths. Disable automatic special tokens for the tokenizer-density comparison. Report both grapheme and token counts when available. |
| 4 · context and portability | Compare 2K against 4K reserved capacity while keeping the actual first prompt unchanged. Confirm cold versus repeat capture, exact text, attention allocation and available memory. Raise to 8K when output room fits. A base continuation prompted with demonstrations is a separate diagnostic. |
| 5 · separate capabilities | Record native system instructions, tool calls, selectable thinking effort and IDE agent editing as unsupported by this base-model evaluation. Test code continuation independently if a clean text prefix can establish an objective reference. Do not publicly rank its base scores against chat-agent answers. |
| 6 · report and continue | Publish exact configuration, original completion outcome, scripts supported, Hindi errors, token efficiency and remaining tests. Seal artifact disposition before any deletion. Add configuration rows and advance to the next eligible model. |

Status is **researched, not acquired or run**.
