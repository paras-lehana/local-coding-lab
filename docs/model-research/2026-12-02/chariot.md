# Chariot: announced model sizes, downloads not yet verified

**14 December ? check for the three announced Chariot text models.** The publisher's public Hugging Face catalog has three entries: the two Indic Shift tokenizer repositories and the ASR client. The current pinned trees list tokenizer configuration or hosted ASR examples, with zero checkpoint weight files. Keep all three announced text sizes pending downloadable weights and a model license.
[131K tree](https://huggingface.co/chariot-ai/indic-shift-131k/tree/e089f0bea40eaa008b30339e36fecbedccfadd5d) ? [262K tree](https://huggingface.co/chariot-ai/indic-shift-262k/tree/2fa057d28f073f4f3cbeb249dc3b21c73a5d042e) ? [ASR tree](https://huggingface.co/chariot-ai/chariot-1-asr-realtime/tree/bd5c7406d5385f2c99a49fbe702b73752ef91f2a)

**10 December · Chariot-1 ASR Realtime.** The publisher now lists an ASR repository alongside the two Indic Shift tokenizers. Its pinned tree has five small files, including an evaluation and a hosted API sample. The client reads an API key. The three announced text model sizes still await a verified downloadable release. Keep future code-switched speech tests separate from the frozen file and coding suite. [Exact artifact and client-source review](../../../reports/2026-12-10-chariot-sarvam-artifact-refresh.json) · [Publisher organization](https://huggingface.co/chariot-ai)

**7 December follow-up.** Both released Indic Shift tokenizers passed 20/20 full and streaming UTF-8 round trips. This includes the exact Hindi filename, tabs, code and Unicode joiners. The three announced LLM checkpoints still await verified downloadable weights. [Local tokenizer report](../../../reports/2026-12-07-chariot-indic-shift-tokenizer-control.json) · [Current availability and test plan](../2026-12-07/param1-and-chariot.md)

Verified 2 December 2026. This is a **research record, not an inference report**. No new load, latency, coding score, memory peak or editor result is claimed. Follow the [living campaign plan](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md) for admission, fixtures, execution and retirement.

## Identity and availability

The Indian government's 26 November launch release confirms Chariot's 10.7B, 1.7B and 745M model sizes. The largest is described as approximately 11B MoE with about 4B active parameters. “700M” is a rounded description, not a verified artifact identifier. The release also describes distinct speech products. [Government announcement](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2341725&lang=1&reg=48).

The three text checkpoint weights remain unverified. The publisher links its speech products and lists two Indic Shift tokenizers and the hosted ASR example. [Publisher site](https://chariot.in/) · [Publisher organization](https://huggingface.co/chariot-ai)

| Item | Disposition |
|---|---|
| 10.7B / 1.7B / 745M announcement | Verified |
| LLM checkpoint IDs, weights, quants and runtime | Unverified |
| LLM license | Unverified; tokenizer license is not model license |
| Local inference or coding score | Not tried |
| IndicShift tokenizer | Available research artifact; not an LLM |

## Concrete artifact

The tokenizer `chariot-ai/indic-shift-262k` was observed at revision `1457cdbad02f0841bcd024eff835fec2b7a92cc6`. Its card identifies Apache 2.0, with separate Unicode data licensing. It contains no model weight files. [Pinned repository](https://huggingface.co/chariot-ai/indic-shift-262k/tree/1457cdbad02f0841bcd024eff835fec2b7a92cc6).

## Proposed tests and decision

The distinct research proposition is Indic text handling in small models. Verify tokenizer round-trip and token counts on the same Hindi/English/Hinglish strings, while keeping token efficiency separate from answer correctness. After real LLM downloads exist, run identical source-grounded coding tasks, exact identifiers, mixed scripts and absent-fact checks.

TTS/ASR need separate licensed audio fixtures, entity/numeral accuracy and speech timing; they do not enter the coding leaderboard. Do not infer that an announced 745M model is locally available or instruction-tuned. Keep all three requested sizes in the availability ledger.
