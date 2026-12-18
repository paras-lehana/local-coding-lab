# Qwen4 reasoning controls and Flash-Next in Strata 0.2.33

**Use `xhigh` for the highest explicit Qwen4 effort on this frontend.**
The request value `ultra` was rejected in all 64 checks. Omitting the
field or sending `medium` produced the same input tokens as `high`.
The common alias `max` produced the same tokens as `xhigh`.

This tests input construction in **Strata Control 0.1.83**, the Windows
frontend distributed in [release 0.2.33](https://github.com/Niko1221/Strata/releases/tag/v0.2.33).
The provider's conversion is part of this result. The underlying
Qwen4 template has four levels. Other APIs may handle aliases
differently. No model was loaded and no coding quality or throughput
was measured.

[Evidence](2026-12-18-strata-083-effort.json) ·
[Eight editor runs](2026-12-18-matched-editors.md) ·
[Release pins](2026-12-17-strata-233-qwen4-release-pins.md) ·
[Previous Flash-Next comparison](2026-12-18-flash-strata-editor.md)

## What each request produced

| Requested effort | Rendered level | Thinking active | Inputs | Input tokens vs default |
|---|---|---|---:|---:|
| Field absent | high | Yes | 64 | 0 |
| off | off | No | 64 | +1 |
| low | low | Yes | 64 | 0 |
| medium | high | Yes | 64 | 0 |
| high | high | Yes | 64 | 0 |
| xhigh | xhigh | Yes | 64 | +1 |
| max | xhigh | Yes | 64 | +1 |
| ultra | Rejected | No prompt | 64 | — |

There were **512 checks, 448 accepted and 64 expected rejections**.
The inputs included a greeting, complete file reads, a policy change,
an edit, a reread and prior answers. Each accepted turn retained
its 8,192-token output allowance. The four levels yielded four distinct
token sequences for each request. The `low` and `high` sequences had
equal lengths and different IDs. The explicit aliases produced identical
prompt and token digests to their mapped levels. A one-token input
difference cannot predict time spent generating the answer.

For quality testing keep the best measured Qwen4 setting, high with
the earlier 512-token reasoning budget, as the comparison point.
Treat effort, a hard reasoning budget and total reply space as three
independent controls. Compare all four levels with a common total
reply allowance before testing longer reasoning budgets. Require a
visible final, correct changed-policy use and a saved patch.

## Flash-Next changed very little in this test

Across the previous 109 archived inputs, the two frontend versions
matched on all captured rendering, token, schema and control fields.
The long-chat calibration again returned 51,534 input tokens. The
new comparison added 64 inputs from the matched Continue and Copilot
runs, two complete conversations apiece. These are maximum inputs
across each 32-request set.

| Model and formatter | Continue | Copilot |
|---|---:|---:|
| Qwen4 Q4_K_M, llama.cpp b13016 | 2,613 | 17,332 |
| Qwen4 Q4_K_M, Strata 0.1.83 default | 2,613 | 17,332 |
| Qwen4 Q4_K_M, Strata 0.1.83 xhigh | 2,614 | 17,333 |
| Flash-Next Q2, llama.cpp b13016 | 2,811 | 17,531 |
| Flash-Next Q2, Strata 0.1.83 | 2,793 | 17,495 |

The Qwen4 default lengths agreed for every matched request.
Flash-Next saved 18 tokens with two Continue functions and 36 with
four Copilot functions. Its parsed function definitions and parameter
schemas matched the originals. Focus the next native runtime
comparison on expert placement, cold prompt reading, drafting,
repeated work and actual output quality.

## Evidence boundaries

The Windows Control archive was 63,808,642 bytes. Its SHA-256 matched
the [verified signed feed](2026-12-17-strata-233-qwen4-release-pins.json).
The staged frontend used 751 verified files. The tokenizer inputs
were the existing zero-tensor headers. Separate bounded CPU jobs
used the OpenAI message converter, model-specific renderer and
prompt encoder with a mock engine. The output text decoded from
the token IDs matched the rendered prompt. Fresh service encodes
matched cached-service token IDs on accepted inputs. Both jobs
exited successfully and their process groups were empty.

This records the frontend conversion path. It cannot show which
effort a live editor would select without a request capture, whether
a GPU kernel activated or whether the model obeyed the policy.
Run `python -m scripts.verify_editor_pair` to cross-check the two
public reports, pinned release, case counts, prompt identities,
alias equality and input budgets.
