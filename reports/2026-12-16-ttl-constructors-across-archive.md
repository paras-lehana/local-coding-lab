# Cache constructor checks across 15 deployments

**Qwen4 Q4 high/512 was the only archived deployment to reject a NaN
lifetime and Boolean capacity with the requested `ValueError`.** Its
unchanged cache implementation still expires values a tick early in two
earlier large-integer tests. Bonsai, Dory, Bolt 74B and Flint 1.1 rejected
the Boolean capacity, but their NaN entries remained readable after the
clock advanced to one million.
[Exact request and guest receipts](2026-12-16-ttl-constructors-across-archive.json) · [Clock boundary tests](2026-12-14-ttl-clock-boundaries.md)

| Archived deployment | Replies | NaN lifetime | Capacity `True` |
|---|---:|---|---|
| Qwen4 35B Q4 high/512 | 1 | Rejected | Rejected |
| Bonsai 2.5 PTQ1_0 | 1 | Retained value | Rejected |
| Dory 4B Q5 | 1 | Retained value | Rejected |
| Nemotron Bolt 74B | 1 | Retained value | Rejected |
| Flint 1.1 IQ2 | 2 | Retained value | Rejected |
| Qwen3.5 4B Q6 | 2 | Retained value | Accepted |
| Qwen3.5 9B Q4 | 3 | Retained value | Accepted |
| Qwen3 8B Q4 | 2 | Retained value | Accepted |
| Qwen3 8B Q6 | 1 | Accepted, value absent after elapsed time | Accepted |
| K2 MoVA IQ2 | 1 | Retained value | Accepted |

All **15** rejected the float capacity `2.0`, accepted the positive
fractional lifetime `0.5` and enforced its inclusive expiry. **14**
accepted NaN, **13** retained the associated value at the later clock
reading and **9** accepted Boolean capacity. These are supplemental
behavior checks for classes that had all passed 34/34 on the original suite.
The interpretation treats Boolean capacity as an input type error.

Exact repeated reply sources share one isolated verdict. The 13 distinct
implementations ran in separate WASI guests with no environment, mounts
or network. The authored reference passed all checks. The deliberately
permissive control accepted the invalid inputs and missed fractional
expiry. Each archived reply retained its original frozen score. This
comparison sent zero new model requests.
[Frozen archive and source selection](2026-12-13-archived-ttl-cache.md)
