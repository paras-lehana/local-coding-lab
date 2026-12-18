# Which CSV mistakes survived chunking?

**The strongest selected answer for these CSV checks came from
Gemma 4 12B QAT.** It passed 118 of 120 controlled inputs and 145
of 150 follow-up inputs in all three layouts. It also kept a complete
character list as the input grew. Its five misses in the second group
were all the same defect, a final standalone quoted empty field
without a newline.

**Qwen4 high/512 still leads the [instruction-heavy shortlist](2026-12-18-rtx3080-decision.md).**
I would test any parser it produces against real Windows line endings
before using it. This particular answer joined two records together.
The same bug occurred with plain ASCII and with Hindi and emoji.

[Both matrices and guest receipts](2026-12-18-csv-factorial.json) ·
[Selection record](2026-12-18-csv-factorial-adoption.json) ·
[Configuration table](2026-12-18-experiment-tables-csv-factorial-v1/index.md) ·
[Original scores and provenance](2026-12-18-csv-retention.md)

## Five small failures to keep as regression tests

The inputs and outputs below use JSON notation. Inside a string,
`\r\n` means a carriage return and a line feed. Each example used
one complete chunk. The same failures recurred with single characters
and empty chunks between them.

| Recorded answer | Input | Required rows | Returned rows |
|---|---|---|---|
| Qwen4 Q4 high/512 | `"x\r\nz"` | `[["x"],["z"]]` | `[["xz"]]` |
| Qwen4 Q4 high/512 | `"z\n"` | `[["z"]]` | `[["z"],[""]]` |
| Gemma 4 26B QAT | `"x\nz"` | `[["x"],["z"]]` | `[["x"]]` |
| Qwen3.6 Q4 | `"\"z,y\","` | `[["z,y",""]]` | `[["z","y",""]]` |
| Gemma 4 12B QAT | `"\"\""` | `[[""]]` | `[]` |

## Why four previous scores tied

The [earlier 18/24 tie](2026-12-18-csv-retention.md) included a
mixed input with Hindi, coffee and palette symbols, an embedded CRLF,
a CRLF between rows and a trailing delimiter. The first new matrix
crossed all six switches, giving 64 inputs and 32 matched pairs per
switch. A pass requires exact rows for **all three** layouts. The
remaining controls cover blank records, final quoted fields and
literal newlines, including composed and decomposed accents.

| Answer | Mixed /64 | Blank controls /8 | Quoted endings /32 | Literal breaks /16 | Change that flipped the mixed result |
|---|---:|---:|---:|---:|---|
| Gemma 4 12B | 64 | 8 | 30 | 16 | Passed every pair |
| Qwen3.6 Q4 | 32 | 8 | 24 | 8 | Adding CRLF inside quotes broke all 32 pairs |
| Gemma 4 26B | 32 | 4 | 16 | 16 | Changing the row separator from LF to CRLF fixed all 32 pairs |
| Qwen4 Q4 | 32 | 0 | 16 | 0 | Changing that same separator to CRLF broke all 32 pairs |
| Qwen3.6 IQ3_S | 0 | 8 | 28 | 0 | Failed both sides of every mixed pair |

For all 16 selected programs, **no matched all-layout verdict changed
when switching only Hindi, either symbol or the trailing delimiter**
in these 64 inputs. A program that always fails cannot establish
language support. These probes test preservation of characters,
not Hindi fluency. The second table below confirms that a delimiter
can matter in a different context.

## What changing the last newline exposed

After inspecting the first results and the five programs, we fixed a
second matrix with 150 inputs. Each cell below represents ten variations
of the last row, five fields with and without a trailing comma. Each
triple counts passes with **no final newline / LF / CRLF**. The previous
row contained the same letter either plain or quoted.

| Answer | No previous row | Plain + LF | Plain + CRLF | Quoted + LF | Quoted + CRLF |
|---|---|---|---|---|---|
| Gemma 4 12B | 9/10/10 | 9/10/10 | 9/10/10 | 9/10/10 | 9/10/10 |
| Qwen3.6 Q4 | 8/8/8 | 8/8/8 | 8/8/8 | 8/8/8 | 8/8/8 |
| Gemma 4 26B | 10/10/10 | 0/0/0 | 10/10/10 | 10/10/10 | 10/10/10 |
| Qwen4 Q4 | 10/0/10 | 10/0/10 | 0/0/0 | 10/0/10 | 0/0/0 |
| Qwen3.6 IQ3_S | 5/5/6 | 5/5/6 | 5/5/6 | 0/0/0 | 5/5/6 |

* **Qwen4** consumed the LF after a pending CR without closing the
  current row. An LF on its own closed a row but left the record
  marked open, so a final LF added another row. Checking only the
  last newline would miss the first defect.
* **Gemma 26B** left old field content and parser state after LF
  in an unquoted field. All 30 continuations after an unquoted LF
  failed. Quoting the preceding field or using CRLF recovered 30/30
  in each control. The earlier blank-line miss also occurred without
  a blank line.
* **Qwen3.6 Q4** split a comma inside a quoted field. Its 30 misses
  all involved that comma, both with and without a trailing delimiter.
  In a separate mixed example it reduced embedded CRLF to LF.
* **Qwen3.6 IQ3_S** consumed a character after a closing quote and
  failed to process the separator again. The two Qwen3.6 runs also
  differed in cache and reasoning settings, preventing a causal
  quantization comparison.
* **Gemma 12B** lost the empty field when it was the entire final
  record with no terminator. A trailing comma in that case retained
  both empty fields. The original fourth-block selection is unchanged.

## All 16 responses

Each pair shows inputs passing every layout, then individual layout
passes. A layout is one call with a new single-use iterator. The two
sets share two inputs, so these are 268 distinct strings. Both sets
are diagnostics designed after source review. They do not replace the
original 120 frozen checks. These numbers measure one submitted program
per recorded setting and do not establish a global coding rank.

| Recorded setting | First /120 · calls /360 | Ending /150 · calls /450 | Exact large outputs /2 |
|---|---:|---:|---:|
| Gemma 4 12B QAT, block 4 | 118 · 354 | 145 · 435 | 2 |
| Qwen3.6 35B UD-Q4_K_M | 72 · 216 | 120 · 360 | 2 |
| Gemma 4 26B A4B QAT | 68 · 204 | 120 · 360 | 2 |
| Qwen4 35B Q4_K_M high/512 | 48 · 144 | 60 · 180 | 1 |
| Qwen3.6 35B UD-IQ3_S | 36 · 108 | 64 · 192 | 2 |
| Qwen3.5 2B Q6 | 4 · 12 | 12 · 72 | 0 |
| Qwen2.5-Coder 14B Q4 | 0 · 50 | 6 · 81 | 1 |
| Gemma 3 4B QAT Q4_0 | 0 · 4 | 4 · 20 | 0 |
| Qwen2.5-Coder 7B Q4 | 0 · 0 | 3 · 11 | 0 |
| Qwen3 4B Instruct 2507 Q6 | 0 · 0 | 3 · 9 | 0 |
| Qwen3 1.7B Q6 cap512 | 0 · 0 | 1 · 3 | 0 |
| Qwen3 1.7B Q6 off | 0 · 0 | 0 · 0 | 0 |
| Phi-4-mini Q6 | 0 · 5 | 0 · 9 | 0 |
| LFM2.5 1.2B Q6 | 0 · 0 | 0 · 0 | 0 |
| Dhir 2B Q4 publisher no-repack | 0 · 0 | 0 · 0 | 0 |
| Dhir 2B Q4 stock repack | 0 · 0 | 0 · 0 | 0 |

Gemma 12B's first block tied its selected fourth block. Blocks two
and three returned no result for the sample witnesses and passed
zero checks in both sets. They remain part of one response. The two
Flint cutoffs and incomplete 24B capture from the earlier review still
have no code to score.

## How much of the input remained visible?

The two streams had 512 chunks of 16 characters each. One contained
512 separate records, the other a single long quoted field. We looked
for an exact copy of all input supplied so far in the parser's own
local variables at 256, 2,048 and 8,192 characters and at return.
A prefix can be necessary for a long field. Finding it after hundreds
of complete records is a stronger warning about extra storage.

* All four Gemma 12B blocks held the full character list at every
  observation on **both** inputs. The selected fourth returned the
  correct rows in both cases. The original prompt forbade joining the
  whole input into one string. A character list is recorded separately.
* Both Qwen3 1.7B programs held the prefix only for the long field
  at the first two observations. The off setting held chunks and
  cap512 held characters. Both outputs were wrong on both shapes.
* Ten other selected programs completed both probes without a detected
  exact flat prefix. Qwen4 passed the one long field and failed
  the 512 rows. Qwen2.5-Coder 14B did the reverse.
* The three LFM and Dhir entries raised TypeError before consuming a
  chunk. Their copy measurement remains untried. Their output failures
  remain recorded.
* A control that joined the whole stream showed a full string only at
  return. The three incrementally buffering controls showed each
  representation at every checkpoint. The streaming reference had
  none. The probe cannot see all temporary, nested or native buffers.
  It measures neither process RAM nor a model's KV cache.

## Verification and limits

The study used the [first matrix and probes](../benchmarks/checks/csv_factorial.py)
and [follow-up](../benchmarks/checks/csv_boundaries.py) in 60 sequential,
isolated CPython WASI guests. Nineteen original code blocks received
15,390 layout checks and 38 larger inputs. Three additional guests
checked calibration and controls. The reference passed 360/360 and
450/450. The deliberately broken parser that treated chunks as
independent files passed 120 and 152 calls. All guests exited cleanly.
Maximum sampled host working set was 296.3 MiB and available RAM stayed
at or above 9.47 GiB in samples. Each guest had 128 MiB linear memory,
bounded fuel and an eight-second guest limit, with host mounts, network
and inherited environment unavailable.

Run `python -m scripts.verify_csv_factorial` at the repository root.
It verifies the archived source mapping, all 60 guest output digests,
scores, selected settings and cells in the 58-page export. No raw reply
is needed for this verification. Re-executing a submission requires the
private screened source and isolated runtime. No inference ran, no
implementation was repaired and no new live editor pass is claimed.
