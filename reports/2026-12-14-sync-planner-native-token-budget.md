# Slot size and effort for the two-turn sync planner

The frozen sync task reached **9,620 input tokens** on Qwen4 high and
**9,621** on xhigh after the second save. A single **16,384-token slot**
leaves 4,587–4,588 tokens beyond a 2,048-token output allowance and 128-token
margin. An 8,192-token slot runs out of room even before the revised rules
are read if the same allowance is reserved. Start the live comparison at
16K and measure the actual client envelope before each request.
[Frozen fixture](../benchmarks/fixtures/sync-planner-v1/manifest.json) ·
[Machine-readable measurements](2026-12-14-sync-planner-native-token-budget.json)

| Authored checkpoint | Qwen3 0.6B Q8 off | Qwen4 35B Q4 high | Qwen4 new suffix at high |
|---|---:|---:|---:|
| First user request | 391 | 413 | 413 |
| Initial sources delivered | 4,689 | 4,852 | 4,439 |
| Three implementation and test saves | 5,670 | 5,810 | 958 |
| Second user request | 6,354 | 6,499 | 689 |
| Current sources delivered again | 9,014 | 9,249 | 2,750 |
| Revised implementation saved | 9,394 | 9,620 | 371 |

The author-controlled conversation starts at `CLAUDE.md`, follows the linked
`.claude` and `.github` sources, opens the runtime beyond line 16, and records
the missing deployment source in both phases. It carries the first reply,
including its proposed checks, and its actual writes. The fixture changes
two rule files between turns and preserves the first implementation. The
second request rereads the changed rules and carries a final planner save.
The two phases record 14 and 9 read results respectively, including one
explicit missing result each. Both templates preserved the tool response
strings on the measured paths. The authored behavior controls passed 11
initial groups and one revised-policy group in the preceding isolated run.
[Behavior controls](2026-12-14-sync-planner-fixture-and-event-pilot-closeout.json)

Changing high to xhigh for the same last request added one input token and
left a common prefix of **9 tokens** because the template sets the effort
near the beginning of the system message. Staying on high preserved the
entire 9,249-token input from before the second save. Keep effort fixed
within each matched workflow. Record the native `cached` and `evaluated`
counters to learn what actually survives, including a separately labeled
effort switch if that is useful. The authored transcript supplies no model
reasoning history. Actual editor tools, extra retries, previous responses
and reasoning can use more of the slot. Grade delivered source ranges,
saved files and both behavior revisions before crediting a completion.

The bounded Windows Jobs used vocabulary-only loading and cleared their
process trees. Their peaks were 94.55 MiB and 152.98 MiB of job memory.
No weighted requests, KV allocations, measured cache hits or editor saves
were taken in this preflight. The live benchmark stays open.

For the same model in a previous weighted CPU q8_0 run, increasing the
fixed slot from 8K to 16K doubled allocated attention KV from 85 to 170 MiB
and index memory from 21.25 to 42.5 MiB. The 63.09 MiB recurrent state stayed
fixed. A separate 16K page trace saw the named allocations already resident
before input and a changing resident subset under load. Context occupancy,
allocated cache and pages resident in RAM therefore need separate columns.
[8K and 16K allocation](2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)
· [Physical page trace](2026-12-11-qwen4-16k-kv-page-sweep-closed.json)
