# Bonsai 64-token draft-counter capacity stops

The four matched profiles loaded their CPU target. Three dispatched the
original **352-token** question before their Jobs hit a capacity stop.
They ended before visible output or terminal draft counters. The
three-proposal arm crossed the commit floor during startup and never
passed the collector's owned-listener check. No request was sent in that
arm. Each Job and process closed and each event inventory matched.
[Exact native records](2026-12-15-bonsai-draft-counter-cap64-capacity-stops.json)

| Draft mode | Prompt | Stop floor | Minimum free physical RAM | Minimum available commit |
|---|---|---|---:|---:|
| plain | sent | Physical RAM | 2.120 GiB | 8.256 GiB |
| loaded blocked | sent | Available commit | 3.273 GiB | 7.992 GiB |
| one proposal | sent | Available commit | 3.574 GiB | 7.993 GiB |
| three proposals | withheld | Available commit | 4.647 GiB | 7.641 GiB |

The output ceiling was 64 in every arm. Lowering the output ceiling left
the original prefill unchanged, and the recorded stops occurred before
that ceiling could affect generation. The counter fields remain
unmeasured. A separate short sequence prompt isolates decoder counters
from the longer coding prefill. Keep its throughput results separate
from the coding benchmark.
[Larger-output coding controls](2026-12-15-bonsai-mtp-weighted-commit-stops.md)
