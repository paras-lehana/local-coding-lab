# Bonsai short draft-counter closeout

The four compact CPU layouts were prepared with the same short integer
sequence and a **32-token** output cap. Three owned Jobs started and
closed on the **8 GiB available-commit** guard before a request. The
one-proposal layout failed admission after review and did not create a
Job. There were zero dispatched requests and zero measured draft
acceptance counters in this shorter diagnostic.
[Native receipts and resource evidence](2026-12-15-bonsai-short-draft-counter-closeout.json)

| Layout | Observed disposition | Requests |
|---|---|---:|
| plain | Closed on commit at 7.620 GiB | 0 |
| loaded-blocked | Closed on commit at 7.845 GiB | 0 |
| one-proposal | Admission failed after review | 0 |
| three-proposals | Closed on commit at 7.811 GiB | 0 |

The blocked-head server briefly opened its local listener. Its ownership
or module check failed during the commit stop before it could send the
prompt. Every started Job closed empty with matching before-and-after
event inventories. These rows describe startup and admission. The
original event-reconciliation run remains the coding comparison.
[64-token original-prompt controls](2026-12-15-bonsai-draft-counter-cap64-capacity-stops.md)
