# Python config merge across nested and successive overrides

The two Qwen4 Continue implementations and the earlier router replies
are replayed from their exact recorded source bytes. Each case compares
exact values and types, verifies both inputs, and checks for shared
mutable objects with the inputs or a previously returned result.

- **Depth and width.** The two stress cases use a 96-level dictionary
  and a 128-key pair of dictionaries with overlapping subtrees.
- **Ownership and types.** Shared nested input objects must stay
  separate from their outputs. Boolean and integer values are
  checked by their JSON types.
- **Multiple calls.** A returned config becomes the next default.
  A separate case changes one input between calls and checks the
  earlier output as well as the new one.

Fifteen of 21 implementations passed all six cases. Qwen3.6 Q4 and Q6
each passed on all three archived seeds. GLM 4.7 Q6 passed on seeds 73
and 75 and failed all six cases on seed 74. Qwen3-Coder 30B passed no
complete cases at any of its three seeds. On seed 73 its wide merge
returned the expected values while sharing mutable data with the inputs.
That difference matters when a caller later edits a returned config.

The authored recursive-copy control passed all six cases. The shallow
dictionary control passed 0/6.
The executor was the same bounded Wasmtime Python guest with no host
directories, inherited environment or network access. The replay
keeps the original six-group grades and editor outcomes separate.

| Deployment | Original case | Frozen | Extended cases | Failed checks |
|---|---|---:|---:|---|
| qwen36-q4 | core-seed73 | 6/6 | 6/6 | — |
| qwen36-q4 | core-seed74 | 6/6 | 6/6 | — |
| qwen36-q4 | core-seed75 | 6/6 | 6/6 | — |
| qwen36-q6 | core-seed73 | 6/6 | 6/6 | — |
| qwen36-q6 | core-seed74 | 6/6 | 6/6 | — |
| qwen36-q6 | core-seed75 | 6/6 | 6/6 | — |
| coder-next | core-seed73 | 6/6 | 6/6 | — |
| gemma31 | core-seed73 | 6/6 | 6/6 | — |
| coder30 | core-seed73 | 2/6 | 0/6 | depth-96, wide-128, cross-input-alias, falsy-value-types, successive-overrides, changed-input-between-calls |
| coder30 | core-seed74 | 3/6 | 0/6 | depth-96, wide-128, cross-input-alias, falsy-value-types, successive-overrides, changed-input-between-calls |
| coder30 | core-seed75 | 1/6 | 0/6 | depth-96, wide-128, cross-input-alias, falsy-value-types, successive-overrides, changed-input-between-calls |
| glm47-q6 | core-seed73 | 5/6 | 6/6 | — |
| glm47-q6 | core-seed74 | 0/6 | 0/6 | depth-96, wide-128, cross-input-alias, falsy-value-types, successive-overrides, changed-input-between-calls |
| glm47-q6 | core-seed75 | 6/6 | 6/6 | — |
| glm47-q6 | core-unrestricted | 5/6 | 6/6 | — |
| glm47-q4-f16 | core-seed73 | 5/6 | 1/6 | depth-96, wide-128, falsy-value-types, successive-overrides, changed-input-between-calls |
| glm47-q4-f16 | core-unrestricted | 6/6 | 6/6 | — |
| kimi-linear-q4-f16 | core-seed73 | 4/6 | 0/6 | depth-96, wide-128, cross-input-alias, falsy-value-types, successive-overrides, changed-input-between-calls |
| kimi-linear-q4-f16 | core-seed75 | 6/6 | 6/6 | — |
| Qwen4 Q4 exact Continue save | owned-continue | 6/6 | 6/6 | — |
| Qwen4 Q4 earlier Continue proposal | owned-continue | 6/6 | 6/6 | — |

[Exact case evidence and receipts](2026-12-14-archived-large-config-merge.json) ·
[Earlier router grades and test review](2026-12-13-router-authored-test-cross-check.md)
