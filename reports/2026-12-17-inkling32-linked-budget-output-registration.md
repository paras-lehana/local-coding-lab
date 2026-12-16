# Inkling linked-file reasoning and output controls

Two cold runs are registered against the exact typed linked-file request
that exhausted its output limit. The active controller waits for the
current schema-free request and the intervening Strata probe to close.
Qwen4's changed-rule editor arm keeps first priority at its existing
memory thresholds. Otherwise these two Compact32 arms can use one CPU
server and separate uncached requests.
[Observed typed output limit](2026-12-17-inkling32-typed-output-limit-observation.json) ·
[Sealed control settings](2026-12-17-inkling32-linked-budget-output-registration.json)

| Request | Reasoning tokens per block | Total output tokens | Fixed input |
|---|---:|---:|---|
| Recorded typed baseline | 128 | 384 | 1,796 tokens from six verified files |
| Lower reasoning budget | 32 | 384 | Same token vector and JSON schema |
| Larger reply allowance | 128 | 768 | Same token vector and JSON schema |

Each new request changes one field from the typed baseline. The first
uses llama.cpp's per-request reasoning override. The second inherits the
same server reasoning budget and raises the total output allowance. Both
keep the **3,072-token slot**, native `minimal` effort, greedy sampling
and **1,200-second deadline**. The largest request needs 2,564 positions.
The controller rechecks the native token vector, the exact numbered file
returns and the prompt cache setting before dispatch. The grader requires
a closed owned Job and a complete answer with independently checked
facts and citations. It also records native reasoning activations and
output limits.
[Pinned request parser](https://github.com/ggml-org/llama.cpp/blob/b13016/tools/server/server-common.cpp#L1658) ·
[Pinned reasoning-block sampler](https://github.com/ggml-org/llama.cpp/blob/b13016/common/reasoning-budget.cpp#L140)

The registration sent zero generation requests. A live observer owns
the serial handoff. Results from these two controls remain pending.
