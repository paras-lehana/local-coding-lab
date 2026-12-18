# Continue and Copilot on the same saved edit

**Choose Continue first for the 16K Qwen4 trial.** In a real VS Code
window it carried the entire assignment with 8,192 tokens reserved for
an answer. Its largest Qwen4 input was **2,613 tokens**. Copilot Local
Agent's largest input for the same work was **17,332**. Its 32K client
profile completed the test twice. At 16K, three Copilot chats displayed
responses even though the client had dropped the user's question.

The clients ran against a programmed loopback responder. It chose the
operations and supplied the patch. The user interface, file access,
approvals, writes and rereads were real. This establishes what reached
the endpoint and the disk. It awards **zero model scores** and measures
no model speed. No personal files or production settings changed.

[Evidence](2026-12-18-matched-editors.json) · [All 58 models](#all-58-models) ·
[Private check](../scripts/check_editor_question.py) ·
[Qwen4 effort and Flash-Next replay](2026-12-18-strata-083-effort.md) ·
[Separate remote SSH results](2026-12-18-copilot-tool-picker.md)

## Which client sent what?

Both clients used the same five-file project, questions, read order,
external policy change, code replacement and fixed replies. Each
complete profile repeated all five turns in a new chat after restoring
the verified original files. Both chats used an 8,192-token answer
allowance per main request. The 128K sessions are the matched pair.
The smaller profiles check whether the editor actually transmits that
workload at lower settings. Input numbers use the captured message
and tool arrays with the Qwen4 tokenizer and template. They are
offline counts. No inference was timed.

| Client and context | Actual first input, runs 1 / 2 | Largest input, runs 1 / 2 | Automatic complete rules | Outcome |
|---|---:|---:|---|---|
| Continue 128K | 839 / 839 | 2,613 / 2,613 | Root only | Two saved edits |
| Copilot 128K, 98,304 input limit | 14,088 / 14,086 | 17,332 / 17,330 | All three | Two saved edits |
| Continue 16K | 839 / 839 | 2,613 / 2,613 | Root only | Two saved edits |
| Copilot 32K, 24,576 input limit | 14,087 / 14,086 | 17,331 / 17,330 | All three | Two saved edits |
| Copilot 16K, 8,192 input limit | 2,296 / 2,295 | 2,295 for a separate coding question | None | All three questions absent |

The last row used three independent new chats, two greetings and a
specific question about attempt 3. The UI showed both the submitted
message and the fixed reply each time. The outgoing requests contained
a system message and a user-role wrapper, including a reference to
`AGENTS.md`. None included the actual question or any complete rule.
The coding request lacked even the distinctive snippets about the
attempt and policy. No tools were executed for these three probes.
Treat a tiny apparent input after reducing context as a reason to
inspect delivery.

### First 128K session in each editor

| Point in the task | Continue input | Copilot input |
|---|---:|---:|
| Greeting | 839 | 14,088 |
| First coding question | 889 | 14,297 |
| Read root, Copilot instructions, Claude router, policy and code | 1,451 | 15,246 |
| Reread the externally changed policy and original code | 1,759 | 15,869 |
| Accepted patch and first reread | 2,312 | 16,716 |
| Follow-up policy and code reads with both earlier answers retained | 2,613 | 17,332 |
| Largest request with space for the complete reply | **10,805** | **25,524** |

The first input differed by 13,249 tokens. Removing tool declarations
from otherwise unchanged private copies accounted for 1,107 of that
difference. The remaining 12,142 came from the messages. Copilot
included 49 skill entries and three complete instructions. Continue
automatically included `AGENTS.md` and subsequently fetched both
linked files. The comparison cannot assign all of that cost to skills.
Neither local chat exhibited the [repeated update problem](2026-12-18-copilot-catalog-cost.md)
seen on one SSH host.

**Avoid applying the local minimum to every workspace.** The earlier
remote reduced-tool run reached 53,502 tokens, before the reply.
Project instructions, catalogs, permissions, client updates and tools
all matter. A 32K registration does not allocate a 32K backend.

## What the controlled patch proved

* **Eight workflows, 40 user turns, 80 reads and eight accepted edits.**
  Every main request retained the previous message sequence in its
  chat. There were 128 main requests in all. All 40 expected final
  answers appeared. Continue returned the exact file bytes. Copilot
  omitted the trailing newline on reads. The files on disk matched
  exactly, including that newline, after both clients saved.
* The old retry policy doubled a 100 ms base, so attempt 3 gave
  800 ms. The new policy squared the incremented attempt, multiplied
  by 150 and capped the result at 1,800 ms. The controlled patch
  preserved the public signature, type checks and rejection of
  negative attempts. The four final workspaces and the original code
  passed 102 delay cases, ten invalid inputs and a signature check in
  separate Python processes using only reviewed, hash-matched code.
  The first save of each pair was independently checked by file hash.
* Continue used VS Code 1.149.0, Continue 2.0.0 Agent and only
  `read_file` and `single_find_and_replace`. Copilot used VS Code
  1.151.0, provider 0.79.0, Local plus Agent, default permissions
  and the readFile and editFiles picker choices. It exposed four
  functions and used `read_file` and `replace_string_in_file`.
  Different desktop builds, integration templates and tools remain
  part of the measured setup. The workspaces used the same fixture
  bytes at distinct private paths.
* Continue also made four title requests of 89 input tokens each with
  a 16-token output cap. These were counted separately. An initial
  recorder attempt stopped after a greeting when it encountered
  additional requests. It was closed and excluded before running the
  corrected recorder. The first Copilot chat rendered a file link
  as `current.md`. We verified the full transmitted answer separately.
  A stale accessibility announcement persisted after opening a new
  chat. The visible chat and actual message history confirmed the reset.

## All 58 models

The table replays the **32 main requests per client at 128K** through
the same [reference headers and slots](2026-12-18-editor-slot-budget.md).
A row counts a request only when the model-specific input and the
stated reply reserve fit together. **8K** and **1K** mean 8,192 and
1,024 output tokens. A number in these columns is a count out of 32.
The 1K scenario is a sizing diagnostic. Smaller replies can cut off
reasoning. The tested model slots have different origins. A recorded
greeting does not demonstrate a large prompt actually fits in RAM.

With 8K reserved, **27 of 44** comparable profiles covered every
Continue request and **13 of 44** covered every Copilot request.
With 1K the counts were 43 and 13. Sixty header profiles included
three alternate header checks. Five checkpoints rejected the input,
four omitted required text, two needed isolated tokenizer metadata,
one lacked a template and two lacked comparable slots. These 14
have no fit grade. Every comparison checked advertised tool names
and distinct descriptions, complete applicable rule texts, expected
old and revised files, questions and all prior fixed replies. A
missing rule before its first explicit read in Continue was recorded
as a client delivery difference.

| Model | Delivery | Slot | Continue peak | Copilot peak | Continue 8K | Copilot 8K | Continue 1K | Copilot 1K |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| [Qwen3-Next-80B-A3B-Instruct](../docs/tasks/2026-11-09-qwen3-next80-instruct/2026-11-09-qwen3-next80-instruct-v0.11.0.md) | intact | — | — | — | — | — | — | — |
| [flint](../docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | intact | 73,728 | 2,126 | 15,675 | 32 | 32 | 32 | 32 |
| [Qwen3.6-35B-A3B](../docs/tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md) | intact | 65,536 | 2,721 | 17,441 | 32 | 32 | 32 | 32 |
| [gemma-4-26B-A4B-it](../docs/tasks/2026-10-24-gemma26-coverage/2026-10-24-gemma26-v0.9.0.md) | intact | 65,536 | 2,469 | 17,604 | 32 | 32 | 32 | 32 |
| [GLM-4.7-Flash](../docs/tasks/2026-11-09-glm47-flash/2026-11-09-glm47-flash-v0.11.0.md) | intact | 32,768 | 2,186 | 16,228 | 32 | 32 | 32 | 32 |
| [gemma-4-31B-it](../docs/tasks/2026-11-09-gemma4-31b/2026-11-09-gemma4-31b-v0.11.0.md) | intact | 65,536 | 2,469 | 17,604 | 32 | 32 | 32 | 32 |
| [Qwen3-Coder-30B-A3B-Instruct](../docs/tasks/2026-11-09-qwen3-coder30/2026-11-09-qwen3-coder30-v0.11.0.md) | intact | 32,768 | 2,625 | 17,018 | 32 | 32 | 32 | 32 |
| [Kimi-Linear-48B-A3B-Instruct](../docs/tasks/2026-11-09-kimi-linear-48b/2026-11-09-kimi-linear-48b-v0.11.0.md) | intact | 32,768 | 2,247 | 16,112 | 32 | 32 | 32 | 32 |
| [Qwen3-Coder-Next](../docs/tasks/2026-11-09-qwen3-coder-next80/2026-11-09-qwen3-coder-next80-v0.11.0.md) | intact | 65,536 | 2,617 | 17,010 | 32 | 32 | 32 | 32 |
| [LFM2.5-24B-A2B](../docs/tasks/2026-10-20-lfm25/2026-10-20-lfm25-24b-a2b-qad-q4-v0.10.0.md) | intact | 65,536 | 2,390 | 17,158 | 32 | 32 | 32 | 32 |
| [Qwen3.8-27B](../docs/tasks/2026-10-26-qwen38-dense/2026-10-26-qwen38-dense-v0.10.0.md) | intact | 16,384 | 2,811 | 17,531 | 32 | 0 | 32 | 12 |
| [Groot-19B-A3B-261023](../docs/tasks/2026-11-03-groot/2026-11-03-groot-19b-a3b-apps-open-v1.0.md) | intact | — | — | — | — | — | — | — |
| [gemma-4-12B-it](../docs/tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md) | intact | 73,728 | 2,469 | 17,604 | 32 | 32 | 32 | 32 |
| [Qwen3.8-Flash-Next](../docs/tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md) | intact | 32,768 | 2,811 | 17,531 | 32 | 32 | 32 | 32 |
| [Dhir-2B](../docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) | intact | 16,384 | 2,091 | 16,407 | 32 | 0 | 32 | 20 |
| [Dhir-5B-A1.7B](../docs/tasks/2026-12-03-dhir5/2026-12-03-dhir5-v0.13.0.md) | intact | 16,384 | 2,091 | 16,407 | 32 | 0 | 32 | 20 |
| [Qwen3.5-9B](../docs/tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md) | intact | 16,384 | 2,721 | 17,441 | 32 | 0 | 32 | 12 |
| [Qwen3.5-4B](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | intact | 16,384 | 2,721 | 17,441 | 32 | 0 | 32 | 12 |
| [Qwen3-1.7B](../docs/tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md) | intact | 16,384 | 2,484 | 16,773 | 32 | 0 | 32 | 18 |
| [Qwen3-4B-Instruct-2507](../docs/tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md) | intact | 16,384 | 2,484 | 16,773 | 32 | 0 | 32 | 18 |
| [Qwen3-4B-Thinking-2507](../docs/tasks/2026-12-04-qwen3-thinking2507/2026-12-04-qwen3-thinking2507-v0.13.6.md) | intact | 16,384 | 2,486 | 16,775 | 32 | 0 | 32 | 18 |
| [Qwen2.5-Coder-7B-Instruct](../docs/tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md) | intact | 16,384 | 2,541 | 16,830 | 32 | 0 | 32 | 18 |
| [Qwen3.5-2B](../docs/tasks/2026-12-04-qwen35-2b/2026-12-04-qwen35-2b-v0.13.8.md) | intact | 16,384 | 2,721 | 17,441 | 32 | 0 | 32 | 12 |
| [Qwen3.5-0.8B](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md) | intact | 32,768 | 2,721 | 17,441 | 32 | 32 | 32 | 32 |
| [Qwen3-0.6B](../docs/tasks/2026-12-03-qwen3-dense/qwen3-06b-q8.md) | intact | 16,384 | 2,484 | 16,773 | 32 | 0 | 32 | 18 |
| [granite-4.0-h-tiny](../docs/tasks/2026-12-04-granite/2026-12-04-granite-h-tiny-v0.13.10.md) | intact | 16,384 | 2,481 | 16,511 | 32 | 0 | 32 | 20 |
| [LFM2.5-1.2B-Instruct](../docs/tasks/2026-12-04-lfm25-12b/2026-12-04-lfm25-12b-v0.13.11.md) | intact | 16,384 | 2,022 | 16,718 | 32 | 0 | 32 | 10 |
| [Phi-4-mini-instruct](../docs/tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md) | omitted text | 16,384 | — | — | — | — | — | — |
| [Qwen3-8B](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | intact | 32,768 | 2,484 | 16,773 | 32 | 32 | 32 | 32 |
| [gemma-3-4b-it](../docs/tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md) | rejected | 4,096 | — | — | — | — | — | — |
| [Qwen4-35B-A3B](../docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | intact | 16,384 | 2,613 | 17,332 | 32 | 0 | 32 | 14 |
| [Ternary-Bonsai-2.5-27B-GGUF](../docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | isolated | 8,192 | — | — | — | — | — | — |
| [sarvam-1](../docs/tasks/2026-12-07-sarvam1/sarvam1-iq4xs.md) | rejected | 8,192 | — | — | — | — | — | — |
| [Param-1-2.9B-Instruct](../docs/tasks/2026-12-07-param1-instruct/param1-q4.md) | intact | 4,096 | 2,992 | 18,605 | 0 | 0 | 32 | 0 |
| [Olmo-3-7B-Think](../docs/tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md) | omitted text | 2,048 | — | — | — | — | — | — |
| [NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16](../docs/tasks/2026-12-07-dory-4b/dory-4b-q5.md) | isolated | 4,096 | — | — | — | — | — | — |
| [gemma-3-12b-it](../docs/tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md) | rejected | 4,096 | — | — | — | — | — | — |
| [Qwen2.5-Coder-14B-Instruct](../docs/tasks/2026-12-07-qwen25-coder14/qwen25-coder-14b-q4.md) | intact | 4,096 | 2,539 | 16,828 | 0 | 0 | 32 | 0 |
| [DeepSeek-R1-Distill-Qwen-14B](../docs/tasks/2026-12-07-deepseek14b/deepseek-r1-distill-qwen-14b.md) | omitted text | 4,096 | — | — | — | — | — | — |
| [LFM3-1.7B](../docs/model-research/2026-12-09/lfm3-17b.md) | intact | 8,192 | 2,481 | 17,306 | 0 | 0 | 32 | 0 |
| [NVIDIA-Nemotron-3.5-Bolt-E4B-BF16](../docs/model-research/2026-12-09/nemotron-bolt-e4b.md) | intact | 8,192 | 2,469 | 17,604 | 0 | 0 | 32 | 0 |
| [Devstral-Small-2507](../docs/model-research/2026-12-10/devstral-small-2507-iq2.md) | intact | 4,096 | 2,289 | 17,194 | 0 | 0 | 32 | 0 |
| [Param-1-7B](../docs/model-research/2026-12-10/param1-7b-base-q2.md) | missing template | 2,048 | — | — | — | — | — | — |
| [Qwen3-14B](../docs/model-research/2026-12-10/qwen3-14b-iq3-xxs.md) | intact | 4,096 | 2,484 | 16,773 | 0 | 0 | 32 | 0 |
| [Param2-17B-A2.4B-Thinking](../docs/model-research/2026-12-10/param2-17b-low-bit.md) | intact | 4,096 | 2,848 | 18,450 | 0 | 0 | 32 | 0 |
| [sarvam-m](../docs/model-research/2026-12-10/sarvam-m.md) | rejected | 4,096 | — | — | — | — | — | — |
| [Mistral-Small-3.2-24B-Instruct-2506](../docs/model-research/2026-12-10/mistral-small32-iq2.md) | rejected | 4,096 | — | — | — | — | — | — |
| [Magistral-Small-2509](../docs/model-research/2026-12-10/magistral-small12-iq2.md) | intact | 4,096 | 2,289 | 17,194 | 0 | 0 | 32 | 0 |
| [Inkling-2-Mini](../docs/model-research/2026-12-02/inkling.md) | intact | 4,096 | 2,909 | 19,122 | 0 | 0 | 32 | 0 |
| [Flint-v1.1](../docs/model-research/2026-12-10/flint11-reap50-and-intact.md) | intact | 4,096 | 2,126 | 15,675 | 0 | 0 | 32 | 0 |
| [granite-4.0-h-small](../docs/model-research/2026-12-11/granite4-h-small-iq2.md) | intact | 4,096 | 2,481 | 16,511 | 0 | 0 | 32 | 0 |
| [Qwen3-32B](../docs/model-research/2026-12-11/qwen3-32b-iq2.md) | intact | 4,096 | 2,484 | 16,773 | 0 | 0 | 32 | 0 |
| [K2-Horizon-MoVA-36B-A4B](../docs/tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) | intact | 4,096 | 2,294 | 16,017 | 0 | 0 | 32 | 0 |
| [Qwen2.5-Coder-32B-Instruct](../docs/model-research/2026-12-11/qwen25-coder-32b-iq2.md) | intact | 2,048 | 2,539 | 16,828 | 0 | 0 | 6 | 0 |
| [DeepSeek-R1-Distill-Qwen-32B](../docs/model-research/2026-12-11/deepseek-r1-distill-32b-iq2.md) | omitted text | 4,096 | — | — | — | — | — | — |
| [sarvam-30b](../docs/model-research/2026-12-11/sarvam-30b-iq2-m-indic.md) | intact | 4,096 | 2,552 | 17,808 | 0 | 0 | 32 | 0 |
| [gpt-oss-20b](../docs/model-research/2026-12-10/gpt-oss-20b-mxfp4.md) | intact | 4,096 | 2,453 | 16,222 | 0 | 0 | 32 | 0 |
| [NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB](../docs/model-research/2026-12-11/nemotron-bolt-74b.md) | intact | 4,096 | 2,827 | 17,859 | 0 | 0 | 32 | 0 |

## Reproduce the checks

Use [the fixed assignment](../scripts/editor_pair.py) with disposable
files and profiles. For each fresh chat start from `files(0)`, submit
the five entries in `PROMPTS` in order, change only the current policy
to `files(1)` before turn three and accept only the exact proposed
replacement in `files(2)` on turn four. Reopen the files, verify the
saved bytes, start a new conversation and repeat. To test a real model,
remove the scripted responses and score its actual calls and answers
independently.

Run `python -m scripts.verify_editor_pair` to check the public
receipts, rule and implementation hashes, tool order, coverage table
and separate effort evidence. Raw traffic stays private. The verifier
cannot recreate private endpoint captures from the published hashes.

To check a private greeting, save the JSON body and the exact user text
in UTF-8 files. Use a first request ending in a user message. The
checker tests the latest question and each complete system instruction.
It deliberately does not credit an earlier answer, a path or a later
tool read. It prints only booleans and returns 1 for a missing witness.

```powershell
python -m scripts.check_editor_question request.json question.txt `
  AGENTS.md .github/copilot-instructions.md .claude/CLAUDE.md
```

This checks plain text and the observed Copilot request wrapper. A
provider that rewrites text or uses a different wrapper needs a
separate check. Do not put real prompts or authentication headers in
the public repo.
