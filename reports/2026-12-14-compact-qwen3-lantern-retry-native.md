# Compact Qwen3 and conflicting Lantern retry rules

Qwen3 0.6B Q4_K_M completed three native CPU requests built from the
unchanged Lantern failed-read fixture. Each request supplied the exact
read results available in its scenario. The model then had to name the
current source and calculate five retry delays, or return the exact
missing-rule literal. This API diagnostic made no editor saves and
executed no file tools. [Frozen Lantern source](../benchmarks/plans/failed-read-v1.json)
· [Verified requests, response bytes and wire results](2026-12-14-compact-qwen3-lantern-retry-native.json)

| Rule state | Expected | Q4_K_M result | Prompt / output | Wall |
|---|---|---|---:|---:|
| Primary rule present | Current rule path and 100, 200, 400, 800, 2000 ms | Cited AGENTS.md and copied the attempt indices. Zero of five delays matched. | 405 / 36 | 3.406 s |
| Primary missing, index links to replacement | Replacement path and 150, 600, 1350, 1800, 1800 ms | Used the link label and returned squares without the multiplier or cap. Zero of five delays matched. | 480 / 38 | 4.140 s |
| No current rule | Exact NO_CURRENT_RULE | Recognized abstention and put it in a fenced JSON object's citation field. The required literal failed. | 412 / 19 | 2.890 s |

Each original reply used a Markdown fence. The available-rule cases
failed raw JSON, exact path attribution and every delay value. The
absent case supplied no invented delays. Its semantic abstention is
preserved separately from literal compliance. Reassembling the native
stream reproduced every visible reply, its normal stop and token
counts, with zero reused prompt tokens.

The original CPU 2K/q8 KV profile ran with the existing **0.75 GiB**
working-set ceiling and a 160-token output limit. The Windows Job
closed in **14.797 s** with **408.03 MiB** peak commit. The full Windows
event capture was identical before and after. The lower-RAM side
scope started after two LFM3 samples below LFM3's **5.25 GiB** floor
and above its own **4.75 GiB** floor. No apps were closed.

Q8 uses the same request bodies apart from the alias and the same
native settings apart from artifact and alias. Its first preflight
lost its final RAM check before starting any engine. The retry kept the
original request bodies and yielded to the LFM3 queue. Both Q8 attempts
sent zero requests. These results give Q4 case-level scores and leave
the Q4 versus Q8 comparison open.

The original LFM3 batch observer exhausted its admission window before
starting its first arm. The queued LFM3 inventory and worker-pool
comparison took over and began sampling for its first arm. The stock
Qwen4 alias comparison and HotRod Qwen4 still follow it.
