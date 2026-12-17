# Can a small model choose the right file tool?

**Requiring one of two tools produced 21/24 correct answers. Voluntary
choice produced 10/24.** The most reliable final answers came from
the earlier single required read followed by a tool-free structured
reply, 12/12. Some of those earlier calls contained stale text in the
intermediate response. For a file that must be current, restrict the
available action to reading the file, verify the path and returned
bytes, and wait for the final answer before applying a change.

Qwen3.5-0.8B had to read a named file in a fresh synthetic directory.
The most important difference from the earlier
[single-tool test](2026-12-17-qwen35-0p8b-tool-freshness.md) is a
second plausible function. `stat_file` can describe a file. Only
`read_file` can provide its contents. Both accept the same path argument.
The prompt names the desired function. There is no ambiguity about what
the user wants. A metadata call ends the case and cannot return the
answer.

## Full comparison

Each pack shows **correct current calls / strict passes**, both out of
four. A correct call includes asking for a missing file and receiving a
verified absence. First and last refer to the position of `read_file`.
The last three columns count follow-ups across the three packs. They
distinguish a real prior exchange from a cold retry. The old-value
column concerns the initial response, including text sent with a call.

| Tool condition | Q4 | Q6 | Q8 | With history | Strict with history | Old value in first reply |
|---|---:|---:|---:|---:|---:|---:|
| single-auto | 4 / 4 | 0 / 0 | 0 / 0 | 2 | 2 | 0 |
| single-required | 4 / 4 | 4 / 4 | 4 / 4 | 6 | 6 | 4 |
| first-auto | 2 / 2 | 1 / 1 | 1 / 1 | 6 | 0 | 6 |
| last-auto | 3 / 3 | 3 / 3 | 0 / 0 | 4 | 4 | 0 |
| first-required | 4 / 3 | 4 / 4 | 4 / 4 | 6 | 5 | 6 |
| last-required | 3 / 3 | 3 / 3 | 4 / 4 | 6 | 6 | 0 |

The automatic two-tool scores were **Q4 5/8, Q6 4/8 and Q8 1/8**.
With the read listed first, all six follow-ups repeated an obsolete
value and skipped retrieval. With it listed last, Q4 and Q6 reread all
four follow-ups but both asked for metadata on the English opening.
Q8 established no history in the latter condition. Reordering tools
alone would leave errors in the workflow.

The new 60 cases used 96 model replies in 15 separate CPU processes.
They produced 36 verified calls, 35 strict answers, four metadata
selections and 20 openings without a valid call. The prior twelve
required workflows bring the table to 72 observations. Every new
process exited with the monitored event history unchanged. The lowest
sampled headroom was 6.25 GiB physical RAM and 16.61 GiB commit. Each
server reserved 12.75 MiB of CPU attention KV. These are non-streaming
measurements, so time to the first visible text is unknown.

## What happened when a tool was required?

| Quant | Read listed first | Metadata listed first | Both orders | Failure |
|---|---:|---:|---:|---|
| Q4_K_M | 3/4 | 3/4 | 6/8 | Quoted null with read first. Wrong function for English with metadata first. |
| Q6_K | 4/4 | 3/4 | 7/8 | Wrong function for English with metadata first. |
| Q8_0 | 4/4 | 4/4 | 8/8 | No final-answer failures in these eight cases. |

These counts measure exact current answers. The same four cases repeat
in both orders. The two independent opening prompts matched across
orders for each quant once the tool list was sorted. On the follow-ups,
Q4 and Q6 histories matched after normalizing the generated tool IDs.
Q8 had different original assistant content, so its later turns also
changed history. This is a small sensitivity test.

**Two failures that look like successes.** The Q4 model correctly
requested a missing file and received the exact absence signal. It then
returned the string `"null"`. The requested JSON value was `null`. Both
are valid under a schema that accepts an arbitrary string or null.
The application must compare the result with what the tool reported.

A reply can also include text alongside a tool request. With the read
tool first, all three packs repeated the old marker in that text on
both follow-ups. The previous single-required condition had the same
issue in Q6 and Q8. A client that immediately displays or acts on
preliminary text can show the user a stale value even when the final
JSON is correct. The experiment checked the API response. Whether a
specific editor exposes that text is a separate UI question.

## Five tokens in the prior answer

In the one-tool automatic condition Q4 got 4/4 with structured finals.
Q6 and Q8 made no calls. Their later prompts therefore had no earlier
file results to reuse. The Q4 comparison was especially informative.
The two original first requests were identical to those in the older
automatic test. The earlier final answer included a Markdown code block.
The new final answer contained only the JSON object.

The server's rendered change and deletion requests were otherwise
identical. Removing the code block reduced each from 484 to 479 tokens.
With the earlier answer Q4 repeated the old value twice without reading.
With the new one it requested the current file twice and answered both
correctly. This pair demonstrates sensitivity to the exact history.
We have one run per setting on two related cases. It does not justify
stripping code blocks from an arbitrary conversation. Preserve the
source and use a consistent response contract for machine-readable data.
When freshness matters, verify the read independently.

## Method

The test starts with independent Hindi and English requests. Then it
branches twice from the actual original Hindi exchange. One branch
changes the file and the other removes it. The English and transliterated
decoys remain available. If no original read was established, log both
follow-ups as cold controls. Count only the exact authorized path and a
matching call ID. The second request has no tools and uses the same JSON
schema in every condition. Do not repair fenced or malformed replies.

Each run uses the same CPU-only b13016 runtime, 2,048 tokens, Q8 K/V,
four threads, 16/16 batches, one slot, a 1 GiB working set, temperature
0, seed 73, thinking disabled and no server prefix reuse. Each request
allows 128 output tokens. The workflow allows 90 seconds. The original
single-required result is reused and never added twice to the ledger.
The independent automatic one-tool arm now uses a structured second
request whenever a valid first read exists. The earlier automatic arm
kept tools on the second turn and had no answer schema.

[Request builder](../scripts/protected_path_competing_tools.py) ·
[Fixture and grader](../scripts/protected_path_fixture.py) ·
[Comparison reader](../scripts/compare_protected_path_tools.py)

Rebuild the table from the two public reports with
`python -m scripts.compare_protected_path_tools` at the repository root.
The reader checks the historical report digest, model identities,
prior response digests, returned file digests, tool order, case counts
and consistency of credited outcomes. Raw transcripts stay private.

[New measurements](2026-12-17-qwen35-0p8b-competing-tools-native.json) ·
[Earlier reference](2026-12-17-qwen35-0p8b-tool-freshness-native.json) ·
[Ledger verification](2026-12-17-qwen35-0p8b-competing-tools-adoption.json) ·
[All configurations](2026-12-17-experiment-tables-qwen35-0p8b-competing-tools-v1/index.md)
