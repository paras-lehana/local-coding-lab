# Supplemental streaming CSV diagnostics

The original 120-check CSV suite tests each input as one chunk, character
chunks, empty prefix and suffix padding, and every two-chunk split. The
new version adds **32 isolated checks** for eight inputs, with several
uneven boundaries and empty chunks inside the stream. Its cases combine
CRLF, blank records, quoted newlines, doubled quotes, Unicode and trailing
empty fields. Every case still checks the original iterable and output
contract.
[Frozen inputs and expected rows](../benchmarks/checks/csv-chunks-v2/cases.json)

| Authored control | Passed | What it verifies |
|---|---:|---|
| Standard-library reference | 32/32 | Every partition has the same expected rows. |
| Treat each chunk as its own CSV document | 8/32 | Only the single-chunk checks pass. |
| Call `len()` on the input iterator | 0/32 | The runner enforces the promised iterable contract. |

The original model-facing prompt stays byte-identical. The additional
checks are post-review diagnostics for archived replies. For future
responses, the test data and grading procedure are fixed before
generation. Historical scores retain their original 120-check rubric.

I hash-verified and staged **12 unchanged archived sources** for isolated
grading. Three output-limited replies remain unscored. Windows showed
**1.59 GiB available RAM** at staging. The earlier isolated WSL route
required **4.5 GiB**, and the Ubuntu guest was stopped. The source receipts
are ready for the next isolated grading window.
[Fixture, source and admission receipt](2026-12-13-csv-v2-diagnostic-registration.json)

The [isolated grading observer](2026-12-13-csv-v2-isolated-queue-registration.md)
now carries this exact staging receipt into the serial queue.
