# Can a tested local model hold the editor conversation?

**Qwen4 is still my first choice for the coding trial. Use the smaller
Continue workflow first.** Its three archived inputs were 1,399,
1,601 and 1,746 tokens. A different task in remote Copilot reached
73,663. That would need **90,047 tokens** including the requested
16,384-token reply. The largest completed Qwen4 slot in the frozen
ledger was 16,384. A 128K label in an editor does not allocate that
capacity on the backend.

[All 58 models](#all-58-checkpoints) · [Counts and evidence](2026-12-18-editor-slot-budget.json) ·
[Measure a request](../experiments/editor-budget/README.md) ·
[Local quality rankings](2026-12-18-rtx3080-decision.md)

## What moved the limit

I replayed [44 requests from two remote VS Code windows](2026-12-18-copilot-remote-editor.md)
through each available text template. Each profile saw the same four
chats, including tool returns. The most expensive Qwen4 request was
the delayed response on host A after five user messages. Host B
peaked at 30,939 input tokens. Both had the same fixture. Their
extensions supplied different catalogs and tool lists.

| Qwen4 control | Largest input | With the 16,384 reply | Space left in 65,536 |
|---|---:|---:|---:|
| Original | 73,663 | 90,047 | −24,511 |
| Keep the first update and every subsequent change | 50,427 | 66,811 | −1,275 |
| Keep only the two tools used | 57,991 | 74,375 | −8,839 |
| Apply both controls | 34,755 | 51,139 | +14,397 |

The repeated updates cost 23,236 tokens. Schema selection saved 15,672
on this request. Combining both took out **52.8%** of the input and
kept the exact original and revised file text in this replay. Even the
combined request exceeded a 32K slot before allowing a reply. With
both controls and the 16K reply, a 64K slot has room on paper. With
the original full toolset, the tested 98,304 input allowance inside
a 131,072 profile would leave 24,641 input tokens of client headroom.
Neither large Qwen4 slot has been proven with this traffic on this PC.

**Smallest useful correction.** Build a dedicated VS Code tool set
that exposes only the required read and edit actions. Verify it on
both hosts before considering any change to instruction delivery.
Never discard a changed catalog, the first update, a tool return or
a real instruction file. The existing [fresh chat control](2026-12-18-copilot-catalog-cost.md)
observed fewer repetitions, but also used a different task.

## What the other models change

With their recorded reference slots, **none of 44 comparable
checkpoints** could hold all 44 original requests and the full reply
allowance. Original Flint at 73,728 came closest with 42/44. It was
the only one that fit all 44 if the reply allowance was reduced to
1,024. That small budget could leave little room for reasoning and
implementation. It is a diagnostic setting.

| Profile | Reference slot | Peak original | Peak with both controls | Original fits /44 | Both fit /44 |
|---|---:|---:|---:|---:|---:|
| Recursive Flint Q3_K_XL | 73,728 | 68,390 | 31,919 | 42 | 44 |
| Gemma 4 12B QAT | 73,728 | 74,219 | 35,753 | 40 | 44 |
| Gemma 4 26B A4B and 31B QAT, each | 65,536 | 74,219 | 35,753 | 38 | 44 |
| Qwen3.6 35B Q4 | 65,536 | 73,759 | 34,851 | 37 | 44 |
| Qwen3.8 Flash-Next Q2 | 32,768 | 73,837 | 34,929 | 0 | 20 |
| Qwen4 35B Q4 | 16,384 | 73,663 | 34,755 | 0 | 0 |
| Inkling 2 Mini IQ2 | 4,096 | 84,071 | 38,870 | 0 | 0 |

Across these 44 checkpoints the smallest peak input was GPT-OSS 20B
at 66,614 and the largest was Inkling at 84,071. Those figures measure
formatting and tokenization. No answer was generated. The table uses
a 16,384-token reply allowance even when a smaller slot cannot possibly
reserve it. The 1K columns below expose that distinction.

Two models would fit the whole traffic after removing repeated updates
alone, one after changing the tool list alone, and seven after both.
Qwen3-Coder-Next and LFM2.5 24B join the five successful combined
profiles shown above. The older [52K Qwen3.6 and Gemma 4 tests](2026-12-13-archived-long-history-verification.md)
establish useful long-input behavior on a different task. They make
those two the next long-context controls after Qwen4.

**Flash-Next needs a separate comparison.** The Q2 entry uses the
embedded GGUF template rendered by llama.cpp and the 32K size of the
[Strata greeting](2026-11-09-flash-q2-static-qualification.json).
Strata uses its own frontend. The earlier 128K IQ3 history run reached
51,534 tokens and returned an empty final. No successful 128K answer
or matched Strata rendering is implied here.

## All 58 checkpoints

Each name links to its model report. The header is the first ten
characters of the exact input metadata hash. The JSON records the
filename, full hashes, slot witness, all counts, and separate controls
for Inkling Compact32, Qwen3.6 Q6 and a Flint preview. Each of those
three had the same token counts as its corresponding primary header.
This says nothing about the quality of the different weights.

The four central columns count requests out of 44 with room for
16,384 output tokens. The next two reserve 1,024. Continue counts
three separate historical inputs with a 1,024-token reply each.
A dash means a reference or required delivery check was unavailable.
Only a fit for every request can cover the full trace. Totals count
each request independently, even after an earlier one would have failed.

| Checkpoint and model report | Header | Delivery | Slot | Original | First update | Two tools | Both | Original 1K | Both 1K | Continue 1K |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Qwen3-Next-80B-A3B-Instruct](../docs/tasks/2026-11-09-qwen3-next80-instruct/2026-11-09-qwen3-next80-instruct-v0.11.0.md) | `ec347a140c` | intact | — | — | — | — | — | — | — | — |
| [flint](../docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | `c922e98cbb` | intact | 73,728 | 42 | 44 | 44 | 44 | 44 | 44 | 3 |
| [Qwen3.6-35B-A3B](../docs/tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md) | `6ccc842289` | intact | 65,536 | 37 | 37 | 43 | 44 | 43 | 44 | 3 |
| [gemma-4-26B-A4B-it](../docs/tasks/2026-10-24-gemma26-coverage/2026-10-24-gemma26-v0.9.0.md) | `9d9bc0f7a5` | intact | 65,536 | 38 | 38 | 43 | 44 | 43 | 44 | 3 |
| [GLM-4.7-Flash](../docs/tasks/2026-11-09-glm47-flash/2026-11-09-glm47-flash-v0.11.0.md) | `738d4b53c7` | intact | 32,768 | 0 | 0 | 22 | 22 | 22 | 37 | 3 |
| [gemma-4-31B-it](../docs/tasks/2026-11-09-gemma4-31b/2026-11-09-gemma4-31b-v0.11.0.md) | `755ed8a713` | intact | 65,536 | 38 | 38 | 43 | 44 | 43 | 44 | 3 |
| [Qwen3-Coder-30B-A3B-Instruct](../docs/tasks/2026-11-09-qwen3-coder30/2026-11-09-qwen3-coder30-v0.11.0.md) | `52ffb6ed83` | intact | 32,768 | 0 | 0 | 22 | 22 | 22 | 37 | 3 |
| [Kimi-Linear-48B-A3B-Instruct](../docs/tasks/2026-11-09-kimi-linear-48b/2026-11-09-kimi-linear-48b-v0.11.0.md) | `4f79787cf1` | intact | 32,768 | 0 | 0 | 22 | 22 | 22 | 39 | 3 |
| [Qwen3-Coder-Next](../docs/tasks/2026-11-09-qwen3-coder-next80/2026-11-09-qwen3-coder-next80-v0.11.0.md) | `6594d6695b` | intact | 65,536 | 37 | 37 | 43 | 44 | 43 | 44 | 3 |
| [LFM2.5-24B-A2B](../docs/tasks/2026-10-20-lfm25/2026-10-20-lfm25-24b-a2b-qad-q4-v0.10.0.md) | `9cdafaeace` | intact | 65,536 | 37 | 37 | 43 | 44 | 43 | 44 | 3 |
| [Qwen3.8-27B](../docs/tasks/2026-10-26-qwen38-dense/2026-10-26-qwen38-dense-v0.10.0.md) | `1a43a7e7a8` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 9 | 3 |
| [Groot-19B-A3B-261023](../docs/tasks/2026-11-03-groot/2026-11-03-groot-19b-a3b-apps-open-v1.0.md) | `7744371c83` | intact | — | — | — | — | — | — | — | — |
| [gemma-4-12B-it](../docs/tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md) | `0b4192b22c` | intact | 73,728 | 40 | 44 | 43 | 44 | 43 | 44 | 3 |
| [Qwen3.8-Flash-Next](../docs/tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md) | `39ad23a01c` | intact | 32,768 | 0 | 0 | 20 | 20 | 22 | 37 | 3 |
| [Dhir-2B](../docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) | `324ee00c80` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 12 | 3 |
| [Dhir-5B-A1.7B](../docs/tasks/2026-12-03-dhir5/2026-12-03-dhir5-v0.13.0.md) | `824e63ed4d` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 12 | 3 |
| [Qwen3.5-9B](../docs/tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md) | `972928d0e3` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 10 | 3 |
| [Qwen3.5-4B](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | `6a58efecad` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 10 | 3 |
| [Qwen3-1.7B](../docs/tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md) | `f7aa9f96b0` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 16 | 3 |
| [Qwen3-4B-Instruct-2507](../docs/tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md) | `ed60715dff` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 16 | 3 |
| [Qwen3-4B-Thinking-2507](../docs/tasks/2026-12-04-qwen3-thinking2507/2026-12-04-qwen3-thinking2507-v0.13.6.md) | `85ca0a8d08` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 16 | 3 |
| [Qwen2.5-Coder-7B-Instruct](../docs/tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md) | `d9db69ffd2` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 16 | 3 |
| [Qwen3.5-2B](../docs/tasks/2026-12-04-qwen35-2b/2026-12-04-qwen35-2b-v0.13.8.md) | `530cebd791` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 10 | 3 |
| [Qwen3.5-0.8B](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md) | `76b06ce4c0` | intact | 32,768 | 0 | 0 | 21 | 21 | 22 | 37 | 3 |
| [Qwen3-0.6B](../docs/tasks/2026-12-03-qwen3-dense/qwen3-06b-q8.md) | `31c3538977` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 16 | 3 |
| [granite-4.0-h-tiny](../docs/tasks/2026-12-04-granite/2026-12-04-granite-h-tiny-v0.13.10.md) | `cd77672c7b` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 18 | 3 |
| [LFM2.5-1.2B-Instruct](../docs/tasks/2026-12-04-lfm25-12b/2026-12-04-lfm25-12b-v0.13.11.md) | `4e730e7421` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 2 | 3 |
| [Phi-4-mini-instruct](../docs/tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md) | `7b918522a4` | incomplete delivery | 16,384 | — | — | — | — | — | — | — |
| [Qwen3-8B](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | `0fced535f1` | intact | 32,768 | 0 | 0 | 22 | 22 | 22 | 37 | 3 |
| [gemma-3-4b-it](../docs/tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md) | `57f4791039` | render rejection | 4,096 | — | — | — | — | — | — | — |
| [Qwen4-35B-A3B](../docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | `dbad0e290b` | intact | 16,384 | 0 | 0 | 0 | 0 | 0 | 11 | 3 |
| [Ternary-Bonsai-2.5-27B-GGUF](../docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | `48bfffe3e4` | isolated vocabulary | 8,192 | — | — | — | — | — | — | — |
| [sarvam-1](../docs/tasks/2026-12-07-sarvam1/sarvam1-iq4xs.md) | `60792eb2ba` | render rejection | 8,192 | — | — | — | — | — | — | — |
| [Param-1-2.9B-Instruct](../docs/tasks/2026-12-07-param1-instruct/param1-q4.md) | `7fc1501cee` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [Olmo-3-7B-Think](../docs/tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md) | `603a40e9f5` | incomplete delivery | 2,048 | — | — | — | — | — | — | — |
| [NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16](../docs/tasks/2026-12-07-dory-4b/dory-4b-q5.md) | `d9a5b01fb9` | isolated vocabulary | 4,096 | — | — | — | — | — | — | — |
| [gemma-3-12b-it](../docs/tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md) | `7cd2c1dfac` | render rejection | 4,096 | — | — | — | — | — | — | — |
| [Qwen2.5-Coder-14B-Instruct](../docs/tasks/2026-12-07-qwen25-coder14/qwen25-coder-14b-q4.md) | `cf21c47c2d` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [DeepSeek-R1-Distill-Qwen-14B](../docs/tasks/2026-12-07-deepseek14b/deepseek-r1-distill-qwen-14b.md) | `ba3224720f` | incomplete delivery | 4,096 | — | — | — | — | — | — | — |
| [LFM3-1.7B](../docs/model-research/2026-12-09/lfm3-17b.md) | `d91e909000` | intact | 8,192 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [NVIDIA-Nemotron-3.5-Bolt-E4B-BF16](../docs/model-research/2026-12-09/nemotron-bolt-e4b.md) | `1a54a4eb8e` | intact | 8,192 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [Devstral-Small-2507](../docs/model-research/2026-12-10/devstral-small-2507-iq2.md) | `c421d84fb7` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [Param-1-7B](../docs/model-research/2026-12-10/param1-7b-base-q2.md) | — | missing template | 2,048 | — | — | — | — | — | — | — |
| [Qwen3-14B](../docs/model-research/2026-12-10/qwen3-14b-iq3-xxs.md) | `c053a894e9` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [Param2-17B-A2.4B-Thinking](../docs/model-research/2026-12-10/param2-17b-low-bit.md) | `fbbe3fbafd` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [sarvam-m](../docs/model-research/2026-12-10/sarvam-m.md) | `ac8e2e2cbd` | render rejection | 4,096 | — | — | — | — | — | — | — |
| [Mistral-Small-3.2-24B-Instruct-2506](../docs/model-research/2026-12-10/mistral-small32-iq2.md) | `0c5cf93171` | render rejection | 4,096 | — | — | — | — | — | — | — |
| [Magistral-Small-2509](../docs/model-research/2026-12-10/magistral-small12-iq2.md) | `e4771f1292` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [Inkling-2-Mini](../docs/model-research/2026-12-02/inkling.md) | `908aa930b1` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [Flint-v1.1](../docs/model-research/2026-12-10/flint11-reap50-and-intact.md) | `257983aa53` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [granite-4.0-h-small](../docs/model-research/2026-12-11/granite4-h-small-iq2.md) | `7f3a88aa5f` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [Qwen3-32B](../docs/model-research/2026-12-11/qwen3-32b-iq2.md) | `2425cae3c7` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [K2-Horizon-MoVA-36B-A4B](../docs/tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) | `b8d8701a7e` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [Qwen2.5-Coder-32B-Instruct](../docs/model-research/2026-12-11/qwen25-coder-32b-iq2.md) | `b8839b2382` | intact | 2,048 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [DeepSeek-R1-Distill-Qwen-32B](../docs/model-research/2026-12-11/deepseek-r1-distill-32b-iq2.md) | `37b922592e` | incomplete delivery | 4,096 | — | — | — | — | — | — | — |
| [sarvam-30b](../docs/model-research/2026-12-11/sarvam-30b-iq2-m-indic.md) | `feaab9171c` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [gpt-oss-20b](../docs/model-research/2026-12-10/gpt-oss-20b-mxfp4.md) | `01fa929adc` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| [NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB](../docs/model-research/2026-12-11/nemotron-bolt-74b.md) | `73de7c82f7` | intact | 4,096 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |

## Reading the evidence

**Continue.** Forty-three of the 44 comparable checkpoints fit all
three historical Continue requests with both tool description checks
and the original output allowance. Qwen2.5-Coder 32B had only a
2,048-token reference. The separate Copilot and Continue traces used
different projects, tools and tasks. Compare the two clients on the
same assignment before making a general claim about overhead.

**Exclusions.** Of 58 identities, 46 retained all checked content.
Original Qwen3-Next and Groot had capacity stops, leaving 44 intact
profiles with usable reference sizes. The other 12 are listed below.
A rejection in this version of the formatter does not establish that
all versions of a model lack tool support.

| Outcome | Checkpoints | What happened |
|---|---|---|
| Render rejection | Gemma 3 4B, Gemma 3 12B and Sarvam-M | All 44 remote requests rejected in the text renderer. |
| Render rejection | Sarvam-1 and Mistral Small 3.2 | Each rejected 28 of the 44 requests, beginning at the first tool return. |
| Incomplete delivery | Phi-4 Mini, Olmo 3 7B Think, DeepSeek R1 Distill Qwen 14B and 32B | Zero of 52 distinctive tool descriptions found on request A11. Olmo also failed the four exact file checks there. A short render can hide dropped information. |
| Isolated vocabulary | Bonsai 2.5 PTQ1_0 and NVIDIA Dory 4B | The tensor-free Bonsai header could not validate its tied output. Omitted the Hadamard weight metadata from a copy. The stock loader did not recognize Dory. Used a Bolt 74B metadata container with the same tokenizer type and preprocessor. All original tokenizer fields and templates matched byte for byte in both diagnostics. Neither counts toward the 44. |
| Missing template | BharatGen Param-1 7B base | Two identical 16 MiB prefix reads confirmed a vocabulary and no embedded chat template. No substitute was assigned. |

**Slot evidence.** For the December ledger entries, take the largest
numeric effective slot in a completed row linked to the model report
or one of five reviewed earlier names. [Frozen export](2026-12-18-experiment-tables-merge-copy-work-v1/index.md).
For earlier models use the named launch, profile or model report
recorded in the JSON. These are examples of slot settings across
artifacts and runtimes. They do not establish a maximum, a fully
populated cache, or a completed answer at the projected input length.
The Qwen4 16K example completed 12,267 input tokens. No attempt
was made to resize a running backend or infer free memory from a
token count.

**Data collection.** Used the 18 installed model headers and archived
prefixes to select 23 local sources. Additional range reads of pinned
GGUF files supplied the missing profiles. The original Flash URL
omitted the quantization directory and returned HTTP 404. The
[verified restore path](2026-12-10-flash-q2-remaining-shard-rotation.json)
worked. Each accepted bulk range was checked against the remote size,
revision, linked SHA-256 and byte interval. The 38 accepted 16 MiB
ranges plus the second Param-1 confirmation transferred 624 MiB,
excluding small connectivity probes. Only metadata was retained from
those ranges. No whole weights were downloaded or retired.

**Method.** Each of 60 header profiles had 99 distinct inputs per
pass. There were 44 original requests, 44 reduced tool lists, four
requests with exact repeats to remove in each arm, and three Continue
controls. Identical inputs were reused within each profile. A second
pass reproduced every count or rejection and checked the rendered
content. Both passes used zero weight tensors. The CPU helper opened
no inference context. It used the [b13016 CPU libraries](2026-12-08-qwen4-35b-q4-8k-vocabulary-only-calibration.json)
and the [Dhir build](2026-12-02-dhir-cpu-build.json) for its two
architectures. No live request was rewritten.

For the 44 remote requests, checked all three complete rule texts,
the policy and implementation versions present in the history, and
one distinctive substring from every tool description. The check
accepts exact text or JSON escaping. It establishes presence only.
It cannot establish correct tool selection, source precedence or
reasoning. A profile had to pass on every request and control to be
classified as intact. The two-tool copies preserved both functions
used in the trace. They leave references to other capabilities in
the system messages. A real editor tool-selection test remains
necessary.

The counter reproduced [three archived Qwen4 server counts](2026-12-11-qwen4-continue-native-reasoning-context-cost.json),
the original and repeat-control counts for every remote request on
Qwen4, and [three other server reference counts](2026-12-13-ledger-transport-token-budgets.json)
for GLM-4.7, Kimi Linear and Qwen3-Coder 30B. One common renderer does
not reproduce every historical backend. No new model answer, memory
allocation measurement, throughput result or quality grade follows
from this study.

**Read the JSON.** In each model row, A1–A22 and B1–B22 follow the
[sealed trace](2026-12-18-copilot-remote-editor.json). Each entry holds
the four input counts in table order, minimum matched rule texts,
minimum matched file texts, minimum full-tool description matches and
minimum two-tool description matches. Null counts mark a rejected
request. Continue entries hold the input count and description
matches. The data keeps no editor message, prompt text, user account
or server address.

[Offline verifier](../scripts/verify_editor_slot_budget.py) ·
[Plan and current hardware hold](../docs/tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#current-position)
