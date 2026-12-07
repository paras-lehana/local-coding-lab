# Next Hindi instruction and tokenizer checks

## Param-1 2.9B Instruct

Param-1 gives the Hindi device lane a small instruction-tuned comparison for Sarvam-1's base completion result. The publisher describes an English/Hindi SFT checkpoint with 2,048 native positions and Apache 2.0 licensing. The publisher repository has an access gate. A separate community GGUF conversion is publicly listed and declares the same source checkpoint. Confirm the actual GGUF architecture and tokenizer before inferring model compatibility. [Publisher model card](https://huggingface.co/bharatgenai/Param-1-2.9B-Instruct) · [Community conversion](https://huggingface.co/arunmcops/Param-1-2.9B-Instruct-GGUF)

| Fit order | GGUF filename | Bytes | Expected SHA256 |
|---|---|---:|---|
| Baseline | `Param-1-2.9B-Instruct-Q4_K_M.gguf` | 1,820,317,888 | `11bbaa8d5c6d6d7c6ec64947f5a4b5bb29ecebe6642a10ecd42404039ece23c0` |
| Higher precision | `Param-1-2.9B-Instruct-Q6_K.gguf` | 2,353,426,304 | `317a9a6bc35dba363b0067a3955c799385157a1f96c7a89673a8beb949b492ae` |
| Lower-storage diagnostic | `Param-1-2.9B-Instruct-Q3_K_M.gguf` | 1,534,151,968 | `11c1bd2d6e3a04a80c7e6efb6ce7812bf6ee1e479def4657ad149fc63b2d1899` |
| Smallest diagnostic | `Param-1-2.9B-Instruct-Q2_K.gguf` | 1,271,710,752 | `78a660d5727926c4ff7e115db7a0ee8c403cad8d1614bb8d772dd9dacaba92ca` |

The artifact revision is `36bfaad11e8c494d982517f48e004de641def42f`. The original free space was about 12.56 GiB. The existing 12.5 GiB reserve and space for evidence apply to each acquisition. [Immutable converter metadata](https://huggingface.co/api/models/arunmcops/Param-1-2.9B-Instruct-GGUF/revision/36bfaad11e8c494d982517f48e004de641def42f?blobs=true) · [Current campaign cursor](../../tasks/2026-12-05-qwen4-35b-plan/2026-12-06-next-phase.md)

**7 December acquisition and CPU qualification.** Verified the inactive Qwen2.5-Coder 7B Q4 file before retiring it. The drive showed 16.87 GiB free after retirement. The pinned Param-1 Q4 file was fully downloaded and SHA256 verified. Its GGUF records 32 Llama blocks, eight KV heads and an 8,192-token metadata limit. The bounded reviewed CPU-only trial used the publisher's 2,048-token limit and completed both prompts. Its embedded Jinja bytes match the publisher's Git blob, and the offline render covered system/user/assistant, tool calls and tool responses. [Exact retirement receipt](../../../reports/2026-12-07-qwen25-coder7-q4-storage-retirement.json) · [Artifact and template proof](../../../reports/2026-12-07-param1-2p9b-q4-static-artifact-review.json) · [Native model report](../../tasks/2026-12-07-param1-instruct/param1-q4.md)

1. Fetch the selected quant into physical E under its exact digest and confirm all bytes. Read the GGUF model, tokenizer, tensor, BOS/EOS and chat-template metadata. Compare the converter's declared source and the publisher config.
2. Qualify one conservative 2K slot. Render the actual system, user, and tool turns to check role support. Benchmark a bare greeting, Hindi/Hinglish responses, exact Unicode path preservation and the linked-file workflow only where the real token reserve fits. Long questions that exceed native input plus output room get an explicit capacity record.
3. Run the frozen short Python, TypeScript and SQL cases that fit, then the editor smoke case if the chat and tool-format checks qualify. Review original outputs before isolated execution.
4. Pair Q4 and Q6 on the same allowed questions with exact file and runtime pins. Record source lineage limits and separate output cap, context and reasoning failures. Reopen the corpus checks for genuinely stronger quality evidence.

## Chariot Indic Shift and the three announced LLM sizes

The government release names 10.7B, 1.7B and 745M Chariot-1 models. A fresh check of Chariot's public model organization and publisher links found both Indic Shift tokenizers and no verified downloadable weights for those three language models. Preserve the three model follow-ups and track tokenization separately. [Government launch](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2341725&lang=1&reg=48) · [Publisher model organization](https://huggingface.co/chariot-ai) · [Previous Chariot review](../2026-12-02/chariot.md)

The 131K tokenizer is publicly pinned at `4f3b4a812b6025d1e988b7005483df75879ff92b`; the 262K tokenizer is pinned at `1457cdbad02f0841bcd024eff835fec2b7a92cc6`. Both are listed under Apache 2.0. The published `indic-shift` 1.0.0 wheel is 6,526,992 bytes with SHA256 `f789239a51df5caceb822b7fe43f9e32e78ab4b8aa482866ab19f73013de5234`. It requires the Rust-backed `tokenizers` Python package. Use the pinned local wheel and data. Record the actual chosen dependency artifact and avoid unpinned remote code in the runner. [Chariot research](https://chariot.in/news/indic-shift/) · [131K repository](https://huggingface.co/chariot-ai/indic-shift-131k) · [262K repository](https://huggingface.co/chariot-ai/indic-shift-262k) · [Published wheel](https://pypi.org/project/indic-shift/1.0.0/)

Freeze short bilingual fixture text before loading the tokenizers. Measure raw UTF-8 round trips, Hindi and English token counts, mixed-script transitions, numbers, code punctuation, whitespace and identifiers such as `logs/आज.txt`. Confirm streaming decode where the library supports it. Compare both vocabularies using the publisher API. Join against the original Sarvam exact tokenizer inputs for shared strings. A useful tokenizer may reduce prompt length. It does not replace the tokenizer that another already-trained checkpoint expects.

**Measured offline result.** Both Indic Shift 1.0.0 vocabularies round-tripped **20/20** exact UTF-8 fixtures in full and streaming decode. They preserved Devanagari filenames, tabs, Unicode joiners and decomposed accents. On the four exact shared Sarvam prompts, Sarvam used **45** tokens, Indic Shift 131K used **38**, and Indic Shift 262K used **37**. This measures those four strings and the two published tokenizer artifacts. Chariot LLM responses remain unobserved. [Local tokenizer fixture report](../../../reports/2026-12-07-chariot-indic-shift-tokenizer-control.json)

Create separate deployment rows once model weights become available. Verify each size's artifact, license and architecture before trying GGUF or Strata. Then compare long literal retention, Hindi/Hinglish tool calls, executable code and normal VS Code under matched source and scoring conditions.
