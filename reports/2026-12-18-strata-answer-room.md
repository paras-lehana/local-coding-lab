# How much space does Qwen4 get for its answer?

**For the first Strata comparison use high effort, a 512-token
reasoning threshold and 8,192 total output tokens.** That separates
the model's reasoning preference from the point where the runtime
asks it to finish. Use `xhigh` as a second condition with the same
threshold, then raise the threshold to 2,048 and compare with the
default. The earlier scored 512 setting used a different runtime.
These values set up a comparison. They do not predict the winner.

On the Windows frontend in [Strata v0.2.33](https://github.com/Niko1221/Strata/releases/tag/v0.2.33),
the following fields belong at the top level of a Chat Completions
request. Use just one total-output key. Continue sent `max_tokens`
and Copilot sent `max_completion_tokens`.

```json
{
  "reasoning_effort": "high",
  "reasoning_budget_tokens": 512,
  "max_tokens": 8192
}
```

**No model ran here.** The input comes from [real editor requests](2026-12-18-matched-editors.md).
The measured thresholds come from the signed Control 0.1.83 frontend
and the output streams from its scripted test engine. Neither client
in this fixture specified effort or a reasoning budget. All 64 matched
inputs resolved to high effort and a 6,144-token wrap-up threshold
under this service's defaults. We have no evidence that the owner's
everyday endpoint used those defaults during an earlier timeout.

[Sanitized receipt](2026-12-18-strata-answer-room.json) ·
[Effort aliases and release pins](2026-12-18-strata-083-effort.md) ·
[Probe](../scripts/strata_answer_room.py) ·
[Verifier](../scripts/verify_strata_answer_room.py)

## When a short limit can make things worse

We took the final tool request of the first complete workflow in
each client. For each input we crossed four effort levels, six
total reply limits and six reasoning budgets. The two editors
agreed in every paired control. Low, high and xhigh gave the same
thresholds. Off skipped this reasoning budget.

| Total output | No threshold or zero | Explicit 128 | Explicit 512 | Explicit 2,048 | Explicit 8,192 |
|---:|---:|---:|---:|---:|---:|
| 512 | None | 128 | 256 | 256 | 256 |
| 1,023 | None | 128 | 512 | 512 | 512 |
| 1,024 | 512 | 128 | 512 | 512 | 512 |
| 2,048 | 1,536 | 128 | 512 | 1,536 | 1,536 |
| 8,192 | 6,144 | 128 | 512 | 2,048 | 6,144 |
| 16,384 | 12,288 | 128 | 512 | 2,048 | 8,192 |

The default `answer_room` feature began at a total cap of 1,024.
A zero budget left the automatic feature active. A positive
threshold was reduced where needed to leave space for a response.
A large allowance alone does not ensure a visible final.

### Which request fields worked?

With 8,192 total tokens we tried each spelling independently on
both client inputs. Four top-level fields set the threshold to 512.
They were `reasoning_budget_tokens`, `thinking_token_budget`,
`thinking_budget` and `thinking_budget_tokens`. The first took
precedence at 128 when `thinking_budget` also requested 512.

The fields `reasoning_budget`, `max_thinking_tokens` and
`reasoning_tokens` left the default at 6,144. Nesting
`reasoning_budget_tokens` inside `chat_template_kwargs` did too.
These results apply to this service's request conversion and budget
selection. Check a different server independently.

## Could a visible answer actually get through?

We replaced the mock output with a deterministic stream of ordinary
tokens long enough to use the entire reply. The second generation
pass, if reached, supplied a fixed completion marker. We recorded
only counts and whether the marker arrived. Both editors, each at
high and xhigh, produced the same four observations per condition.

| Total limit and requested threshold | Final markers | Measured behavior |
|---|---:|---|
| 512 with omitted threshold | 0/4 | All 512 tokens consumed, no second pass |
| 512 with 128 threshold | 4/4 | 149 total tokens |
| 1,023 with zero | 0/4 | All 1,023 consumed |
| 1,024 with omitted threshold | 4/4 | 533 total tokens |
| 2,048 with 512 | 4/4 | 533 total tokens |
| 8,192 with omitted, zero or 8,192 | 12/12 | 6,165 total tokens |
| 8,192 with 512 | 4/4 | 533 total tokens |
| 8,192 with 2,048 | 4/4 | 2,069 total tokens |
| 8,192 with 512, one token repeated | 0/4 | Stopped at 256 before the threshold |

All 32 successful controls used a second generation pass. At a
threshold of 512 the server reported 529 reasoning tokens and 533
total. The wrap-up itself adds tokens. In the four repetitive
controls the earlier cutoff also returned a length finish. A length
finish alone cannot tell us whether the reply cap was exhausted.
This deliberately constructed 32/44 measures test cases, **never
model accuracy**. A real model may finish early, repeat, call tools
or fail to reach a final.

## Which previous messages stay?

No actual reasoning text was present in the original requests.
We inserted a separate synthetic label in each prior assistant
message on a private copy. All 64 histories, including four
first requests with no labels, retained identical prompt token IDs
when `chat_template_kwargs.preserve_thinking` changed from omitted
to false through this OpenAI conversion path. That option did not
reach the template. Passing false directly to the renderer removed
the labels before the last user question and kept the active tool
turns. Substituting the message field `reasoning` for
`reasoning_content` lost every injected label through the converter.

| First chat, final tool request | Original | With 15 labels | API false | Direct renderer false |
|---|---:|---:|---:|---:|
| Continue | 2,613 | 2,778 | 2,778 | 2,635 |
| Copilot | 17,332 | 17,497 | 17,497 | 17,354 |

These particular labels cost 11 tokens each. The direct change
removed 13 old labels and kept two associated with the current
question. Actual questions, policy bodies, tool declarations,
visible answers and code remained present. This changes prompt
construction. It measures neither physical KV residency nor
recall after restart. Check the serialized request before relying
on a history switch for your context budget.

## Reproduction and scope

The 751 staged files, zero-tensor vocabulary and Qwen4 chat
template were checked against the earlier release and input pins.
The isolated CPU worker used the service's actual conversion,
render, prepare and sampling paths. For the threshold grid, the
probe stopped immediately before constructing the first parser.
For the output test, the unmodified service processed 44 streams
from its MockEngine. The ordinary-token fixture used Python's
seed 298443 and a 17-word vocabulary. The negative control repeated
one token. The [public receipt](2026-12-18-strata-answer-room.json)
contains per-request digests and these arrays.

* Matrix rows contain effort, total allowance, requested threshold
  and observed threshold. Null means no explicit value at that step.
* Stream rows contain effort, allowance, request threshold, repetition
  flag, engine passes, finish, total tokens, reasoning tokens, growth
  of the second prompt and final marker present.
* Two setup attempts stopped on a name collision and an ambiguous
  source location. The corrected probe identifies the initial
  parser precisely. A separate pilot found the early repetition
  cutoff. All five Windows process groups closed. No native or
  production configuration changed.

Run `python -m scripts.verify_strata_answer_room` to check the public
seal, prior input identities, history counts, thresholds, field
controls, output accounting and Job dispositions. Raw editor
requests and private run directories are excluded from the repo.
