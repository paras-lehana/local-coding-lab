# LFM3 QAD invoice drafts in the output-limited stream

Two complete implementations inside the original QAD-Q4_0 invoice reply
each passed **15/15** behavioral checks. Both computed the final rounding
inside invoice.py and omitted the required call to the shared money.py
helper. The deployed reply spent all **3,072 output tokens** and ended at
**257.875 s** with a length cutoff. Its original final remains unscored.
[Exact source hashes, request and guest receipts](2026-12-14-lfm3-invoice-draft-wasi-comparison.json)

| Candidate as received | Exact boundary | Frozen behavior | Shared helper called |
|---|---:|---:|---|
| QAD initial JSON map | Malformed near character 1,410 | Ungraded | Ungraded |
| QAD adjacent, named Python fences | 139.093 s | 15/15 | No |
| QAD later JSON map, embedded in prose | 186.297 s | 15/15 | No |
| QAD last attempted JSON map | Unclosed at output limit | Ungraded | Ungraded |
| Base Q6_K, generic and typed maps | Both native replies finished with identical visible bytes | 10/15 | Yes |
| Authored control | Complete reference | 15/15 | Yes |

The fenced pair and the nested map each contained both files. The grader
received those exact file bodies. The two fenced bodies were serialized into
the grader's map input without editing either source. The original suite and
evaluator ran in WASI CPython 3.12 with no mounted directories or network.
The two QAD drafts use substantially the same implementation. They are
revisions within one request. The base Q6 control reproduced its prior score,
including four invoice checks returning None and the missed Boolean quantity.
The source review separately checked helper call sites inside invoice_total.
[Original QAD wire](2026-12-12-lfm3-qad-matched-three-coding-closeout.json)
? [Prior Q6 grade](2026-12-12-lfm3-shared-invoice-format-isolated.json)
? [Updated matrix](2026-12-14-lfm3-invoice-draft-matrix-adoption.json)

Run the QAD follow-up after the already registered awake and linked-file
cases. Compare the unconstrained replay, generic JSON and typed two-file
schema under the original 245-token input, seed 73, thinking off, 3,072
generated-token budget and 1,200-second firm deadline. Hold the CPU 8K slot,
f16 KV and 1 GiB working-set ceiling fixed. Require a native stop, exactly
two files, all 15 behavior checks and the explicit helper-use check.
Keep the frozen invoice inputs separate from any next instruction variant.
A typed schema can restrict the output shape. It supplies no check of the
Python call graph. A dedicated observer now waits behind the earlier
awake and linked-file runs. It verified the three request packets and
sent zero new model requests at registration.
[Live queue registration](2026-12-14-lfm3-qad-invoice-format-registration.json)
