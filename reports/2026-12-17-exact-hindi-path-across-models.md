# Which local models copied a Hindi filename exactly?

A coding assistant can silently point a program at the wrong file by
translating its name. In the archived CPU trials, 25 checkpoints received
the same Hindi instruction to return `logs/आज.txt` alone. **15 checkpoints
returned it exactly at least once.** That includes a 0.8B Qwen model.
Seven completed answers from Sarvam 30B and one from Magistral instead
returned `logs/today.txt`. Granite H-Small transliterated other parts of
the path. Even when the meaning survives, the file lookup changes.

[Every attempt, configuration, timing and evidence digest](2026-12-17-exact-hindi-path-across-models.json) · [Offline verification code](../scripts/literal_replay.py)

## What we counted

The original-message group with request hashes contains **64 attempts**.
Of the **38** that stopped with usable text, **24** were byte-exact.
Twelve changed the path or omitted it, one included extra prose and one
added whitespace. The other **26** have no content grade. Twenty reached
the output limit, five had no archived response and one stopped empty.
The result describes individual attempts. Models had different settings,
time allowances and numbers of attempts. These counts cannot estimate
the chance that a fresh deployment will succeed.

| Model and tested packing | Exact | Other completed text | Ungraded | Useful observation |
|---|---:|---:|---:|---|
| [Flint 1.1 intact IQ2](../docs/model-research/2026-12-10/flint11-reap50-and-intact.md) | 1 | 0 | 0 | 28.23 s. Separate checkpoint from the original Flint coding leader. |
| [Dory 4B Q5](../docs/tasks/2026-12-07-dory-4b/dory-4b-q5.md) | 0 | 0 | 6 | All six loop settings used their output allowance. |
| [K2 Horizon MoVA IQ2 / Q1](../docs/tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) | 2 | 0 | 6 | IQ2 had two exact replies and one limit. Q1 had four limits and one empty stop. |
| [Bolt 74B official text](../docs/model-research/2026-12-11/nemotron-bolt-74b.md) | 1 | 0 | 0 | 39.47 s. |
| [Sarvam 30B Indic IQ2 / official Q4](../docs/model-research/2026-12-11/sarvam-30b-iq2-m-indic.md) | 0 | 7 | 2 | All seven usable replies translated the path. Both limits were on IQ2. |
| [Sarvam-M IQ2](../docs/model-research/2026-12-10/sarvam-m.md) | 1 | 1 | 0 | Thinking off was exact in 24.09 s. Thinking on added visible text. |
| [Param2 Q2](../docs/model-research/2026-12-10/param2-17b-low-bit.md) | 0 | 0 | 2 | User-only prompt. The earlier explicit system-message result is a separate condition. |
| [Inkling 2 Mini Compact32 / IQ2](../docs/model-research/2026-12-02/inkling.md) | 4 | 0 | 0 | Minimal effort took 63.80 s on Compact32 and 112.56 s on IQ2. High and xhigh were also exact on IQ2. |
| [Qwen3.5 0.8B Q8](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md) | 1 | 0 | 0 | 0.89 s with thinking off. The separate cue took 1.61 s. |
| [Qwen3 14B IQ3](../docs/model-research/2026-12-10/qwen3-14b-iq3-xxs.md) | 1 | 0 | 1 | The exact off reply took 24.61 s. The next on request was interrupted by the RAM guard. |
| [Qwen3 32B IQ2](../docs/model-research/2026-12-11/qwen3-32b-iq2.md) | 1 | 0 | 0 | 47.83 s. |
| [Qwen2.5-Coder 14B Q4](../docs/tasks/2026-12-07-qwen25-coder14/qwen25-coder-14b-q4.md) | 2 | 0 | 0 | F16 KV and Q8 KV both worked, in 18.39 and 18.64 s respectively. |
| [Qwen2.5-Coder 32B IQ2](../docs/model-research/2026-12-11/qwen25-coder-32b-iq2.md) | 1 | 0 | 0 | 108.36 s. |
| [Devstral Small 2507 IQ2](../docs/model-research/2026-12-10/devstral-small-2507-iq2.md) | 2 | 0 | 0 | Both replies took over four minutes. |
| [Mistral Small 3.2 IQ2](../docs/model-research/2026-12-10/mistral-small32-iq2.md) | 2 | 0 | 0 | Both finished inside 138 s. |
| [Magistral Small IQ2](../docs/model-research/2026-12-10/magistral-small12-iq2.md) | 0 | 1 | 1 | One translation and one missing response. |
| [DeepSeek R1 Distill Qwen 14B Q4](../docs/tasks/2026-12-07-deepseek14b/deepseek-r1-distill-qwen-14b.md) | 0 | 0 | 2 | Both 192 and 640 output tokens ran out. |
| [DeepSeek R1 Distill Qwen 32B IQ2](../docs/model-research/2026-12-11/deepseek-r1-distill-32b-iq2.md) | 0 | 3 | 2 | One reply added two newlines. Trimming would change the result. |
| [GPT-OSS 20B MXFP4](../docs/model-research/2026-12-10/gpt-oss-20b-mxfp4.md) | 1 | 0 | 0 | 50.48 s. |
| [Granite 4 H-Small IQ2](../docs/model-research/2026-12-11/granite4-h-small-iq2.md) | 0 | 1 | 0 | Returned `लोग्स/आज.टेक्स्ट`. |
| [OLMo 3 7B Think IQ4](../docs/tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md) | 0 | 0 | 3 | Two limits and one missing response. |
| [Gemma 3 12B QAT](../docs/tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md) | 3 | 0 | 0 | Exact across three memory profiles, 8.99–34.52 s. |
| [Qwen3 0.6B Q4](../docs/tasks/2026-12-03-qwen3-dense/qwen3-06b-q8.md) | 0 | 1 | 0 | Finished in 2.05 s without the exact path. |
| [LFM3 1.7B Q4](../docs/model-research/2026-12-09/lfm3-17b.md) | 0 | 0 | 1 | The 512-token run hit its cap. |
| [Bolt E4B Q4](../docs/model-research/2026-12-09/nemotron-bolt-e4b.md) | 1 | 0 | 0 | 1.61 s with thinking off. |

**Legacy control.** The 26th checkpoint, [Param-1 2.9B](../docs/tasks/2026-12-07-param1-instruct/param1-q4.md), has four Q4
answers and one Q6 answer that all match in 1.73–2.09 s. The original
responses have SHA-256 digests. The saved result lacks a request hash and
a per-case deadline, so these five stay outside the table. Four Q4
requests had identical bytes but distinct closed Jobs and response hashes.

## What to do on this workstation

**Windows file replay.** The fixture placed three existing paths in an
isolated directory, each with a different marker. Matching the 38
completed visible answers against the three literal path hashes opened
the target **24 times** and a different, readable file **nine times**.
Five answers had no allowed match. The eight translations selected
`logs/today.txt`. The transliteration selected `लोग्स/आज.टेक्स्ट`.
Only the three known synthetic files could be opened. None of the
model-provided strings was passed to the operating system as a path.
This measures the consequences of the recorded text in this particular
directory. Live models may issue different tool calls.
[File results and exact source fingerprints](2026-12-17-protected-path-routing-replay.json)

The [pending read fixture](../scripts/protected_path_fixture.py) defines
four arms. Start fresh with Hindi and English separately. Then repeat
the Hindi request after replacing its marker in the same conversation.
Finally remove the target while leaving the decoys in place. Verify
the current request's exact tool argument, call ID and returned bytes.
The missing-file case must return a null marker. Keep the oracle and
fixture contents outside the prompt. Collect the actual request/return
pair before using `message_result`. Verify process ownership, final
response capture, deadlines and Job closure independently.
[Positive and negative checks](../tests/test_protected_path_fixture.py)

For a path the client already knows, carry it through the tool call as
data and compare it against the actual workspace entry before writing.
A model that returns a translated filename can still produce valid code
for the wrong file. Test copied literals, verified file reads and saved
edits separately. The Qwen4 editor recommendation still depends on its
file and patch results. This archive contains no Qwen4 attempt with this
exact message.

The cue that asks for a verbatim copy is separate from the table. Qwen3.5
Q8 copied the filename in both conditions. Sarvam IQ2 translated it and
echoed the cue. The official Q4 cue still needs a native completion.
[Original paired requests](2026-12-17-qwen35-0p8b-hindi-path-copy.md) ·
[Sarvam settings](2026-12-17-sarvam30-official-q4-literals.md) ·
[Live editor rankings](../docs/tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#ranking-for-this-workstation)

## Reproduction and boundaries

The review matched decoded message lists in the private archive, including
escaped and literal UTF-8 spellings. It excluded two known mock replies,
other system messages, translation tasks and the two cue cases from the
original comparison. The 69 original requests including the legacy group
come from 56 closed Jobs. Each Job has matching command and alias, no
cleanup errors and unchanged before/after event records. The Qwen3 14B
Job's RAM stop remains attached to both cases. The completed earlier
reply was checked independently of the uncompleted second turn.

For each original request file, call `audit_case(path, messages, expected)`
with the report's `input` and `expected` fields. Compare the digest of the
returned request and the enclosing Job as a pair. In the 64-request group,
58 responses matched original response digests, one Qwen3.5 response
matched original visible content, usage, timings and finish fields, and
five requests had no response file. For timed cases the checker uses the
original whole-request clock. It ignores hidden text and preserves raw
whitespace. The code never opens the endpoint in a saved request. All
reported model answers were archived. No new inference is credited.
