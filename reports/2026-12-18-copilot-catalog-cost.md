# When the same skill catalog comes back on every turn

**On one remote host, two identical updates accounted for an estimated
23,236 tokens in a single request.** The request contained 73,663 input
tokens. An offline copy retaining the first update and removing only
its two exact repetitions measured 50,427. This is a sizing comparison.
The live client still sent the original request.

[Remote editor trial](2026-12-18-copilot-remote-editor.md) ·
[Aggregate records](2026-12-18-copilot-remote-editor.json) ·
[Read-only checker](../scripts/measure_copilot_repetition.py)

## Why it matters for coding

The earlier [greeting sweep](2026-12-18-copilot-local-delivery.md)
showed that a 64K client profile could preserve the question and all
three instructions in the small local fixture. Here one real remote
conversation exceeded that entire slot after five user turns, even
before allowing room for an answer. The two experiments used different
workspaces and registrations. A small greeting is insufficient evidence
for a working editor budget.

| Point in the conversation | Host A input | Host A updates in history | Host B input | Host B updates in history |
|---|---:|---:|---:|---:|
| Greeting | 36,846 | 0 | 29,002 | 0 |
| Ask for policy and code | 37,041 | 0 | 29,197 | 0 |
| Ask for a changed-policy reread | 49,177 | 1 | 29,707 | 0 |
| Request the edit | 61,324 | 2 | 30,228 | 0 |
| Read back the saved file | 61,841 | 2 | 30,739 | 0 |
| Ask for the delayed stream | 73,663 | 3 | 30,939 | 0 |
| First marker in a fresh chat | 36,863 | 0 | 29,012 | 0 |
| Fifth marker | 37,655 | 0 | 29,788 | 0 |
| After four explicit file reads | 38,691 | 0 | 30,808 | 0 |

All values are Qwen4 input estimates from the actual outgoing message
and tool arrays. The two conversations on each machine use different
tasks. Keep their absolute differences separate from the controlled
comparison on the same request below.

## What repeated

The first system message on A advertised 57 skills and 23 agents.
Three skills changed position in a later catalog. Comparing the full
entry hashes as a multiset preserved all 57 skill records, including
multiplicity. The 23 agent records retained their order and contents.
The first update still represented an ordering change and was kept.

Two more user turns contained a byte-for-byte copy of the same
46,831-byte update, including its surrounding client instructions.
The final packet therefore contained the initial catalog and three
updates. The new conversation began with the later ordering and
included no more updates through seven user turns. On B there were
21 skills and 23 agents. We saw no customization update in either
conversation there. The two machines had different extensions,
permissions and available tools. These observations cannot isolate
a particular setting or establish what triggered the client update.

| Offline comparison on the same request on A | Original input | Keep first update, omit exact repeats | Difference |
|---|---:|---:|---:|
| Changed-policy request | 49,177 | 49,177 | 0 |
| Edit request | 61,324 | 49,706 | 11,618 |
| Delayed-stream request | 73,663 | 50,427 | 23,236 |

At the actual 98,304 input limit, the final request had 24,641
estimated input tokens left. The diagnostic copy had 47,877.
Do not sum the savings across the rows as though each row were
new history. Later requests reuse earlier messages.

## Practical advice

Keep the instructions the project needs. When the budget rises sharply,
check the actual update count, tool schemas and changed-file history.
At a clean task boundary, save the working changes and a concise handoff
with the current rule, source paths and remaining checks. Start a fresh
chat only when it is safe to leave the prior transcript behind. Verify
the selected harness, ask for the current files again and confirm that
the right revisions reached the model.

A larger slot can absorb extra input. KV quantization can reduce some
of the storage cost. Neither prevents the editor from sending repeated
text. The reported token difference is **not** a measured speedup,
KV reduction or accuracy improvement. Cache reuse and prefill time
require a qualified native backend.

## Check your own capture privately

From the repository root, give the checker a local text-only Chat
Completions JSON body. It prints counts and never sends data.

```powershell
python -m scripts.measure_copilot_repetition request.json
python -m scripts.measure_copilot_repetition request.json --template qwen4.jinja --tokenizer tokenizer.json
```

The first command needs only the standard library and repository
modules. The second uses the [pinned Qwen4 template, tokenizer and
runtime](../scripts/measure_qwen4_request.py). The counter reproduced
three earlier native prompt vectors. The new requests were not
submitted to a model. Keep raw files private because they may include
instructions, paths and tool outputs.

The checker recognizes the observed top-level client context format.
It compares the entire literal update, preserves changes and reversions
and ignores quoted tags in a separate user request or tool response.
It is a diagnostic for these text captures, not a general XML parser.
No packet, model setting or skill file is changed by the checker.
