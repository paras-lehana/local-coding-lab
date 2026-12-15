# Capture Bonsai draft counters before a request ends

The pinned Prism server supports `"timings_per_token": true` on streaming
chat requests. It emits cumulative attempted and accepted draft-token
counts in the streaming timing object when speculation is enabled.
This can capture a useful last sample even when the coding request
reaches its deadline or a resource guard closes it.
[Request schema](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/tools/server/server-schema.cpp#L22)
[Timings on partial replies](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/tools/server/server-context.cpp#L2399)
[Draft counter encoding](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/tools/server/server-common.cpp#L156)

| Previously dispatched profile | Archived SSE chat events | Terminal choice | Draft counters |
|---|---:|---|---|
| Plain | 345 | Absent | Unavailable |
| External head, proposals blocked | 379 | Absent | Unavailable |
| One proposal | 367 | Absent | Unavailable |
| Three proposals | 180 | Absent | Unavailable |

The 1,271 saved events had no timing object. All four archived
requests used the same 352-token coding prompt. The new request body
adds the timing flag and preserves every earlier field. The prepared
body and old body have separate SHA-256 pins. All four original
Windows Jobs were verified closed. These results supply no new draft
acceptance or code score.
[Verified activity and payload pins](2026-12-16-bonsai-stream-draft-telemetry.json)
[Original weighted results](2026-12-15-bonsai-mtp-weighted-commit-stops.md)

The reviewer preserves the latest cumulative snapshot, any terminal
snapshot, and the finish reason separately. Explicit zero counts show
that a loaded head made no proposals in the observed interval. The
reviewer reports the latest value of each cumulative counter.
Malformed, decreasing or mixed-stream counters fail review. The
five controls cover missing data, zero, repeated snapshots, terminal
usage chunks and invalid evidence.
[Reviewer](../scripts/review_draft_stream.py) ? [Tests](../tests/test_review_draft_stream.py)

```powershell
python -B scripts/review_draft_stream.py path/to/request.events.jsonl
```

Use the same telemetry option in the plain, blocked, one-proposal and
three-proposal arms. Capture each event with its elapsed time. Compare
last available counters at a common generated-token position when possible,
and use terminal counters for completed requests. The timing payload
adds response bytes and can add transport overhead, so compare measured
latency across profiles using the same option. The normal readiness,
owned-listener, memory, event and request deadlines still apply. No
weighted request with the added timing option has run yet.
[Prism chat stream serialization](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/tools/server/server-task.cpp#L1114)
