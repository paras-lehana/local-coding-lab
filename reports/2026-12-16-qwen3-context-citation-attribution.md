# Qwen3 context facts and citation accuracy

The nine source-backed Qwen3 0.6B Q8 replies all returned **7/7 facts**,
including the new regional rule in each edited request. All nine omitted
the `archiveTag` citation even though they returned its correct value.
The `enabled` citation was correct at 4K and pointed to a different wrong
file at each longer context. All three source-free controls returned
exact `UNKNOWN`. [Verified streams and per-field results](2026-12-16-qwen3-context-citation-attribution.json)

| Actual input | Completed source replies | Facts per reply | Citations per reply | File cited for `enabled` |
|---:|---:|---:|---:|---|
| 4,118 tokens | 3 | 7/7 | 5/6 | `docs/policy/region.md` |
| 8,201 tokens | 3, including the separately primed edit | 7/7 | 4/6 | `docs/policy/end.md` |
| 12,249 tokens | 3 | 7/7 | 4/6 | `docs/policy/start.md` |

The audit verified 12 terminal responses and their request, response and
stream hashes across four closed CPU Jobs. The unfinished 8K edit in the
original Job retains its deadline outcome. The table uses the completed
edit from the separate prefix-primer scope. [Original 8K runs](2026-12-16-qwen3-q8-occupied-8k-context.md)

An instruction-heavy editor task needs both parts of the answer. Qwen3
found the rule values at these lengths. Its attribution would still send
an editor agent to the wrong file for `enabled`. The same fixture's
archived stock Qwen4 CPU run at **12,267** tokens passed all four cases,
including complete citations and the changed rule. Its cold turn took
1,160.89 s with no reuse measured in that profile. Treat the context
evidence as an inline source check. Repository discovery and saved code
still have their own tests. [Cross-model archive](2026-12-13-archived-context-ladder-cross-profile.md)

## Matched format comparison

The new packets preserve the same user content and sampling for the cold
unconstrained, typed-object and typed-object-with-path-choices arms. All
six citation fields have the same three options drawn from the supplied
files. The changed-rule request changes exactly one region value and keeps
the same path options. The omission request remains unconstrained so
`UNKNOWN` stays valid. Each request uses a cold evaluation. Four invalid
packet controls rejected missing source bytes, a seed change, source text
in an omission request and a pre-existing output constraint.
[Packet builder](../scripts/prepare_context_citation_pair.py)

Compare the required key count and mapped paths separately. A grammar can
require an `archiveTag` key and restrict its options. The model still has
to choose the right source. The 4K comparison keeps the reviewed 16K CPU
profile and its existing admission floors. The 1K follow-up uses the
independently qualified 2K profile and reports under its own input and
output budgets. A fresh native result is required to establish whether
either format improves attribution. [Earlier unrelated schema test](2026-12-14-compact-qwen3-lantern-schema.md)
