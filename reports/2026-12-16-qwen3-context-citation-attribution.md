# Qwen3 context facts and citation accuracy

At **1,111 actual input tokens**, the corrected schema raised Qwen3 Q8
from **4/6 to 5/6 citations**. It filled in the missing archive citation.
The model still linked `enabled` to the end policy, including when it had
to choose among the exact three paths. All four source replies returned
**7/7 facts**. [Native comparison](2026-12-16-qwen3-q8-1k-nested-citation-schema-native.json)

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

### Native 1K results

| Condition | Full reply | Format passed | Facts | Citations |
|---|---:|---|---:|---:|
| Unconstrained | 19.60 s | No | 7/7 | 4/6 |
| Required keys and types | 20.78 s | Yes | 7/7 | 5/6 |
| Required keys and identical path choices | 21.82 s | Yes | 7/7 | 5/6 |
| Changed middle rule and identical path choices | 21.35 s | Yes | 7/7 | 5/6 |
| Source omitted | 0.40 s | Exact `UNKNOWN` | — | — |

The first five-request Job used `response_format.schema` with
`type: json_schema`. The pinned server reads `response_format.json_schema.schema`
for that type. The first run therefore exercised generic JSON mode, and
the three source-format requests each scored 4/6 citations. The replay
changed only the wrapper on those three requests. Both unconstrained
answers matched byte for byte. A source check found the same wrapper
requirement in the earlier Lantern runtime, so its completed grades
stay recorded as a generic JSON comparison.
[First Job](2026-12-16-qwen3-q8-1k-citation-controls-native.json) · [Pinned parser](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/tools/server/server-common.cpp#L1379-L1397) · [Lantern correction](2026-12-14-compact-qwen3-lantern-schema.md)

Both Jobs closed empty and preserved the monitored Windows events. The
corrected run used one 2,048-token CPU slot, a 384-token output cap and
119 MiB of allocated q8_0 K/V. Peak process memory was **0.782 GiB resident**
and **0.233 GiB private commit**. The earlier 4K observer timed out before
loading. The corrected 4K comparison retains its earlier memory floors
and will run only in a window available to the diagnostic.

Four archived 12K ledger rows inherited the primer's one-token output
setting. The four exact requests used `max_tokens=1024`. The ledger now
flags this in the affected rows and the correction receipt links every
request hash. The original sealed attempts and grades are preserved.
[Wire metadata correction](2026-12-16-qwen3-1k-citations-canonical-adoption.json) · [Updated matrix](2026-12-16-experiment-tables-qwen3-1k-nested-citations-v1/index.md)
