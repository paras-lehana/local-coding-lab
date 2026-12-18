# Which answers got both stock and invoice code right?

**Recursive Flint UD-IQ3_XXS was the strongest fit for these two
tasks under the original deadline.** It produced raw Python for
stock and raw two-file JSON for invoices, passed all 25 original
checks and passed the additional stock and helper tests. It took
157 seconds for stock and 277 seconds for invoices. Its later
UD-Q3_K_XL run also passed but exceeded 20 minutes on both prompts.

**My recommendation for this workstation** is to keep the original
Flint as a correctness comparison for business logic. Keep Qwen4
first for [following project instructions](2026-12-18-rtx3080-decision.md).
Flint received the source code in these prompts. This did not test
finding the right files, saving an edit or updating the right project
after an instruction change.

[Checks and timings](2026-12-18-archived-invoices-and-stock.json) ·
[Selections](2026-12-18-archived-invoices-and-stock-adoption.json) ·
[Updated comparison](2026-12-18-experiment-tables-archived-invoices-v1/index.md) ·
[Public verifier](../scripts/verify_archived_invoices.py)

## Original answers, checked again

Six settings represent four model identities. All twelve archived
answers matched the frozen user messages, terminated normally
and reproduced their original scores in isolated guests. Times
are from the model requests. They exclude this later grading.
Raw means the complete requested Python or JSON arrived without
a Markdown fence. The original grader allows a code fence.

| Historical setting | Stock time | Invoice time | Raw stock / invoice | Stock /10 | Invoice /15 | Extra invoice /5 |
|---|---:|---:|---|---:|---:|---:|
| [Flint UD-IQ3_XXS](2026-10-23-flint-coding.json) | 156.9 s | 276.8 s | Yes / Yes | 10 | 15 | 5 |
| [Qwen3.6 UD-Q4_K_M](2026-10-24-qwen-q4-native-coding.json) | 317.8 s | 503.9 s | No / Yes | 10 | 15 | 5 |
| [Qwen3.6 UD-IQ3_S](2026-10-24-qwen-iq3s-cached-coding.json) | 138.7 s | 131.5 s | No / Yes | 10 | 7 | 1 |
| [Gemma 4 26B A4B QAT](2026-10-26-gemma-resident6-coding.json) | 380.5 s | 723.1 s | No / No | 10 | 15 | 5 |
| [Flint UD-Q3_K_XL](2026-11-10-flint-native72-completion.json) | 1,205.2 s | 1,537.7 s | Yes / Yes | 10 | 15 | 5 |
| [Gemma 4 12B QAT](2026-11-10-gemma12-complete-off72.json) | 32.4 s | 44.1 s | No / No | 10 | 4 | 0 |

The first three requests per task had a 1,200-second deadline.
The IQ3_S run remains diagnostic because its reasoning and cache
settings also changed. The last three had a 21,600-second allowance.
Gemma 26B finished inside 1,200 seconds in that extended setup.
Gemma 26B had a 32,768-token reply limit, the other five had 16,384.
These are single replies from different deployments. The observed
differences cannot isolate weight precision or a particular runtime.

## What separates correct invoices from credible-looking code?

The two modules have different responsibilities. One sums unrounded
line items and applies tax, the other converts the final amount to
integer cents using half-up rounding. The supplemental check records
the value sent to the imported conversion function as well as the
answer and whether the implementation changed any input.

| Invoice implementation | Rounding /7 | Totals and inputs /4 | Invalid quantities /4 | Exact helper call /5 | Correct cents /5 |
|---|---:|---:|---:|---:|---:|
| Both Flint runs, Qwen3.6 Q4 and Gemma 26B, each | 7 | 4 | 4 | 5 | 5 |
| Qwen3.6 IQ3_S | 2 | 1 | 4 | 5 | 1 |
| Gemma 12B | 0 | 1 | 3 | 5 | 0 |

All six called the shared helper exactly once with the correct
amount and left the inputs intact on all five supplemental cases.
The two weakest programs made their mistakes inside that helper.

* **Qwen3.6 IQ3_S** rounded dollars to whole units, omitting the
  multiplication by 100. The original case for 1.005 dollars
  returned 1 instead of 101 cents. Its only extra success was the
  cancellation example, where the correct result happened to be zero.
* **Gemma 12B** converted the amount to an integer before calling
  a Decimal method. Every supplemental case raised AttributeError.
  The implementation also missed the Boolean quantity rule. The
  same setting led the [CSV comparison](2026-12-18-csv-factorial.md).
* **Control** code that bypassed the helper still returned all five
  correct totals. Capturing helper calls caught the contract failure
  even when the amounts alone looked right.

The earlier [December helper cohort](2026-12-14-invoice-helper-behavior-wasi.md)
had one joint 5/5 among the tested original programs, Qwen2.5-Coder
14B. That implementation missed a Boolean and used a fenced map.
The earlier Qwen4 program tripped the original source screen.
Its [separate scoped replay](2026-12-14-qwen4-invoice-scoped-helper-wasi.json)
reached 5/5 exact delegations and only 1/5 correct cents. Its
conversion truncated fractional cents after rounding to hundredths
of a cent. Keep that different evaluator outside the frozen ranking.

## Stock after a rejected order

All six implementations passed 18/18 steps when stock carried forward
and 18/18 with the expected balance restored before each request.
They preserved the balance on all eight rejections per mode and kept
the request list unchanged. Together they added 216 stock calls.
The bad control that debited each line immediately passed 3/18 with
state carried forward and 11/18 with resets. Resetting between tests
can hide the cost of a partial debit.

The [December comparison](2026-12-14-inventory-transaction-holdout-wasi.md)
already had two complete passes, Qwen4 35B Q4 and Qwen2.5-Coder 14B
Q4. The six earlier settings extend that comparison. A perfect
stock function alone is weak evidence about cross-module correctness.

## Evidence boundaries

* The two original full prompts, the evaluator and suite digests and
  both supplemental input sets are pinned. Ten prior response
  digests and two prior request digests matched the old reports.
  For both Gemma 12B replies, the retained response content matched
  a separately saved review, plus the earlier timings and grades.
  Those two older reports of task outcomes lacked native digest
  pins for the replies. Newly recorded hashes identify what we used.
* Eight earlier CSV response paths were only a starting index for
  locating these files. The LFM2.5 24B archive lacked adjacent
  matching requests here. The separate Gemma 12B review was a copy,
  so neither contributed an extra request.
* All 14 isolated CPython WASI guests exited cleanly, including
  two control guests. Peak sampled host working set was 296.2 MiB.
  Available host RAM stayed above 9.72 GiB in the samples. Guest
  linear memory was capped at 128 MiB with bounded fuel and an
  eight-second guest timeout. No host mount, inherited environment
  or network was available.
* Run `python -m scripts.verify_archived_invoices` to check all
  output hashes, historical grade totals, input balances, helper
  call traces and 132 additions to the comparison table. The
  verifier compares every row with the previous export. Private
  answer text stays local. No new inference, editor session,
  quantization trial or hardware qualification is claimed.
