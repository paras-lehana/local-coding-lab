# LFM3 native source instruction and output limit comparison

The exact LFM3 Q4 inventory archive contains a draft that passed **46/46**
checks, while the worker-pool draft passed only **5/10** validation checks.
Both original responses hit their output ceiling. The follow-up asks
whether a concise source-only instruction, a larger output allotment,
or their combination leads to a complete and correct answer.

| Order | System instruction | Output cap | Task order |
|---:|---|---:|---|
| 1 | Original | 3,072 | Inventory, worker pool |
| 2 | Source-only | 3,072 | Worker pool, inventory |
| 3 | Original | 4,096 | Worker pool, inventory |
| 4 | Source-only | 4,096 | Inventory, worker pool |

Each arm uses the exact frozen user questions. All eight requests keep
seed **73**, temperature **0**, thinking off and prompt reuse disabled.
The profile is one **8,192-token** CPU slot with f16 K/V and a
**1.25 GiB** working-set ceiling. It requests **5.25 GiB** available
RAM, **12 GiB** commit headroom, **1,024 MiB** free VRAM for system
headroom and the **12.5 GiB** disk reserve. Each arm gets its own
owned native Job. The running RAM stop is **3 GiB**, and each
request has a **1,200-second** deadline.

Eight mocked requests verified the actual collector's task order and
exact transmitted payloads. Six negative controls rejected a changed
sampler, an oversized prompt and four insufficient resource readings.
Ten handoff controls
exercised clean Job closure, admission deferrals and failure cases.
The real observer and its batch predecessor were verified live.
The observer had zero children and had dispatched zero native requests
at registration.

Score native delivery first. A stopped reply must contain one source
file before it can receive a source-only pass. For inventory, grade
the frozen calls and both transaction modes. For the worker pool,
grade the frozen assertions and process-level rejection behavior in
the appropriate isolated runtime. Record full replies, behavior and
time to a passing result independently. Repeat successful conditions
before drawing a latency conclusion. The original archived outputs
retain their incomplete statuses.

[Exact registration, hashes and controls](2026-12-14-lfm3-inventory-worker-native-registration.json) ·
[Original draft grades](2026-12-14-lfm3-inventory-and-worker-pool-drafts.md) ·
[Batch predecessor](2026-12-14-lfm3-awake-prefix-batch-boundaries.md)
