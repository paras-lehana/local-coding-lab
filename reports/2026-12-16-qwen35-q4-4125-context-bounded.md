# Qwen3.5 0.8B Q4 at 4,125 occupied input tokens

Qwen3.5 returned **7/7 facts** on the cold, repeat, and changed-middle
turns. It copied values into the citation fields instead of naming file
paths, earning **0/6 citations** on all three. When the source was
omitted, it returned exact `UNKNOWN`. The middle edit applied the new
region and preserved the other six facts.

| Turn | Input tokens | Native cached tokens | First visible | Full reply | Facts | Citations |
|---|---:|---:|---:|---:|---:|---:|
| Cold | 4,125 | 0 | 27.50 s | 32.80 s | 7/7 | 0/6 |
| Exact repeat | 4,125 | 0 | 26.94 s | 32.70 s | 7/7 | 0/6 |
| Changed middle rule | 4,125 | 0 | 27.50 s | 33.27 s | 7/7 | 0/6 |
| Omitted source | 57 | 0 | 0.34 s | 0.37 s | Exact `UNKNOWN` | ? |

The cold and repeat final answers matched byte for byte. The server
processed all 4,125 tokens again on the repeat and edit even though
both requested cache reuse. The exact supplied-source render and token
IDs matched the calibration for all four native requests.

One 16,384-token CPU slot reserved **102.00 MiB** for q8_0 K/V and
**19.27 MiB** for recurrent state. The whole process peaked at
**0.728 GiB resident**. Host RAM reached **3.81 GiB available** and
available commit reached **4.37 GiB** during the job. These native
allocations and process snapshots do not isolate physical cache pages.
Model, GPU layers zero, CPU K/V, batch and microbatch 16, and zero
context checkpoints were fixed. The next matched arm adds four
checkpoints with 1,024-token minimum spacing.

This new admission retained a 1.25 GiB process and Job bound and used
four 120-second requests in a 580-second Job. The earlier observed
scope kept its original resource requirements and produced zero native
requests. A subsequent launcher rejected its deadline before native
startup. The accepted retry used the same model command and the
supported launcher budget. The accepted Job closed with unchanged
monitored Windows events and the weighted observer resumed.

[Native evidence](2026-12-16-qwen35-q4-4125-context-bounded-native.json)
? [Earlier admission closeout](2026-12-13-qwen35-q4-ws075-occupied4k-capacity-closeout.json)
? [Tables](2026-12-16-experiment-tables-qwen35-q4-4125-context-bounded-v1/index.md)
? [Adoption](2026-12-16-qwen35-q4-4125-context-bounded-adoption.json)
