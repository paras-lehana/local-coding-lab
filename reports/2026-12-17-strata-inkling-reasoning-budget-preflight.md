# Inkling SQL reasoning-budget comparison after CUDA qualification

Strata's direct token command supplies the exact 137-token SQL input with
a four-token generation allowance. The engine's `--serve` protocol and its
serving wrapper add a separate path for an explicit reasoning budget. The
wrapper counts reasoning, adds a closing message if the budget is reached
and continues generation with the consumed tokens included in the prompt.
The pinned llama.cpp comparison can force a configured message plus the
template end tag inside its sampler. These interventions can change the
answer even when both requests specify 128 or 512 reasoning tokens.
[Strata stdio protocol](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/ink_serve.h#L1629) ·
[Strata wrapper budget test](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/serve/test_inkling_reasoning_budget.py#L102) ·
[llama.cpp sampler parameters](https://github.com/ggml-org/llama.cpp/blob/b13016/common/common.h#L270)

| Order | Run | Evidence to record |
|---|---|---|
| 1 | Direct four-token CUDA qualification, drafting off | Owned Job closure, effective backend, exact frozen token vector, native tokens and current memory floors. |
| 2 | Strata serving wrapper at 128 and 512 reasoning tokens, 2,048 total output tokens | Exact initial IDs, effective reasoning limit, generated and inserted token counts, wrap-up IDs, cached prefix after any continuation, first visible time, whole-request time and the unmodified final. Pin the same weights, 4K context and exact routing. |
| 3 | Compare with the existing two llama.cpp CPU arms | Grade complete SQL with the same isolated 20-check evaluator. Attribute differences to the complete serving profile until both backends have demonstrated the same cap boundary and inserted tokens. |

The direct token reader passed offline controls with the real frozen
prompt, a complete reasoning-to-text fixture, both native CSV endings,
missing final text, missing end markers and malformed transport. It
requires the expected Inkling control sequence and end-of-sampling token
before it selects a final for review. An output limit or unsupported
sequence stays unscored. The private reader's SHA-256 is
`c4593887e2012d60540e9df1a0960138c072ee72dd19e5a96c97c743c73b008d`.
These checks generated zero model tokens.
[Exact four-token registration](2026-12-17-strata-233-inkling-exact-prefix-registration.md) ·
[Matched CPU budget results](2026-12-17-inkling32-compact-4k-frozen-sql-cap512.md)

At 02:23 IST the Windows counter showed 5,371 MiB available physical RAM,
including 5.06 GiB of standby pages. The simultaneous Bonsai sample showed
roughly 11.1 GiB available commit and 6,421 MiB free VRAM, with a 2.75 GiB
Bonsai working set. Standby was already available for reuse. The useful
next capacity measurement is after the owned CPU Job exits, before another
model loads. The Strata entry floor stays at 8 GiB physical RAM. The Qwen4
changed-rule entry floor stays at 10 GiB.
