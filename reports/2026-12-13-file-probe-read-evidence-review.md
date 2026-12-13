# File-probe read evidence and final-answer budgets

The file-workflow verifier accepted some ambiguous call records or
responses separated from their calls by another user turn. A bad
pairing could advance the output budget before the benchmark had
verified delivery of every source. The archived-route checker could
also credit a stale response.

| Control | Previous behavior | Hardened verifier |
|---|---|---|
| Two JSON path keys in one call | Activated the 2,048-token output allowance | Keeps the 1,024-token baseline |
| Empty call and response IDs | Activated the 2,048-token output allowance | Keeps the 1,024-token baseline |
| Unbound response followed by a second response with the same ID | Activated the 2,048-token output allowance | Keeps the 1,024-token baseline |
| Tool response after a new user turn | Credited the earlier read | Withholds that delivery credit |
| Later exact successful read with a fresh ID | Separate legitimate read | Activates the budget when the complete file set is verified |

The shared verifier requires a unique, nonblank ID, one exact allowed
path, a strictly parsed argument object and a matching response in the
same tool turn. The final-budget check still compares the exact body.
The archive and collector still distinguish an actual local read, an
acknowledged request and a terminal response, with strict response
parsing.

Replay reproduced **all seven** original archived routes, their seven
collector summaries, and every budget-gate input across **26
requests**. It ran from the original request and stream hashes,
without new generation or changes to the published measurements.
[Prior route evidence](2026-12-13-file-probe-archived-route-order.json)

The fix is on the [review branch](https://github.com/paras-lehana/local-coding-lab/tree/experiment/file-probe-read-evidence-20261213).
The active LFM3 budget observer binds the original controller hash.
Adopt the corrected code when registering a fresh exact scope after
that observer's terminal receipt.
