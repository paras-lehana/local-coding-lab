# Qwen4: hosted release verified, local weights unverified

Verified 2 December 2026. This is a **research record, not an inference report**. No new load, latency, coding score, memory peak or editor result is claimed. Follow the [living campaign plan](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md) for admission, fixtures, execution and retirement.

## Identity and availability

Alibaba's 16 November announcement identifies Qwen4-Max as a hosted model with 2.4T total and 71B active parameters, native vision, and a one-million-token context limit. It says smaller open-weight releases are forthcoming. The official Qwen Hugging Face search returned no Qwen4 repositories during this review. This corrects the older “release unverified” label while preserving the distinction between an announced service and downloadable weights. [Publisher announcement](https://www.alibabagroup.com/en-US/document-2060139246777270272), [official repository query](https://huggingface.co/api/models?author=Qwen&search=Qwen4&limit=100).

| Item | Disposition |
|---|---|
| Hosted Qwen4-Max identity | Verified |
| Local checkpoint, immutable revision and weight hashes | Unverified; no official download found |
| Local quantization, license and runtime support | Unverified |
| Local coding, Hindi, long-context and vision tests | Not tried; artifact prerequisite missing |
| Paid hosted comparison | Not run |

## Why keep the candidate

The advertised context and vision capability are relevant to repository questions and document inputs. They do not establish file retrieval, instruction adherence or usable latency on this PC. Total parameter count is not a local quality ranking.

Next discovery must establish a publisher-linked checkpoint and its actual architecture, template, license and full artifact size. Do not substitute a similarly named community repository or invent Qwen4-27B/35B variants. Once artifacts exist, apply the common instruction/code tests and matched English/Hindi/Hinglish inputs. Vision input and image generation require distinct capability evidence.

No local quant, offload setting or reasoning control is recommended yet. Availability remains a dated research outcome, not a model-quality failure.
