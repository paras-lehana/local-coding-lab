# Qwen4 release research · hosted Max and open 35B-A3B

**15 December · measure the cache precision trade-off.** All 13 dry
configurations passed with the same CPU Qwen4 artifact. At 128K, Q8/Q4
reduces the cache plan by 320 MiB compared with Q8/Q8. Q4 keys changed
more top-eight indexer selections in the authored test. Compare Q8/Q4
and Q8/F16 with Q8/Q8 on the weighted rule and code task.
[Cache plans and native controls](../../../reports/2026-12-15-qwen4-cpu-cache-precision-matrix.md)

**15 December · measure a smaller CPU-only scheduler arena.** The opt-in
DLL passed arithmetic parity against its matched stock build. The six
Qwen4 CPU dry contexts through 128K used a 1.20 MiB scheduler arena. The
16K compute plan grows by 67.71 MiB from 32/32 to 256/256. Weighted timing and
correctness retain their separate controls.
[Qwen4 scheduler preflight](../../../reports/2026-12-15-qwen4-compact-cpu-scheduler-preflight.md)

**15 December · distinguish Qwen4 scheduler and compute allocation.**
The live dry probe requested 556.14 MiB for scheduler metadata after loading
the model descriptors. The prior weighted run reports 14.47 MiB for its
compute buffer. The 256/256 workspace check retains a separate admission.
[Measured allocation and current gate](../../../reports/2026-12-15-qwen4-dry-batch-scheduler-allocation.md)

**15 December · check whether the server can restore the late-edit prefix.**
The pinned llama.cpp selector chose 13 tokens at 32/32 and left 256 fresh
tokens at 256/256 across the three late layouts. This adds a matched batch
comparison to the live checkpoint ladder. The changed-rule grade and the
memory profile still require native inference.
[Checkpoint replay](../../../reports/2026-12-15-qwen4-checkpoint-source-placement-replay.md)

**15 December · measure source placement in the larger Qwen4 packets.**
At both 49,123 and 98,332 input tokens, the late regional rule leaves
224 tokens after the common prefix when its value changes. The baseline
middle placement leaves about half the input to reprocess even if every
eligible token is reused. Compare actual reuse and answer quality under the
same Qwen4 checkpoint settings before changing the editor's source order.
[Token-level comparison](../../../reports/2026-12-15-qwen4-long-context-source-order.md)

**14 December · compare tool-history compatibility.** The HotRod
automatic arm matched the 1,765-token stock Qwen4 vector. `none`
removed the tool catalog while preserving all six exact file bodies.
A matched primer increased the shared prefix from 11 to 1,000
tokens. Client-side tool execution checks are required for the final-only
comparison. [HTTP history evidence](../../../reports/2026-12-14-hotrod-six-file-tool-history.md)

**14 December · qualify effective HotRod KV placement.** The compiled
Windows policy put 128K INT8 in host streaming mode on 304 of 332
recorded samples. At lower available RAM it produced a full VRAM
allocation estimate. A separate environment override control proved
that the auto decision and effective layer placement can differ.
[Exact placement and byte-count replay](../../../reports/2026-12-14-hotrod-windows-kv-policy-replay.md)

**14 December · match the request at the HTTP engine boundary.**
HotRod's real template and tokenizer reproduced all eight stock
vectors from the frozen 64K and 128K JSON packets. Its answer-room
policy logged a 512-token thinking budget for each 1,024-token cap.
The mock engine exercised HTTP and SSE. Native quality is pending.
[Exact frontend comparison](../../../reports/2026-12-14-hotrod-occupied-http-frontend.md)

**14 December · verify the exact 64K and 128K token vectors.** The
pinned HotRod text input code returned all IDs from all eight frozen
packets through a real Windows pipe. The longest request carried
98,332 IDs. Exact boundary controls passed at both sizes. Quality and
KV residency still need the weighted trials.
[Windows input evidence](../../../reports/2026-12-14-hotrod-occupied-stdin-witness.md)

**14 December · queue three matched weighted HotRod lookup arms.**
The installed parser accepted direct, mapped with prefetch and
mapped demand reads. Authored transport controls withheld the
request on four startup mismatches. The native observer follows
the current Bolt and LFM3 queue and retains the existing RAM and
VRAM thresholds. [Exact preflight and request](../../../reports/2026-12-14-hotrod-lookup-matrix-native-registration.md)

**14 December · reproduce the shared-shard expert-read cost.** A
4 KiB view of the Qwen4 lookup shard slowed its 48-wide unbuffered
expert-read batch by 2.16–2.34×. A view of its sibling shard was
within 2.1% of the corresponding bare runs. This verifies a Windows
storage constraint for the planned lookup/expert placement matrix.
[Exact windows and paired reads](../../../reports/2026-12-14-hotrod-windows-expert-shard-overlap.md)

**14 December · compare mapped and direct lookup on varied history.**
The same-build HotRod reader measured 129.45 s with direct lookup
and 11.84 s with prefetched mapping across the three exact phases.
The mapped process occupied about 384 MiB at peak versus 62.39 MiB
for direct. Every sampled value matched. The lookup shard also holds
109 expert projections, so retain the mapped expert route during
the first full-model lookup A/B.
[Native Windows lookup comparison](../../../reports/2026-12-14-hotrod-qwen4-mapped-lookup.md)

**14 December · current local Qwen4-35B evidence.** Stock Q4_K_M
high/512 leads linked instructions and the verified Continue edit.
On HotRod's varied 49,510-token history, increasing lookup capacity
from 32,768 to 262,144 rows reduced repeat reads by 28.63%. The lookup
test completed before the first weighted HotRod request. The
changed-rule editor repeat, Copilot save and matched engine results
remain open. [Task rankings](../../tasks/2026-12-11-december-article-review/2026-12-13-article-decisions-and-current-ranks.md#best-measured-model-by-task) ·
[Native lookup results](../../../reports/2026-12-14-hotrod-varied-64k-native-ple-witness.md)

**5 December correction for the new 35B-A3B release.** Qwen now publishes [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) with open Apache-2.0 weights. Three ggml-org Q4_K_M shards were verified by remote metadata, totaling 32,897,838,496 bytes. The earlier empty searches below describe their stated timestamps. The [local trial plan](../../tasks/2026-12-05-qwen4-35b-plan/plan.md) gives the new evidence and next steps. Local execution is pending.

Verified 2 December 2026. This is a **research record, not an inference report**. No new load, latency, coding score, memory peak or editor result is claimed. Follow the [living campaign plan](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md) for admission, fixtures, execution and retirement.

**Latest refresh:3December10:42:48UTC.** Root rechecks the publisher announcement
and saves bounded exact official-publisher metadata. The Qwen4 query again
returns `[]` with no next page; the Qwen3.8 query returns six repositories,
including27B, Flash-Next and2.4T-A95B plus their FP8 variants. See the
[sanitized discovery receipt](../../../reports/2026-12-03-qwen-release-discovery.json).
This is availability research only. Community Qwen4 names or a `qwen4_exp`
architecture tag do not establish an official new trained release. No local
Qwen4 checkpoint/quantization is verified, installed or tested by this refresh.
[Qwen announcement](https://qwen.ai/blog?id=qwen4-max).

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

## 3 December IST availability refresh

At2December19:51:21UTC (3December01:21:21IST), the same unauthenticated
official-publisher API query returned HTTP200 with the raw body `[]` and no
pagination Link header. The local receipt retains the exact response body;
an earlier PowerShell array-wrapper serialization is explicitly superseded for
interpretation. This is a dated negative search, not proof against a future
release or repositories under a different publisher-linked identity.

The publisher's17November Chinese release also distinguishes hosted Max from
forthcoming smaller open weights. No local Qwen4 load or quantization test was
performed; the availability gate remains open. [Publisher release](https://data.alibabagroup.com/ecms-files/1532295521/33590049-ecd7-48f7-a7ee-d2632448fd00/%E3%80%90%E6%96%B0%E8%81%9E%E7%A8%BF%E3%80%91%E9%98%BF%E9%87%8C%E5%B7%B4%E5%B7%B4%E6%8E%A8%E5%87%BA%20Qwen4-Max%20%E6%89%93%E9%80%A0%E5%85%A8%E6%96%B0%20AI%E5%B7%A5%E4%BD%9C%E3%80%81%E5%89%B5%E6%84%8F%E5%8F%8A%E6%8E%A2%E7%B4%A2%E5%A4%A5%E4%BC%B4.pdf).
