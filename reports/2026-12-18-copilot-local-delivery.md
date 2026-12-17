# Why a two-letter greeting can fail before local inference

**64K was the smallest slot tested where both Copilot and Local delivered
the greeting and all three project instructions in both Agent and Ask.**
This is a result for the tested Windows client, files and input budgets.
It does not establish a universal minimum or guarantee that a model
can load those slots. On this machine, check what the client sends
before changing GPU layers, KV placement or reasoning effort.

[Sanitized measurements](2026-12-18-copilot-local-delivery.json) ·
[Workspace and saved-edit controls](2026-12-18-copilot-project-edit.md) ·
[Verification code](../scripts/verify_copilot_delivery.py)

## A visible reply is a weak check

We sent `hi` in 35 fresh chats on VS Code 1.151.0 with its bundled
Copilot Chat 0.79.0. Both harness choices in the chat picker used
the same local custom endpoint type. The recording server returned a
predetermined acknowledgement for any accepted test request. That
lets us distinguish the UI, transport and actual input passed to a
model. There was no model, cloud inference or GPU benchmark in this test.

* **12** chats failed before sending any model request.
* **6** displayed replies even though the captured messages contained
  neither the greeting nor any complete project instruction file.
* **1** sent the greeting but omitted the three complete instructions.
* **16** delivered both the greeting and the three instructions.

The three files were the synthetic `AGENTS.md`,
`.github/copilot-instructions.md` and `.claude/CLAUDE.md`.
A file counted only when its complete text apart from surrounding
whitespace appeared. A file name or pointer was insufficient.

## Budget sweep

Each cell gives estimated **input tokens in the request actually sent**.
All profiles reserved 1,024 output tokens. The Local Ask column contains
two fresh chats per profile. Both 8K profiles ran independently. The
other cells are single trials in a fixed order. Shorter prompts can
reflect omitted context, so compare the annotations before the counts.

| Slot | Max input | Copilot Agent | Copilot Ask | Local Ask × 2 | Local Agent |
|---:|---:|---:|---:|---|---|
| 8,192 | 6,144 | Static limit | Static limit | 6,106 / 6,112, greeting and rules absent | Priority error |
| 8,192 repeat | 6,144 | Static limit | Static limit | 6,105 / 6,109, greeting and rules absent | Priority error |
| 16,384 | 12,288 | Static limit | Static limit | 5,588 / 5,588, greeting and rules absent | Message limit |
| 32,768 | 24,576 | Static limit | Static limit | 18,174 / 18,173 | 15,224, rules absent |
| 32,768 | 30,720 | Static limit | 23,327 | 18,174 / 18,175 | 28,259 |
| 65,536 | 49,152 | 32,566 | 23,325 | 18,173 / 18,172 | 28,257 |
| 131,072 | 98,304 | 32,567 | 23,324 | 18,173 / 18,174 | 28,260 |

The static error explicitly identified system messages and tool
definitions. Local Agent instead reported a missing lowest priority
node at 8K and a message limit at 16K. These are pre-request failures.
In the six small Local Ask requests, a user-role message still existed.
It carried environment or memory context and omitted the actual question.

Changing just the configured input limit at 32K restored the instructions
in Local Agent and allowed Copilot Ask through. With 30,720 configured
input tokens, Local Agent retained only 2,461 estimated input tokens
for additional history or file content on that first turn. Model
tokenizers and client estimates can differ. The client's decision to
prune or refuse occurs before the server can enforce its own budget.

## How expensive are the tool definitions?

For the matched 128K grid, we rendered each packet twice with the pinned
Qwen4 template and tokenizer. In the second render we removed the
structured tool list while keeping the same messages. The difference
includes tool formatting. The remaining messages still carry instructions
about tools. This calculation does not simulate a usable tool-free agent.

| Mode | Tools advertised | Input tokens | Without schemas | Difference |
|---|---:|---:|---:|---:|
| Copilot Agent | 24 | 32,567 | 22,189 | 10,378 |
| Copilot Ask | 7 | 23,324 | 20,039 | 3,285 |
| Local Ask, first run | 20 | 18,173 | 12,872 | 5,301 |
| Local Agent | 47 | 28,260 | 13,488 | 14,772 |

A separate 128K discovery profile reserved 16,384 output tokens.
Its first Copilot Agent greeting contained 140,914 bytes and an estimated
32,569 tokens. Its Local Ask greeting had **zero tools and 2,149 input
tokens**. That small result did not recur in the seven matched profiles,
where Local Ask advertised 20 tools. The switching sequence, output
allowance and instruction revisions differed. The mode name alone
does not fix the prompt size. Record the actual tool list every time.

The Qwen4 counter reproduced three archived native token vectors.
The numbers in this report remain estimates for the new requests.
No native prefill time, KV footprint, first-token delay or sustained
generation rate was measured. A large static prompt is a plausible
contributor to latency. These tests cannot establish the cause of any
earlier remote disconnect or prolonged inference.

## Endpoint control

The first throwaway profile used a randomly generated dummy value at
the provider level. A server expecting that exact Bearer value rejected
six attempts including five retries. Six later diagnostic attempts
confirmed an empty Bearer field on the wire. Another six header-only
probes were separate controls. None of these 18 diagnostic attempts is
included in the 62 accepted study requests.

For the successful profiles, an independent, random model-level
request header identified the test scope. The local recorder checked
that header, exact route and model ID. The Bearer field was still empty
on all 62 accepted calls. This profile used no account or personal key.
The result does not establish how a properly provisioned secret input
behaves. Do not remove authentication from an existing service. For
deployment use the [VS Code provider and secret-input reference](https://code.visualstudio.com/docs/agent-customization/model-providers)
and validate authentication separately. No production settings changed.

## Reproduce or audit

1. Use a new disposable user-data directory, empty extension directory
   and a single synthetic tree from `sources("small01")` in the
   [verifier](../scripts/verify_copilot_delivery.py). Select the built-in
   custom Chat Completions provider. Supply an isolated loopback URL,
   streaming, tools and thinking capability, with vision off. Use the
   slot, input and output limits above. Keep actual server limits truthful.
2. In separate fresh chats send the same greeting in Copilot Agent,
   Copilot Ask, Local Ask, Local Agent and Local Ask again. Check the
   picker each time. Capture the body locally, exclude HTTP secrets
   and confirm which final response appeared. Keep raw bodies private.
3. Inspect the user text and all three instruction bodies independently.
   Run the [offline counter](../scripts/measure_copilot_request.py)
   with the pinned template and tokenizer from the [Qwen4 counter](../scripts/measure_qwen4_request.py).
   It supports one unambiguous output budget field, either
   `max_tokens` or `max_completion_tokens`, and never sends a request.
4. Verify the project files, remove only the owned test listeners and
   close the isolated editor before opening the next profile.

```powershell
python -m scripts.verify_copilot_delivery
python -m scripts.measure_copilot_request request.json --template qwen4.jinja --tokenizer tokenizer.json --context 32768 --input-limit 24576
```

The verifier runs without model files. It checks the public structure,
source digests, calibration references, decisions and arithmetic.
Recounting raw prompts requires private bodies and the pinned files.
The private collection also checked editor views, selected model,
request hashes, source revisions, closed listeners and incident history.
The 11 profiles cover one endpoint control, one edit profile, two
project-order controls and the seven budget profiles. Their 62 accepted
requests include 26 tool returns. These counts are separate from the
111 earlier Continue sessions and confer no model score.
