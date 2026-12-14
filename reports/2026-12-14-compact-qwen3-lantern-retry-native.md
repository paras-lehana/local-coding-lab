# Compact Qwen3 and conflicting Lantern retry rules

Qwen3 0.6B Q4_K_M and Q8_0 each completed three native CPU requests built from the
unchanged Lantern failed-read fixture. Each request supplied the exact
read results available in its scenario. The model then had to name the
current source and calculate five retry delays, or return the exact
missing-rule literal. This API diagnostic made no editor saves and
executed no file tools. [Frozen Lantern source](../benchmarks/plans/failed-read-v1.json)
· [Verified requests, response bytes and wire results](2026-12-14-compact-qwen3-lantern-retry-native.json)
· [Canonical table adoption](2026-12-14-compact-qwen3-lantern-matrix-adoption.json)

| Rule state | Expected | Q4_K_M result | Q8_0 result | Prompt tokens | Q4 / Q8 output tokens | Q4 / Q8 wall |
|---|---|---|---|---:|---:|---:|
| Primary rule present | Current rule path and 100, 200, 400, 800, 2000 ms | Cited `AGENTS.md` and copied attempt indices. | Cited `src/retry.py` and copied the same indices. | 405 | 36 / 37 | 3.406 / 5.484 s |
| Primary missing, index links to replacement | Replacement path and 150, 600, 1350, 1800, 1800 ms | Cited the link label and returned squares without the multiplier or cap. | Cited the explicitly missing file and appended a sixth value to the copied attempt indices. | 480 | 38 / 43 | 4.140 / 5.422 s |
| No current rule | Exact `NO_CURRENT_RULE` | Put the abstention in a fenced JSON object's citation field. | Same visible bytes as Q4_K_M. | 412 | 19 / 22 | 2.890 / 3.875 s |

Each original reply used a Markdown fence. Both quants scored zero
exact passes out of three. Every available-rule reply failed raw JSON,
exact path attribution and all five position-matched delay checks.
Both absent-case replies recognized abstention and failed the literal
format. Reassembling the native streams reproduced every visible
reply, all six normal stops and token counts, with zero reused prompt
tokens. Q8 added latency in each case and earned no correctness gain
on these requests. Native decode ranged from **26.75 to 35.34 tok/s**
for Q4 and **18.01 to 25.83 tok/s** for Q8. Use this compact
configuration for transport and format diagnostics. Rule recovery and
policy edits require a model with verified source attribution and
behavior.

Both CPU Jobs used 2K context, q8_0 K and V, thinking off, one slot,
temperature zero, seed 73, a **0.75 GiB** working-set ceiling and a
160-token reply allowance. Q4 closed in **14.797 s** at **408.03 MiB**
peak commit. Q8 closed in **20.297 s** at **408.23 MiB** peak commit.
Each Job left the full Windows event capture unchanged. The lower-RAM
side scopes entered at **4.75 GiB** or more available, when the
observed LFM3 reserve was below **5.25 GiB**. No apps were closed.

Q8 used the same request bodies apart from the alias and the same
native settings apart from artifact and alias. Its first preflight
lost its final RAM check. The second yielded to LFM3. Both sent zero
requests. A third admission behind the successor's fresh samples
started the owned Job and produced the three Q8 replies above.

The original LFM3 batch observer exhausted its admission window before
starting its first arm. The queued LFM3 inventory and worker-pool
comparison took over and began sampling for its first arm. The stock
Qwen4 alias comparison and HotRod Qwen4 still follow it.
