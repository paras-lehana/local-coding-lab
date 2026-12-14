# LFM3 Q4 invoice delivery and shared helper behavior

Three complete LFM3 1.7B Q4_K_M responses delivered raw JSON with the
two requested Python files. Each used the same invoice prompt, seed 73,
thinking off, an 8K CPU context and a 3,072-token output cap. The two
greedy runs produced identical module bytes. The publisher sampler
used temperature 0.1, top-k 50 and repeat penalty 1.1. This comparison
contains one publisher-sampler response. [Native response hashes and
isolated verdicts](2026-12-14-lfm3-q4-complete-invoice-helper-wasi.json)

| Archived deployment | Frozen checks | Correct totals | Exact helper call | Joint pass |
|---|---:|---:|---:|---:|
| Original greedy | 9/15 | 0/5 | 1/5 | 0/5 |
| Publisher sampler | 8/15 | 0/5 | 0/5 | 0/5 |
| Greedy with 1 GiB resident ceiling | 9/15 | 0/5 | 1/5 | 0/5 |

Both greedy replies used the imported money helper inside per-line work.
They raised `NameError` on `Decimal` in all five held-out cases. The
publisher-sampler reply raised `AttributeError` by calling `.get()` on
a string and reached the helper zero times. All three preserved the
line-item inputs in all five cases. One exact helper argument in the
greedy solution still ended in an exception. The joint grade requires
successful exact cents, unchanged inputs and one call to the actual
helper with the exact taxed subtotal.

The frozen suite reproduced the three original grades. The held-out
checks reused the existing sub-cent, signed cancellation, tax, negative
tie and large-integer cases. The authored reference passed all five.
The control that computed cents without delegation also returned all
five correct totals and scored zero on the helper requirement. The two
WASI guests completed in **1.485 s** and **0.625 s** with a maximum
sampled working set of **110.81 MiB**. Both used the previously verified
precompiled CPython module with no mounted host directories, inherited
environment or network. Only the archived answers were graded.
[Shared helper fixture](2026-12-14-invoice-helper-behavior-wasi.md)
· [WASI runtime qualification](2026-12-14-wasmtime-python-aot-qualification.md)
· [Canonical table adoption](2026-12-14-lfm3-q4-complete-invoice-matrix-adoption.json)

Keep raw file-map delivery as its own measure. Require the arithmetic
and delegation checks before treating an invoice edit as usable. The
queued LFM3 comparison still tests whether a source-only instruction,
a larger output cap, or their combination improves inventory and
worker-pool responses. [Native comparison](2026-12-14-lfm3-inventory-worker-native-registration.md)
