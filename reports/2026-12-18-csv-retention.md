# CSV coding across 16 recorded responses

[The single-feature follow-up](2026-12-18-csv-factorial.md) resolves
the earlier tie. Qwen4 combined rows across CRLF. The selected
Gemma 12B program retained a growing character list in two larger
inputs. The original results below remain unchanged.

**Gemma 4 12B QAT produced the strongest selected output on the
older correctness tests.** Its reviewed fourth block passed all 120
original checks, all 32 additional partitions and all eight long
input checks. It also retained every input character in a list and
lost a quoted empty field at the end of a record without a newline.

For an importer that processes large exports, **Gemma 4 26B A4B
QAT is worth a second look**. It passed all 32 additional partitions
and six long cases. We did not observe an exact full-input copy in
the sampled frame. It still mishandled blank records and some quoted
endings. I would keep independent validation for either implementation.
Neither answered the broader project-instruction question in this test.

[Evidence and guest receipts](2026-12-18-csv-retention.json) ·
[New checks](../benchmarks/checks/csv_retention.py) ·
[Ledger selection](2026-12-18-csv-retention-adoption.json) ·
[Configuration table](2026-12-18-experiment-tables-csv-retention-v1/index.md)

## What passed

Each row represents one recorded answer to the identical CSV prompt.
The scores cover different inputs. Do not add them into one percentage.
The four early responses ran under different output limits, runtime
settings and deadlines. The Gemma runs belong to the extended cohort.
The last column counts new inputs that passed all three chunk layouts.

| Model and original condition | Original /120 | Partition /32 | Long /8 | New /24 | All layouts /8 |
|---|---:|---:|---:|---:|---:|
| [Gemma 4 12B QAT, fourth block](2026-11-10-gemma12-complete-off72.json) | 120 | 32 | 8 | 18 | 6 |
| [Gemma 4 26B A4B QAT](2026-10-26-gemma-resident6-coding.json) | 104 | 32 | 6 | 18 | 6 |
| Qwen4 35B Q4, high/512 | 75 | 12 | 2 | 18 | 6 |
| [Qwen3.6 35B UD-Q4_K_M](2026-10-24-qwen-q4-native-coding.json) | 69 | 16 | 2 | 18 | 6 |
| [Qwen3.6 35B UD-IQ3_S](2026-10-24-qwen-iq3s-cached-coding.json) | 46 | 12 | 2 | 9 | 3 |
| Qwen2.5-Coder 14B Q4 | 44 | 1 | 0 | 3 | 0 |
| Qwen2.5-Coder 7B Q4 | 17 | 0 | 0 | 0 | 0 |
| Phi-4-mini Q6 | 16 | 0 | 0 | 2 | 0 |
| Qwen3.5 2B Q6 | 6 | 0 | 0 | 0 | 0 |
| Qwen3 1.7B Q6 off | 4 | 0 | 0 | 0 | 0 |
| Qwen3 1.7B Q6 cap512 | 4 | 0 | 0 | 0 | 0 |
| Qwen3 4B Instruct 2507 Q6 | 4 | 0 | 0 | 0 | 0 |
| Gemma 3 4B QAT Q4_0 | 4 | 0 | 0 | 0 | 0 |
| LFM2.5 1.2B Q6 | 0 | 0 | 0 | 0 | 0 |
| Dhir 2B Q4 no repack | 0 | 0 | 0 | 0 | 0 |
| Dhir 2B Q4 stock repack | 0 | 0 | 0 | 0 | 0 |

The first two Qwen3.6 runs were collected on the same date with
different reasoning and cache settings. IQ3_S finished in 127.8 s
and Q4_K_M in 911.6 s. These two single responses cannot isolate
the contribution of quantization. Qwen4 leads both on the original
suite but trails Qwen3.6 Q4 on the 32 additional partitions.

## Why four solutions tied at 18/24

Every new case used the whole string, one character at a time and
one character at a time with empty chunks in between. A score of 18
here means two entire inputs failed under all layouts. The failing
inputs were different.

| Selected program | Two inputs that failed under every layout |
|---|---|
| Gemma 4 12B | A lone quoted empty field and the same field after a newline, both at EOF |
| Gemma 4 26B | A quoted empty field after a newline and the escaped-quote final record |
| Qwen4 35B | A blank CRLF record and the mixed Hindi/emoji input with embedded CRLF and a trailing delimiter |
| Qwen3.6 Q4 | A trailing comma after a quoted field and the same mixed input |

A mixed input can reveal an error without identifying its cause.
These results do not establish a Hindi or emoji defect. Add the
smallest single-feature controls before diagnosing the mixed case.
The new set intentionally includes known weaknesses. It is a
post-review diagnostic and carries no blind-test claim.

## Four drafts inside one Gemma 12B response

| Block | Original /120 | Partition /32 | Long /8 | New /24 | Character copy |
|---|---:|---:|---:|---:|---|
| 1 | 120 | 32 | 8 | 18 | Yes |
| 2 | 4 | 0 | 0 | 0 | Yes |
| 3 | 4 | 0 | 0 | 0 | Yes |
| 4, historical review choice | 120 | 32 | 8 | 18 | Yes |

The first block defines the entry point twice. The test executed
the block unchanged and Python used the last definition. The fourth
matches the earlier separately saved review. Only that block was
selected into the configuration table. All four count as one response.
The request asked for source only, so the multiple fences remain a
delivery defect. The original 12B report recorded the 120/120 grade
and timing without pinning the complete response digest. We bound
the retained original, the prior reviewed copy and their matching
fourth block in the new study. The older Qwen3.6 and Gemma 26B
reports already pinned their response files. Only the earlier
Qwen3.6 Q4 report pinned its request file too.

## Why a correct result can still cost memory

The previous trace checked for one full string. The new one also
checks for the exact character sequence or the full list of supplied
chunks in the entry frame at return. The three deliberately buffering
controls each passed all 24 output checks and the probe identified
each representation. The incremental reference passed 24/24 with
none observed. Parsing each chunk separately passed 8/24.

All four Gemma 12B blocks kept a complete character list for the
44-character sample. The code extends the list as chunks arrive
and then parses it. The original restriction specifically prohibited
joining the whole stream into one string. We record the character
list as an additional resource concern and retain the original grade.
A negative probe only describes this frame at return on this input.
It cannot rule out a temporary buffer. LFM2.5 1.2B and both Dhir
entries raised TypeError on the sample.

## Evidence boundaries

* The [previous twelve deployments](2026-12-14-archived-csv-long-streams-wasi.md)
  reproduced every original and 32-case total. Their long scores
  carry forward from the pinned receipts. Seven earlier blocks
  received the same long cases in new guests. All 19 programs also
  received the additional 24 checks and the retention probe.
* Two earlier Flint CSV requests stopped at the output limit with
  no code. An LFM2.5 24B capture had the same ending and no adjacent
  request file to verify. The three are listed separately without
  grades. No model was invoked, and no generated code was repaired.
* All 27 guests used the pinned CPython 3.12 WASI environment with
  no host mount, inherited environment or network. Each had 128 MiB
  linear memory, bounded fuel and an eight-second guest limit. All
  exited successfully. The maximum sampled host working set was
  296.2 MiB and the minimum observed available RAM was 9.56 GiB.
* Run `python -m scripts.verify_csv_retention` to verify the public
  seal, earlier evidence, scores, 16 newly graded records and the
  four new cells across 2,419 configurations. The verifier reads
  public evidence only. Private response bytes stay on the workstation.
