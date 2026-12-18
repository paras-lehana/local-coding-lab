# What VS Code sends when you select two tools

**For file questions, select `readFile`. For a targeted change to an
existing file, add `editFiles`.** In two disposable Remote SSH windows
these choices kept the three project rules, delivered both versions
of the policy and allowed a controlled edit to be saved and reread.
Use a wider selection when the task needs search, execution, new files
or delegation. The narrow check supplied the paths. It did not test
independent discovery or running tests.

**The biggest remaining cost was a repeated skill list.** On host A,
even with the reduced tools, one five-turn exchange needed 53,502
input tokens with the Qwen4 template. Add the requested 16,384-token
reply and it needs **69,886**. On B, the same workflow peaked at
22,175 input tokens. A successful greeting tells you little about
the space left after several real file operations.

[Live session evidence](2026-12-18-copilot-tool-picker.json) ·
[Per-template counts](2026-12-18-copilot-tool-picker-counts.json) ·
[Earlier full-tool run](2026-12-18-copilot-remote-editor.md) ·
[Quality rankings](2026-12-18-rtx3080-decision.md)

## What changed when I switched the tools back on

In each remote workspace, Local plus Agent used a test endpoint on
Windows through the SSH connection. The separate managed session
displayed the provider restriction before sending anything. Host A
used default permissions. Host B used Autopilot Preview. All tests
used VS Code Server 1.151.0 and provider 0.79.0. The fields below
come from actual outgoing requests, rendered offline for Qwen4.

| Fresh chat, same `hi` | A tools / skills / agents | A input | B tools / skills / agents | B input |
|---|---:|---:|---:|---:|
| Read and edit, retained from previous chat | 4 / 57 / 0 | 20,066 | 5 / 56 / 0 | 20,266 |
| All tools | 52 / 57 / 23 | 36,840 | 49 / 21 / 23 | 29,011 |
| Read and edit again | 4 / 57 / 0 | 20,068 | 5 / 56 / 0 | 20,266 |
| Read selected alone | 2 / 57 / 0 | 18,528 | 3 / 56 / 0 | 18,728 |
| After asking for and receiving policy and saved code with read alone | 2 / 57 / 0 | 18,912 | 3 / 56 / 0 | 19,116 |

The two reduced greetings bracketed the full selection. The function
declarations and the user messages returned exactly. One system line
differed on each host. Compared with the second reduced greeting,
the full request cost **16,772 extra tokens on A** and **8,745 on B**.
On B, all 21 skill entries with all tools were also among the 56
entries in the smaller selection. All 56 came back on reversal.
Disabling delegation also removed the 23 advertised agents on both
hosts. A smaller tool list can change which instructions are visible.

Removing only tool declarations from private copies of those same
messages changed the full versus reduced difference by 14,747 tokens
on A and 13,336 on B. The remaining message differences were +2,025
and −4,591 tokens respectively. Credit the whole picker change only.
The test does not establish why the provider changed the catalogs.

`editFiles` exposed `insert_edit_into_file` and
`replace_string_in_file`. Both sessions also advertised
`session_store_sql` and B advertised `task_complete`. The read selection
removed both file editing functions. Keep permissions and filesystem
isolation separate from this tool choice.

## Did the edit actually work?

**Both controlled patches were kept.** The two sessions made
58 requests across 12 chats. All 34 user turns had a matching visible
final. Of 24 tool returns, 22 were file reads and two were edit
receipts. Each workflow read the old policy and code, reread the
changed policy and unchanged code, replaced the required lines,
checked the saved file, and read the saved version again in new
chats. File hashes matched independently. A separate 76-second
stream per host displayed the final marker after 15 comment frames.

The editor, picker, SSH route, files and tools were real. A scripted
responder chose the calls and provided the patch. This measures
delivery and client behavior. It cannot grade a model's reasoning,
tool selection, time to first answer or editing accuracy. Both
temporary projects were removed and both controllers verified closure
of their debugger, forwarding and local endpoint. Owner settings
were preserved. The earlier [remote failure investigation](2026-12-18-copilot-ssh-backend.md)
remains separate.

| Qwen4 input in the primary chat | Host A | Host B |
|---|---:|---:|
| First greeting | 20,065 | 20,263 |
| Initial policy and code returned | 20,556 | 20,758 |
| Changed policy and code returned | 31,580 | 21,273 |
| Edit saved and implementation reread | 42,797 | 21,983 |
| Delayed stream requested | 53,502 | 22,175 |
| Offline control keeping the first catalog change and omitting two exact repeats | 32,476 | 22,175 |
| Separate fresh chat after five markers and four explicit reads | 21,818 | 22,023 |

On A the first update preserved all 57 skills and changed their order.
Two later copies repeated the same 42,186 bytes each. The second chat
started with the later order and had no repetitions. The tasks differed.
Test the same task twice before recommending chat resets. B had no such
update. No live message was filtered.

## Which configuration could hold this?

The captured provider advertised 131,072 total, 98,304 input and 16,384
output. These are capacity calculations on the 44 workflow requests,
including both chats on each host. The 14 later control requests stay
separate. A change in the actual client budget might also change its
prompt construction or pruning.

| Qwen4 slot | Input ceiling | Reply reserve | Fit /44 | Worst input margin |
|---:|---:|---:|---:|---:|
| 32,768 | 28,672 | 4,096 | 37 | −24,830 |
| 65,536 | 49,152 | 16,384 | 43 | −4,350 |
| 65,536 | 49,152 | 8,192 | 43 | −4,350 |
| 65,536 | 57,344 | 8,192 | 44 | +3,842 |
| 131,072 | 98,304 | 16,384 | 44 | +44,802 |

**Reducing output alone cannot fix a separate input limit.** Even a
12,288-token reserve with unrestricted input misses by 254. Keep
the 16K answer allowance for substantial coding until we can test
the quality effect of reducing it. The 8K option is a candidate to
test only on a backend that can really allocate the slot. The largest
completed Qwen4 slot in the frozen export was 16K. Even a fresh
read-only greeting here exceeded that. Use the smaller Continue
workflow for the next native Qwen4 changed-rule test.

**Original Recursive Flint Q3_K_XL and Gemma 4 12B QAT** each have
a recorded 73,728-token profile with room for all 44 requests and
the full reply. Five 65,536 profiles fit 43/44. Keeping the first
update and omitting only exact repeats in a diagnostic copy raised
all five to 44. The [previous full-tool trace](2026-12-18-editor-slot-budget.md)
fit none of these profiles end to end. These are separate captures.
Only the fresh greeting reversals isolate the picker within a session.

## All 58 model rows

The CPU counters used 60 zero-tensor headers and 62 distinct packet
variants, including three alternate headers with identical counts
and marker results. Each replay checked three complete rules, the
relevant file versions, function names and distinctive description
fragments. Five templates rejected requests, four missed content,
two required an isolated vocabulary and one lacked a template. Two
other models lacked a comparable slot. These 14 rows have no fit
score. For the other 44 the slot comes from the [same frozen
references and calibration](2026-12-18-editor-slot-budget.json).
The reference may come from a different workload or runtime.
Flash-Next's 32K reference was a Strata greeting. Its GGUF template
numbers below still require a separate Strata frontend comparison.

**Peak** is the largest original workflow input. **First only** is
the peak keeping each changed catalog and dropping only exact repeats.
**Live** and **First** count workflow requests fitting with a 16,384
reply. **1K** uses the original traffic with a 1,024 reply. **Read**
counts the final eight requests with only the read selection and the
full 16,384 reply. Zero can mean the reply reservation used the whole
slot. No model ran during this comparison.

| Checkpoint | Delivery | Slot | Peak | First only | Live /44 | First /44 | 1K /44 | Read /8 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| [Qwen3-Next-80B-A3B-Instruct](../docs/tasks/2026-11-09-qwen3-next80-instruct/2026-11-09-qwen3-next80-instruct-v0.11.0.md) | intact | — | — | — | — | — | — | — |
| [flint](../docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | intact | 73,728 | 49,572 | 30,006 | 44 | 44 | 44 | 8 |
| [Qwen3.6-35B-A3B](../docs/tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md) | intact | 65,536 | 53,598 | 32,572 | 43 | 44 | 44 | 8 |
| [gemma-4-26B-A4B-it](../docs/tasks/2026-10-24-gemma26-coverage/2026-10-24-gemma26-v0.9.0.md) | intact | 65,536 | 55,149 | 33,433 | 43 | 44 | 44 | 8 |
| [GLM-4.7-Flash](../docs/tasks/2026-11-09-glm47-flash/2026-11-09-glm47-flash-v0.11.0.md) | intact | 32,768 | 51,370 | 31,078 | 0 | 0 | 40 | 0 |
| [gemma-4-31B-it](../docs/tasks/2026-11-09-gemma4-31b/2026-11-09-gemma4-31b-v0.11.0.md) | intact | 65,536 | 55,149 | 33,433 | 43 | 44 | 44 | 8 |
| [Qwen3-Coder-30B-A3B-Instruct](../docs/tasks/2026-11-09-qwen3-coder30/2026-11-09-qwen3-coder30-v0.11.0.md) | intact | 32,768 | 52,193 | 31,743 | 0 | 0 | 40 | 0 |
| [Kimi-Linear-48B-A3B-Instruct](../docs/tasks/2026-11-09-kimi-linear-48b/2026-11-09-kimi-linear-48b-v0.11.0.md) | intact | 32,768 | 50,506 | 30,564 | 0 | 0 | 40 | 0 |
| [Qwen3-Coder-Next](../docs/tasks/2026-11-09-qwen3-coder-next80/2026-11-09-qwen3-coder-next80-v0.11.0.md) | intact | 65,536 | 52,190 | 31,740 | 43 | 44 | 44 | 8 |
| [LFM2.5-24B-A2B](../docs/tasks/2026-10-20-lfm25/2026-10-20-lfm25-24b-a2b-qad-q4-v0.10.0.md) | intact | 65,536 | 54,653 | 33,067 | 43 | 44 | 44 | 8 |
| [Qwen3.8-27B](../docs/tasks/2026-10-26-qwen38-dense/2026-10-26-qwen38-dense-v0.10.0.md) | intact | 16,384 | 53,676 | 32,650 | 0 | 0 | 0 | 0 |
| [Groot-19B-A3B-261023](../docs/tasks/2026-11-03-groot/2026-11-03-groot-19b-a3b-apps-open-v1.0.md) | intact | — | — | — | — | — | — | — |
| [gemma-4-12B-it](../docs/tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md) | intact | 73,728 | 55,149 | 33,433 | 44 | 44 | 44 | 8 |
| [Qwen3.8-Flash-Next](../docs/tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md) | intact | 32,768 | 53,676 | 32,650 | 0 | 0 | 40 | 0 |
| [Dhir-2B](../docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) | intact | 16,384 | 54,372 | 32,600 | 0 | 0 | 0 | 0 |
| [Dhir-5B-A1.7B](../docs/tasks/2026-12-03-dhir5/2026-12-03-dhir5-v0.13.0.md) | intact | 16,384 | 54,372 | 32,600 | 0 | 0 | 0 | 0 |
| [Qwen3.5-9B](../docs/tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md) | intact | 16,384 | 53,598 | 32,572 | 0 | 0 | 0 | 0 |
| [Qwen3.5-4B](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | intact | 16,384 | 53,598 | 32,572 | 0 | 0 | 0 | 0 |
| [Qwen3-1.7B](../docs/tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md) | intact | 16,384 | 51,993 | 31,543 | 0 | 0 | 0 | 0 |
| [Qwen3-4B-Instruct-2507](../docs/tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md) | intact | 16,384 | 51,993 | 31,543 | 0 | 0 | 0 | 0 |
| [Qwen3-4B-Thinking-2507](../docs/tasks/2026-12-04-qwen3-thinking2507/2026-12-04-qwen3-thinking2507-v0.13.6.md) | intact | 16,384 | 51,995 | 31,545 | 0 | 0 | 0 | 0 |
| [Qwen2.5-Coder-7B-Instruct](../docs/tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md) | intact | 16,384 | 52,025 | 31,575 | 0 | 0 | 0 | 0 |
| [Qwen3.5-2B](../docs/tasks/2026-12-04-qwen35-2b/2026-12-04-qwen35-2b-v0.13.8.md) | intact | 16,384 | 53,598 | 32,572 | 0 | 0 | 0 | 0 |
| [Qwen3.5-0.8B](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md) | intact | 32,768 | 53,598 | 32,572 | 0 | 0 | 40 | 0 |
| [Qwen3-0.6B](../docs/tasks/2026-12-03-qwen3-dense/qwen3-06b-q8.md) | intact | 16,384 | 51,993 | 31,543 | 0 | 0 | 0 | 0 |
| [granite-4.0-h-tiny](../docs/tasks/2026-12-04-granite/2026-12-04-granite-h-tiny-v0.13.10.md) | intact | 16,384 | 51,508 | 31,242 | 0 | 0 | 0 | 0 |
| [LFM2.5-1.2B-Instruct](../docs/tasks/2026-12-04-lfm25-12b/2026-12-04-lfm25-12b-v0.13.11.md) | intact | 16,384 | 56,359 | 33,891 | 0 | 0 | 0 | 0 |
| [Phi-4-mini-instruct](../docs/tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md) | incomplete delivery | 16,384 | — | — | — | — | — | — |
| [Qwen3-8B](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | intact | 32,768 | 51,993 | 31,543 | 0 | 0 | 40 | 0 |
| [gemma-3-4b-it](../docs/tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md) | render rejection | 4,096 | — | — | — | — | — | — |
| [Qwen4-35B-A3B](../docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | intact | 16,384 | 53,502 | 32,476 | 0 | 0 | 0 | 0 |
| [Ternary-Bonsai-2.5-27B-GGUF](../docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | isolated vocabulary | 8,192 | — | — | — | — | — | — |
| [sarvam-1](../docs/tasks/2026-12-07-sarvam1/sarvam1-iq4xs.md) | render rejection | 8,192 | — | — | — | — | — | — |
| [Param-1-2.9B-Instruct](../docs/tasks/2026-12-07-param1-instruct/param1-q4.md) | intact | 4,096 | 57,201 | 34,801 | 0 | 0 | 0 | 0 |
| [Olmo-3-7B-Think](../docs/tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md) | incomplete delivery | 2,048 | — | — | — | — | — | — |
| [NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16](../docs/tasks/2026-12-07-dory-4b/dory-4b-q5.md) | isolated vocabulary | 4,096 | — | — | — | — | — | — |
| [gemma-3-12b-it](../docs/tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md) | render rejection | 4,096 | — | — | — | — | — | — |
| [Qwen2.5-Coder-14B-Instruct](../docs/tasks/2026-12-07-qwen25-coder14/qwen25-coder-14b-q4.md) | intact | 4,096 | 52,023 | 31,573 | 0 | 0 | 0 | 0 |
| [DeepSeek-R1-Distill-Qwen-14B](../docs/tasks/2026-12-07-deepseek14b/deepseek-r1-distill-qwen-14b.md) | incomplete delivery | 4,096 | — | — | — | — | — | — |
| [LFM3-1.7B](../docs/model-research/2026-12-09/lfm3-17b.md) | intact | 8,192 | 54,710 | 33,124 | 0 | 0 | 0 | 0 |
| [NVIDIA-Nemotron-3.5-Bolt-E4B-BF16](../docs/model-research/2026-12-09/nemotron-bolt-e4b.md) | intact | 8,192 | 55,149 | 33,433 | 0 | 0 | 0 | 0 |
| [Devstral-Small-2507](../docs/model-research/2026-12-10/devstral-small-2507-iq2.md) | intact | 4,096 | 53,869 | 32,605 | 0 | 0 | 0 | 0 |
| [Param-1-7B](../docs/model-research/2026-12-10/param1-7b-base-q2.md) | missing template | 2,048 | — | — | — | — | — | — |
| [Qwen3-14B](../docs/model-research/2026-12-10/qwen3-14b-iq3-xxs.md) | intact | 4,096 | 51,993 | 31,543 | 0 | 0 | 0 | 0 |
| [Param2-17B-A2.4B-Thinking](../docs/model-research/2026-12-10/param2-17b-low-bit.md) | intact | 4,096 | 57,737 | 35,017 | 0 | 0 | 0 | 0 |
| [sarvam-m](../docs/model-research/2026-12-10/sarvam-m.md) | render rejection | 4,096 | — | — | — | — | — | — |
| [Mistral-Small-3.2-24B-Instruct-2506](../docs/model-research/2026-12-10/mistral-small32-iq2.md) | render rejection | 4,096 | — | — | — | — | — | — |
| [Magistral-Small-2509](../docs/model-research/2026-12-10/magistral-small12-iq2.md) | intact | 4,096 | 53,869 | 32,605 | 0 | 0 | 0 | 0 |
| [Inkling-2-Mini](../docs/model-research/2026-12-02/inkling.md) | intact | 4,096 | 60,108 | 36,456 | 0 | 0 | 0 | 0 |
| [Flint-v1.1](../docs/model-research/2026-12-10/flint11-reap50-and-intact.md) | intact | 4,096 | 49,572 | 30,006 | 0 | 0 | 0 | 0 |
| [granite-4.0-h-small](../docs/model-research/2026-12-11/granite4-h-small-iq2.md) | intact | 4,096 | 51,508 | 31,242 | 0 | 0 | 0 | 0 |
| [Qwen3-32B](../docs/model-research/2026-12-11/qwen3-32b-iq2.md) | intact | 4,096 | 51,993 | 31,543 | 0 | 0 | 0 | 0 |
| [K2-Horizon-MoVA-36B-A4B](../docs/tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) | intact | 4,096 | 50,824 | 30,718 | 0 | 0 | 0 | 0 |
| [Qwen2.5-Coder-32B-Instruct](../docs/model-research/2026-12-11/qwen25-coder-32b-iq2.md) | intact | 2,048 | 52,023 | 31,573 | 0 | 0 | 0 | 0 |
| [DeepSeek-R1-Distill-Qwen-32B](../docs/model-research/2026-12-11/deepseek-r1-distill-32b-iq2.md) | incomplete delivery | 4,096 | — | — | — | — | — | — |
| [sarvam-30b](../docs/model-research/2026-12-11/sarvam-30b-iq2-m-indic.md) | intact | 4,096 | 55,296 | 33,580 | 0 | 0 | 0 | 0 |
| [gpt-oss-20b](../docs/model-research/2026-12-10/gpt-oss-20b-mxfp4.md) | intact | 4,096 | 51,119 | 30,891 | 0 | 0 | 0 | 0 |
| [NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB](../docs/model-research/2026-12-11/nemotron-bolt-74b.md) | intact | 4,096 | 54,361 | 33,097 | 0 | 0 | 0 | 0 |

## Reproduction

Run `python -m scripts.verify_copilot_picker` to check the public
file digests, ordering, tool results, delivery exclusions and table.
The [local comparison utility](../scripts/compare_copilot_picker.py)
checks the four fresh greetings without printing the prompts or skill
names. See the [procedure](../experiments/editor-budget/README.md).
Private packets, host identities and screenshots remain local. Public
verification checks the published records and reconstructs the fixture.
It cannot regenerate a private client capture from its hash.
