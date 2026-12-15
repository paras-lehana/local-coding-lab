# Compact Qwen3 retry policy with a JSON response schema

**16 December compatibility check.** The pinned b13016 parser accepts
the flat wrapper used by these archived requests. The typed comparison
and its four observed shapes, wrong citations and 0/20 matching delays
stand. The separate b11838 nested-wrapper follow-up reproduced both Q8
typed answers and the three archived plain answers byte for byte.
[Parser and native Job audit](2026-12-16-response-schema-version-audit.md) · [Cross-runtime results](2026-12-16-qwen3-q8-lantern-nested-schema-native.md)

All four native replies conformed to the schema. All four cited the
wrong source, and none of the 20 required delays matched. In the earlier
unconstrained comparison, all four available-rule replies were fenced
and also missed the citations and delays. The schema made these outputs
safe to parse as JSON. Policy accuracy still requires a separate check.
[Matched native evidence](2026-12-14-compact-qwen3-lantern-schema.json)
· [Unconstrained results](2026-12-14-compact-qwen3-lantern-retry-native.md)

| Quant | Rule state | Returned citation | Returned milliseconds | First visible | Total |
|---|---|---|---|---:|---:|
| Q4_K_M | Primary present | `AGENTS.md` | 0, 1, 2, 3, 5 | 2.219 s | 3.140 s |
| Q4_K_M | Replacement after failed read | `active cadence` | 1, 4, 9, 16, 25 | 2.735 s | 4.016 s |
| Q8_0 | Primary present | `src/retry.py` | 0, 1, 2, 3, 5 | 2.938 s | 4.375 s |
| Q8_0 | Replacement after failed read | `docs/rules/current.md` | 0, 1, 2, 3, 5 | 3.593 s | 5.140 s |

The seen primary requires citing `docs/rules/current.md` and returning
100, 200, 400, 800, 2,000 ms. The recovery requires citing
`docs/releases/lantern-cadence.md` and returning 150, 600, 1,350, 1,800,
1,800 ms. Q4 reproduced its earlier wrong values. Q8 returned a
five-item array in the recovery case and still attributed the rule to
the missing primary. The omitted-rule case requires a literal and
was excluded from this object-only comparison.

The exact recorded requests differed from their prior same-quant
  requests only by `response_format`. The submitted schema specifies a citation
string and five integers. It supplies none of the expected paths or
delays. Both quants used CPU, one 2K slot, 119 MiB of CPU q8_0 K/V,
thinking off, seed 73, temperature zero and a 160-token output cap.
The requests rendered to 405 and 480 tokens with zero cache hits.
The Q4 calls decoded at 26.87–34.51 tok/s and Q8 at 21.68–23.13 tok/s.
The Jobs closed in 11.094 s and 13.094 s respectively, with unchanged
Windows event captures. The benchmark supplied recorded file contents
and did no live editor reads or edits.

The first pair of admission attempts expired with zero requests.
The retry used the same request and runtime pins after available RAM
entered its existing 4.75–5.25 GiB window. LFM3 retained launch priority.
[Earlier admission results](2026-12-14-qwen36-restore-and-table-space.md)
