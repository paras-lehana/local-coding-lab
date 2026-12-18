# How much context does a clean editor conversation need?

**Start with the smallest client that delivers all the rules.**
For this Qwen4 task, a new Continue session peaked at 1,073 input
tokens. It supplied one complete root instruction and the paths of
two other documents. Local Copilot supplied all three and peaked at
14,799 tokens. Explicitly read missing files before treating those
setups as equivalent. Use a real backend allocation check before
selecting a context setting.

[What VS Code sent](2026-12-18-undo-recovery.md) ·
[Measurements](2026-12-18-undo-context.json) ·
[Calculation](../scripts/verify_undo_context.py) ·
[Prior profiles and slots](2026-12-18-editor-slot-budget.md) ·
[Local measurement guide](../experiments/editor-budget/README.md)

## Qwen4 35B on the same recovery task

The table shows peak input over four actual requests per cell.
Reserve is the answer space requested by the client. The fifth
column adds that space to the fresh peak. The last column is the
smallest of 8K, 16K, 32K, 64K and 128K that clears the arithmetic
check. Actual inference must also fit memory and the runtime's
limits.

| Client | Keep chat | Fresh chat | Reserve | Fresh total | Candidate slot |
|---|---:|---:|---:|---:|---:|
| Continue | 1,449 | 1,073 | 8,192 | 9,265 | 16K |
| Copilot local | 16,604 | 14,799 | 8,192 | 22,991 | 32K |
| SSH A | 38,898 | 37,395 | 16,384 | 53,779 | 64K |
| SSH B | 31,092 (supplemental) | 29,572 | 16,384 | 45,956 | 64K |

The first three comparisons passed entry and exit checks. The
retained SSH B conversation completed the read sequence and failed
its final RAM check. An independent inspection verified cleanup.
That trace is supplemental wherever it appears here. The clients
exposed 2, 4, 52 and 49 functions respectively. Their automatic
sources and system instructions also differed. This is a
comparison of delivered requests. It cannot isolate tool count
as the sole cause of the gap.

Qwen4's source record reaches 16,384 tokens. Only the Continue
case fits that slot including the reply. Flash-Next's fresh peaks
were 1,220, 14,947, 37,543 and 29,720 in the same order. Its cited
32K slot came from a greeting. Passing a size check does not
establish reliable coding. On a [different conversation](2026-12-18-editor-slot-budget.md)
Qwen4 needed 90,047 tokens with reply space. Moving KV to RAM
does not remove obsolete instructions or reduce the number of
tokens the editor submitted.

## How many prior slots cleared both checks?

Include a model for a given route only if both conversation states
rendered all four requests with the expected markers, its original
vocabulary was usable directly and a historical slot exists.
Compare peak input plus the client's requested reply with that
slot. These are historical capacity references. They can come
from different deployments and include short greetings. A
positive result identifies a candidate for live testing.

| Route | Comparable | Kept chat fits | Fresh chat fits |
|---|---:|---:|---:|
| Local Copilot | 44 | 13 | 13 |
| Continue | 44 | 27 | 27 |
| SSH A | 44 | 7 | 7 |
| SSH B (retained arm supplemental) | 44 | 7 | 7 |

The list of fitting identities stayed the same on each route after
resetting the conversation. The reset removed the obsolete instruction.
It did not move any of these 44 settings across a slot boundary.

Both SSH routes had the same seven arithmetic matches. They were
the original Flint, Qwen3.6 35B, Gemma 4 26B A4B, Gemma 4 31B,
Qwen3-Coder-Next, LFM2.5 24B and Gemma 4 12B. For the next matched
long-context comparison I would prioritize Qwen3.6 and Gemma 4 26B
because both have [passed supplied conversations above 52K](2026-12-18-rtx3080-decision.md).
For six-file citations and an actual saved edit, Qwen4 still leads.

Of the 1,920 attempts, 1,636 passed the text checks, 149 were
rejected and 135 lost markers. At the identity level 48 retained
all markers, including two isolated vocabularies. Five had a
rejection on each route, four had incomplete delivery and one
lacked a template. Two of the 46 intact non-isolated identities
have no qualifying historical slot, leaving 44.

## How to read the evidence

* We used the last two prompts, before and after the read tool,
  in each of eight [VS Code traces](2026-12-18-undo-recovery.md).
  Four incomplete trials were excluded. Each of 60 pinned profiles
  saw 32 input requests, for 1,920 render attempts. Only tokenizer
  metadata and templates were loaded. No model tensors, KV state
  or network calls were needed for the replay.
* The helper checked the prompt text, supplied root and linked
  rule bodies, saved index where present, two previous index
  versions, all tool names and distinctive tool descriptions.
  It checks presence including JSON-escaped representations. The
  first fresh question has a revision hint but no index body yet.
  An intact render of a retained conversation deliberately still
  contains both old versions. The client study counted every copy.
* The compact JSON associates each request hash with a position.
  Each vector gives tokens, current content markers, prior index
  markers, schema markers and tool names. Null indicates rejection.
  A count of names cannot prove dispatch. A passing text check
  cannot prove the generated answer would respect that text.
* Run `python -m scripts.verify_undo_context` to recheck the
  public evidence, pairing and table. The raw editor captures stay
  private. The [earlier study](2026-12-18-editor-slot-budget.md)
  identifies the profile sources, calibration, template limitations
  and historical slot evidence.

## All 58 identities

Each cell reads **retained peak → fresh peak**, in input tokens.
The slot column is the historical reference. A dash marks missing
evidence. A partial render missed a marker. A rejected render had at
least one unsupported request. Isolated vocabularies carry an
asterisk and are excluded from capacity totals. Three additional
metadata profiles check the same identities without adding votes.
Param-1-7B lacked a usable template.

| Checkpoint | Slot | Continue | Copilot | SSH A | SSH B |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Next-80B-A3B-Instruct | — | 1368 → 1024 | 16095 → 14426 | 38063 → 36700 | 30434 → 29054 |
| RecursiveSI/flint | 73728 | 1183 → 939 | 15162 → 13718 | 36300 → 35068 | 28991 → 27731 |
| Qwen/Qwen3.6-35B-A3B | 65536 | 1546 → 1174 | 16702 → 14901 | 38996 → 37497 | 31190 → 29674 |
| google/gemma-4-26B-A4B-it | 65536 | 1334 → 976 | 16993 → 15177 | 38471 → 36945 | 30475 → 28941 |
| zai-org/GLM-4.7-Flash | 32768 | 1242 → 994 | 15716 → 14238 | 37718 → 36475 | 30144 → 28881 |
| google/gemma-4-31B-it | 65536 | 1334 → 976 | 16993 → 15177 | 38471 → 36945 | 30475 → 28941 |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 32768 | 1521 → 1165 | 16329 → 14624 | 39050 → 37651 | 31398 → 29982 |
| moonshotai/Kimi-Linear-48B-A3B-Instruct | 32768 | 1210 → 890 | 15494 → 13940 | 35885 → 34571 | 28473 → 27131 |
| Qwen/Qwen3-Coder-Next | 65536 | 1518 → 1166 | 16326 → 14625 | 39199 → 37804 | 31529 → 30117 |
| LiquidAI/LFM2.5-24B-A2B | 65536 | 1317 → 982 | 16559 → 14939 | 39370 → 37991 | 31407 → 29989 |
| Qwen/Qwen3.8-27B | 16384 | 1624 → 1220 | 16780 → 14947 | 39074 → 37543 | 31268 → 29720 |
| GrootTeam/Groot-19B-A3B-261023 | — | 1546 → 1174 | 16702 → 14901 | 38996 → 37497 | 31190 → 29674 |
| google/gemma-4-12B-it | 73728 | 1334 → 976 | 16993 → 15177 | 38471 → 36945 | 30475 → 28941 |
| Qwen/Qwen3.8-Flash-Next | 32768 | 1624 → 1220 | 16780 → 14947 | 39074 → 37543 | 31268 → 29720 |
| zenteiq-ai/Dhir-2B | 16384 | 1180 → 863 | 15959 → 14401 | 37074 → 35751 | 29126 → 27813 |
| zenteiq-ai/Dhir-5B-A1.7B | 16384 | 1180 → 863 | 15959 → 14401 | 37074 → 35751 | 29126 → 27813 |
| Qwen/Qwen3.5-9B | 16384 | 1546 → 1174 | 16702 → 14901 | 38996 → 37497 | 31190 → 29674 |
| Qwen/Qwen3.5-4B | 16384 | 1546 → 1174 | 16702 → 14901 | 38996 → 37497 | 31190 → 29674 |
| Qwen/Qwen3-1.7B | 16384 | 1368 → 1024 | 16095 → 14426 | 38063 → 36700 | 30434 → 29054 |
| Qwen/Qwen3-4B-Instruct-2507 | 16384 | 1368 → 1024 | 16095 → 14426 | 38063 → 36700 | 30434 → 29054 |
| Qwen/Qwen3-4B-Thinking-2507 | 16384 | 1370 → 1026 | 16097 → 14428 | 38065 → 36702 | 30436 → 29056 |
| Qwen/Qwen2.5-Coder-7B-Instruct | 16384 | 1400 → 1036 | 16127 → 14438 | 38095 → 36712 | 30466 → 29066 |
| Qwen/Qwen3.5-2B | 16384 | 1546 → 1174 | 16702 → 14901 | 38996 → 37497 | 31190 → 29674 |
| Qwen/Qwen3.5-0.8B | 32768 | 1546 → 1174 | 16702 → 14901 | 38996 → 37497 | 31190 → 29674 |
| Qwen/Qwen3-0.6B | 16384 | 1368 → 1024 | 16095 → 14426 | 38063 → 36700 | 30434 → 29054 |
| ibm-granite/granite-4.0-h-tiny | 16384 | 1413 → 1061 | 15878 → 14300 | 37864 → 36519 | 30300 → 28935 |
| LiquidAI/LFM2.5-1.2B-Instruct | 16384 | 1267 → 981 | 16696 → 15345 | 40648 → 39397 | 32359 → 31087 |
| microsoft/Phi-4-mini-instruct | 16384 | partial → partial | partial → partial | partial → partial | partial → partial |
| Qwen/Qwen3-8B | 32768 | 1368 → 1024 | 16095 → 14426 | 38063 → 36700 | 30434 → 29054 |
| google/gemma-3-4b-it | 4096 | reject → reject | reject → reject | reject → reject | reject → reject |
| Qwen/Qwen4-35B-A3B | 16384 | 1449 → 1073 | 16604 → 14799 | 38898 → 37395 | 31092 → 29572 |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF * | 8192 | 1624 → 1220 | 16780 → 14947 | 39074 → 37543 | 31268 → 29720 |
| sarvamai/sarvam-1 | 8192 | reject → reject | reject → reject | reject → reject | reject → reject |
| bharatgenai/Param-1-2.9B-Instruct | 4096 | 1616 → 1170 | 17769 → 15814 | 41595 → 39915 | 33334 → 31654 |
| allenai/Olmo-3-7B-Think | 2048 | partial → partial | partial → partial | partial → partial | partial → partial |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 * | 4096 | 1652 → 1227 | 17097 → 15290 | 40517 → 39002 | 32538 → 30996 |
| google/gemma-3-12b-it | 4096 | reject → reject | reject → reject | reject → reject | reject → reject |
| Qwen/Qwen2.5-Coder-14B-Instruct | 4096 | 1398 → 1034 | 16125 → 14436 | 38093 → 36710 | 30464 → 29064 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 4096 | partial → partial | partial → partial | partial → partial | partial → partial |
| LiquidAI/LFM3-1.7B | 8192 | 1374 → 987 | 16643 → 14943 | 39060 → 37601 | 31121 → 29623 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 8192 | 1334 → 976 | 16993 → 15177 | 38471 → 36945 | 30475 → 28941 |
| mistralai/Devstral-Small-2507 | 4096 | 1205 → 932 | 16560 → 14933 | 39029 → 37702 | 31099 → 29745 |
| bharatgenai/Param-1-7B | 2048 | — | — | — | — |
| Qwen/Qwen3-14B | 4096 | 1368 → 1024 | 16095 → 14426 | 38063 → 36700 | 30434 → 29054 |
| bharatgenai/Param2-17B-A2.4B-Thinking | 4096 | 1641 → 1187 | 17728 → 15834 | 41314 → 39714 | 32954 → 31346 |
| sarvamai/sarvam-m | 4096 | reject → reject | reject → reject | reject → reject | reject → reject |
| mistralai/Mistral-Small-3.2-24B-Instruct-2506 | 4096 | reject → reject | reject → reject | reject → reject | reject → reject |
| mistralai/Magistral-Small-2509 | 4096 | 1205 → 932 | 16560 → 14933 | 39029 → 37702 | 31099 → 29745 |
| thinkingmachines/Inkling-2-Mini | 4096 | 1586 → 1160 | 18347 → 16483 | 44958 → 43320 | 36252 → 34603 |
| RecursiveSI/Flint-v1.1 | 4096 | 1183 → 939 | 15162 → 13718 | 36300 → 35068 | 28991 → 27731 |
| ibm-granite/granite-4.0-h-small | 4096 | 1413 → 1061 | 15878 → 14300 | 37864 → 36519 | 30300 → 28935 |
| Qwen/Qwen3-32B | 4096 | 1368 → 1024 | 16095 → 14426 | 38063 → 36700 | 30434 → 29054 |
| IFM/K2-Horizon-MoVA-36B-A4B | 4096 | 1310 → 962 | 15461 → 13887 | 34773 → 33419 | 27374 → 25992 |
| Qwen/Qwen2.5-Coder-32B-Instruct | 2048 | 1398 → 1034 | 16125 → 14436 | 38093 → 36710 | 30464 → 29064 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 4096 | partial → partial | partial → partial | partial → partial | partial → partial |
| sarvamai/sarvam-30b | 4096 | 1404 → 1022 | 17148 → 15272 | 39968 → 38382 | 31942 → 30348 |
| openai/gpt-oss-20b | 4096 | 1284 → 924 | 15486 → 13893 | 33283 → 31916 | 25832 → 24437 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB | 4096 | 1652 → 1227 | 17097 → 15290 | 40517 → 39002 | 32538 → 30996 |
