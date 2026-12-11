# Sarvam: separate device, base, coding and decision models

**11 December · compact Sarvam 30B route.** Bounded metadata verified a single Indic IQ2_M file at **10.28 GiB**, saving **7.95 GiB** against the official Q4 pack. It uses the same `bailingmoe2` dispatch and correctly labels all 256 fallback bytes. The alternative Q2_K uses a different architecture name and old byte labels, so prioritize the Indic pack when storage admits. [Compact Sarvam 30B checklist](../2026-12-11/sarvam-30b-iq2-m-indic.md)

**10 December · larger quant and current fit.** The original 105B has a publisher Q4_K_M GGUF in nine shards totaling **64.20 GB**. The separate 105B-1711 lists four text NVFP4 safetensor shards totaling **64.64 GB** and an optional **5.51 GB** draft. The original GGUF transfer needs **72.30 GiB** available with the existing reserve. The observed E-drive snapshot had about **14.43 GiB** free. Both releases exceed this transfer budget. Start with the already-pinned Sarvam-30B when its exact artifact fits. A 1711 comparison also needs a supported local runtime. [Verified shard manifest and disk calculation](../../../reports/2026-12-10-chariot-sarvam-artifact-refresh.json) · [Publisher release](https://www.sarvam.ai/blogs/sarvam-105b-1711)

Verified 2 December 2026. This is a **research record, not an inference report**. No new load, latency, coding score, memory peak or editor result is claimed. Follow the [living campaign plan](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md) for admission, fixtures, execution and retirement.

## Family distinctions

Sarvam Edge announces on-device ASR 74M, TTS 24M and translation 150M. Approximate deployed footprints are not verified download sizes; public weight/SDK artifacts and local license were not established. These products require speech/translation tests, not coding scores. [Publisher Edge announcement](https://www.sarvam.ai/blogs/sarvam-edge).

Sarvam-1 is explicitly a base text-completion model, despite generic hosted application widgets showing chat examples. Its Llama architecture and small community GGUF make it a possible completion control, not an instructed coder. The publisher specifies a noncommercial license and 8K context. [Original card](https://huggingface.co/sarvamai/sarvam-1).

Sarvam-30B is a MoE with 2.4B nonembedding active parameters, GQA and 19 layers. Its configuration allows 131072 positions; published evaluations used 65536. This makes it a concrete larger Indic coding/tool candidate, subject to local compatibility and memory admission. [Publisher](https://huggingface.co/sarvamai/sarvam-30b).

Sarvam-105B-1711 is a newer post-training checkpoint, distinct from the older 105B GGUF. It uses MLA, grouped routing and a mixed NVFP4/MXFP8 checkpoint. Its configuration permits 163840 positions. These facts do not establish long-context retention on this PC. [1711 publisher](https://huggingface.co/sarvamai/sarvam-105b-1711).

## Artifact pins

Repository: [RichardErkhov/sarvamai_-_sarvam-1-gguf](https://huggingface.co/RichardErkhov/sarvamai_-_sarvam-1-gguf/tree/a906fc534595f18deb69801385952ea9cf014a25). Revision: `a906fc534595f18deb69801385952ea9cf014a25`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| sarvam-1.Q4_K_M.gguf | 1 | 1,547,736,672 | 1.548 |
| sarvam-1.Q8_0.gguf | 1 | 2,685,326,944 | 2.685 |

[Immutable API file metadata](https://huggingface.co/api/models/RichardErkhov/sarvamai_-_sarvam-1-gguf/revision/a906fc534595f18deb69801385952ea9cf014a25?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

Repository: [sarvamai/sarvam-30b-gguf](https://huggingface.co/sarvamai/sarvam-30b-gguf/tree/54e15edbbcb112e7d6c69b612e5041973e953c2f). Revision: `54e15edbbcb112e7d6c69b612e5041973e953c2f`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Official Q4_K_M shard set | 6 | 19,570,785,664 | 19.571 |

[Immutable API file metadata](https://huggingface.co/api/models/sarvamai/sarvam-30b-gguf/revision/54e15edbbcb112e7d6c69b612e5041973e953c2f?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

Repository: [sarvamai/sarvam-105b-gguf](https://huggingface.co/sarvamai/sarvam-105b-gguf/tree/d4cbfe90292fa78f119ff088201df1901f5a6525). Revision: `d4cbfe90292fa78f119ff088201df1901f5a6525`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Older official Q4_K_M shard set | 9 | 64,202,142,560 | 64.202 |

[Immutable API file metadata](https://huggingface.co/api/models/sarvamai/sarvam-105b-gguf/revision/d4cbfe90292fa78f119ff088201df1901f5a6525?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

Repository: [sarvamai/sarvam-105b-1711](https://huggingface.co/sarvamai/sarvam-105b-1711/tree/e8a53d10330aa07c4ac007a9c3cb21524f0639e2). Revision: `e8a53d10330aa07c4ac007a9c3cb21524f0639e2`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Official mixed-format weight set | 5 | 70,146,590,250 | 70.147 |

[Immutable API file metadata](https://huggingface.co/api/models/sarvamai/sarvam-105b-1711/revision/e8a53d10330aa07c4ac007a9c3cb21524f0639e2?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

Repository: [sarvamai/sarvam-105b-1711-bf16](https://huggingface.co/sarvamai/sarvam-105b-1711-bf16/tree/a57c9d7a039433d097809c065ab6e71890950fd5). Revision: `a57c9d7a039433d097809c065ab6e71890950fd5`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Official BF16 weight set | 44 | 218,222,427,042 | 218.222 |

[Immutable API file metadata](https://huggingface.co/api/models/sarvamai/sarvam-105b-1711-bf16/revision/a57c9d7a039433d097809c065ab6e71890950fd5?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

Repository: [Do0rMaMu/sarvam-105b-1711-GGUF](https://huggingface.co/Do0rMaMu/sarvam-105b-1711-GGUF/tree/fae8df4c12e8acb539ff175f7c8a692f31574e27). Revision: `fae8df4c12e8acb539ff175f7c8a692f31574e27`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| sarvam-105b-1711-IQ2_M.gguf | 1 | 34,943,982,336 | 34.944 |
| sarvam-105b-1711-Q2_K.gguf | 1 | 38,950,263,552 | 38.950 |
| sarvam-105b-1711-IQ3_XS.gguf | 1 | 43,561,573,120 | 43.562 |
| sarvam-105b-1711-IQ3_M.gguf | 1 | 46,654,544,640 | 46.655 |
| Q4_K_M/ shard set | 2 | 64,210,459,616 | 64.210 |

[Immutable API file metadata](https://huggingface.co/api/models/Do0rMaMu/sarvam-105b-1711-GGUF/revision/fae8df4c12e8acb539ff175f7c8a692f31574e27?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

## Runtime and fit reasoning

The 1711 quantizer pins mainline llama.cpp `418fe97b5` and documents corrections for grouped sigmoid routing, selection bias and YaRN metadata. A generic DeepSeek conversion can load with the wrong behavior. Review its source and metadata before trusting quality; this is primary quantizer evidence, not publisher endorsement. Its separate DSpark draft requires additional hidden-state support and is deferred until a target-only baseline. [Conversion details](https://huggingface.co/Do0rMaMu/sarvam-105b-1711-GGUF).

Start 30B at 8K/16K before longer context. Compare supported thinking on/off, q8 CPU/GPU KV, and measured weight/expert placement. No Strata support is assumed. The current apps-open resource snapshot does not admit the larger 105B candidates; do not load merely because active parameter count is small. Low-bit capacity trials are not presumed syntax failures, and higher bit count is not a guarantee of correctness.

## Other Sarvam records

- Sarvam-M is an older 24B family. Its generic official GGUF repository contains BF16 weights; separate Q8 is 25,054,780,704 bytes. It is lower priority than the new candidates. [M](https://huggingface.co/sarvamai/sarvam-m), [Q8](https://huggingface.co/sarvamai/sarvam-m-q8-gguf).
- Sarvam-Translate uses Gemma3 architecture; publisher metadata lists GPL3 and its BF16 shards total 8,600,277,816 bytes. Test protected placeholders, identifiers, numbers and meaning separately from coding. [Translate](https://huggingface.co/sarvamai/sarvam-translate).
- Prism is a fixed-choice decision model, not a text generator. Its custom FP8 implementation calls for about 120 GB GPU memory. The published route is unsuitable for this rig. [Prism](https://huggingface.co/sarvamai/prism).

## Test applicability and status

| Variant | Relevant tests | Current disposition |
|---|---|---|
| Edge | ASR/TTS/translation accuracy and timing | Artifact access unverified; not tried |
| Sarvam-1 | Base completion, Indic text preservation | Not tried; chat/instruction ranking not applicable |
| 30B | Common code/files/tools; Hindi/Hinglish; context | Artifacts verified in metadata; inference not tried |
| 105B original and 1711 | Same tasks, separate lineage rows | Capacity/runtime qualification pending |
| Translate | Meaning and protected-token preservation | Not tried; separate scorecard |
| Prism | Fixed-choice calibration | Published runtime capacity incompatible here; no coding score |

No local strengths, bugs, memory peaks, latency or promotion are established by this record.
