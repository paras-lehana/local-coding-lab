# Archived invoice totals and shared helper reuse

[Six additional settings](2026-12-18-archived-invoices-and-stock.md)
add four joint 5/5 results. The original comparison below reports
its own earlier cohort.

**Qwen2.5-Coder 14B Q4 CPU** was the only archived implementation to
pass all five cases jointly for exact cents, unchanged inputs and a
single call to the imported helper with the exact taxed subtotal. Its
original reply was fenced and accepted a Boolean quantity, so the prior
**14/15** result and raw delivery failure stand.

Both LFM3 QAD draft pairs returned exact cents in **5/5** cases and
called the shared helper in **0/5**. Base LFM3 Q6 returned a complete
map under both the generic and typed JSON constraints. Its unchanged
code returned the right totals in **0/5** and still called the helper
inside per-line processing. A complete file map can carry an incorrect
implementation. [Exact behavior and code digests](2026-12-14-invoice-helper-behavior-wasi.json)
? [Static call-site audit](2026-12-14-invoice-helper-source-audit.json)

| Archived deployment | Earlier behavior | Raw file map | Exact cents | Exact helper call | All conditions | Supplemental disposition |
|---|---:|---|---:|---:|---:|---|
| Dhir 2B Q4 no repack | 7/15 | No | 0/5 | 1/5 | 0/5 | Evaluated |
| Dhir 2B Q4 stock repack | 7/15 | No | 0/5 | 1/5 | 0/5 | Evaluated |
| Qwen2.5-Coder 7B Q4 GPU5 | 3/15 | No | 0/5 | 1/5 | 0/5 | Evaluated |
| Qwen3 1.7B Q6 GPU16K off | 0/15 | Yes | 0/5 | 0/5 | 0/5 | Evaluated |
| Qwen3 4B Instruct 2507 Q6 | 5/15 | Yes | 1/5 | 0/5 | 0/5 | Evaluated |
| Qwen3.5 4B Q6 CPU4K | Ungraded | No | Ungraded | Ungraded | Ungraded | No usable file map |
| Qwen3.5 4B Q6 GPU33 | 7/15 | Yes | 1/5 | 5/5 | 1/5 | Evaluated |
| Qwen2.5-Coder 14B Q4 CPU | 14/15 | No | 5/5 | 5/5 | 5/5 | Evaluated |
| Qwen4 35B Q4 experts4 high/512 | Ungraded | Yes | Ungraded | Ungraded | Ungraded | Failed source screen or load |
| LFM2.5 1.2B Q6 CPU | Ungraded | No | Ungraded | Ungraded | Ungraded | No usable file map |
| Gemma 3 4B QAT Q4_0 GPU35 | 8/15 | No | 0/5 | 1/5 | 0/5 | Evaluated |
| Qwen3 8B Q4 GPU37 | 7/15 | Yes | 1/5 | 5/5 | 1/5 | Evaluated |
| Phi-4-mini Q6 CPU | Ungraded | No | Ungraded | Ungraded | Ungraded | Failed source screen or load |
| Qwen3 14B IQ3_XXS CPU | 11/15 | Yes | 4/5 | 5/5 | 4/5 | Evaluated |
| LFM3 QAD named-fence draft | 15/15 | No | 5/5 | 0/5 | 0/5 | Evaluated |
| LFM3 QAD embedded-map draft | 15/15 | No | 5/5 | 0/5 | 0/5 | Evaluated |
| LFM3 Q6 paired constraints | 10/15 | Yes | 0/5 | 1/5 | 0/5 | Evaluated |

Five small cases covered sub-cent lines, signed cancellation, tax
crossing a rounding boundary, a negative half-cent tie and a cent
value whose dollar amount is too large for binary floating point to resolve the half cent. The guest loaded
the unchanged money.py and invoice.py using the frozen evaluator's
namespace checks. A wrapper recorded calls to the actual imported
money helper and delegated to the original implementation. This
preserved the source files and distinguished the correct totals from
the required interface. Two authored controls returned the right cents
on all five cases. The control that bypassed the helper passed zero
of the call checks.

The static audit found six entries whose helper call was syntactically
inside iteration, five with calls outside iteration only and three
parsed entries with no direct imported-helper call in invoice_total.
The remaining entries had two invalid file maps and one Python syntax
error. A call site alone gives no evidence about the value returned.
For example, Qwen3.5 4B Q6 GPU33 and Qwen3 8B Q4 GPU37 delegated the
right subtotal on **5/5** but returned correct cents in **1/5**. Their
money modules respectively rounded dollars to whole numbers and
truncated fractional cents. Qwen3 14B IQ3_XXS delegated correctly on
all five and failed the negative half-cent case using half-even rounding.

The strict evaluator screened Qwen4 high/512. With the previously
reviewed allowance for type(value).__name__ and type(qty).__name__,
the unchanged Qwen4 reply passed **1/5** held-out totals and **5/5**
exact helper calls. Its helper multiplied dollars by 100, rounded the
result to a hundredth of a cent, then truncated the fractional cent.
The cancellation input was the only matching total. The original
strict screen and earlier scoped **8/15** grade retain their own
receipts. [Scoped Qwen4 behavior](2026-12-14-qwen4-invoice-scoped-helper-wasi.json)

Fourteen exact module pairs were sent to mount-free WASI CPython 3.12.
The run verified namespace loading and preserved the original disposition
of each reply. The two QAD rows are revisions inside an incomplete
stream. Their earlier column is draft behavior and carries no native
final credit. The two Q6 constraints shared identical answer bytes and
one grade. No new model requests were sent.
[Original invoice archive](2026-12-13-archived-python-inventory-and-invoice.md)
? [Qwen4 scoped original grade](2026-12-06-qwen4-35b-q4-experts4-multi_file3072-reasoning512-type-name-diagnostic.json)
? [Canonical matrix adoption](2026-12-14-invoice-helper-matrix-adoption.json)
