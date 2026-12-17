# Inkling Compact32 and the last Continue request

The [December 18 retry](2026-12-18-inkling32-whea124-stop.md) used
the same command and serialized input. Windows restarted during
prefill. The two attempts have distinct stop reasons and neither
produced a model answer.

**The 128-token diagnostic stopped during prompt processing.** It gives
no answer-quality evidence about reasoning at 128. The last progress
message recorded 224 of 1,781 input tokens, before any generated answer.
Windows free physical memory had fallen to 2.991 GiB. The monitor
requested termination at the 3 GiB floor. The resulting client error
was a connection reset. Windows reported no new event in the monitored
history. The owned Job had no surviving process and no cleanup error.

## What we were testing

In the [live 4K session](2026-12-17-inkling32-lantern-live-cache.md#keeping-the-question-through-the-last-file-read)
the model ran out of a 32-token reasoning allowance and began another
block 26 times on the sixth request. That request still had the user
message, both instruction files, the authoritative rule and the code.
A natural experiment is to give it more room to finish a single block.

We reused the exact serialized request, including tool definitions, and
checked the five original file hashes. No proposed tool action could
run. We changed the native reasoning budget from 32 to 128 and kept
the actual slot at 4K. The original alias still contains the earlier
3K and cap32 labels. Consult the command and server properties for
the effective settings. The replay starts cold. It cannot demonstrate
whole-session editor performance.

| Measurement | Interrupted replay |
|---|---:|
| RAM available at admission | 7.94 GiB |
| Lowest available RAM | 2.991 GiB |
| Lowest Windows commit headroom | 12.80 GiB |
| Native process peak working set | 1.50 GiB |
| Peak sampled private memory | 1.02 GiB |
| Host samples | 58 |
| Time including startup and cleanup | 84.58 s |
| Logged input progress | 224 / 1,781 |
| Quality score | Unscored |

The available RAM drop exceeded the peak resident process size.
These samples cannot assign the difference to an individual application
or distinguish every shared page. The host limit was reached before
a reasoning comparison became possible. Keep this attempt in the
ledger as a resource stop. Preserve the original deadline and use a
new launch scope when memory recovers.

[Interrupted request and process evidence](2026-12-17-inkling32-lantern-final-request-cap128-memory-stop.json) ·
[Live predecessor](2026-12-17-inkling32-lantern-checkpoint2-4k-live-continue.json) ·
[Current plan](../docs/tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#current-position)
