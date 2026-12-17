# December 18 reboot during Inkling prompt processing

**Windows recorded bugcheck 0x124 and a fatal memory machine check
while a CPU-only Inkling request was processing its input.** The
request produced no model data. There is no answer to grade and no
clean process-exit receipt. The machine restarted while the trial was
in progress. The evidence does not identify a faulty component or
establish that a particular model setting caused the restart.

## Timeline in India Standard Time

| Time on December 18 | Observation |
|---|---|
| 00:00:49 | The owned process started with a CPU-only runtime, zero GPU layers and no GPU KV. Available RAM at admission was 7.96 GiB. |
| 00:00:57 | The single cold request reused the exact input from the previous 128-token trial. The server had a 4,096-token slot. |
| 00:03:11 | The last native progress line recorded 672 of 1,781 input tokens. |
| 00:03:14 | The last of 112 resource samples recorded 5.95 GiB of free RAM and 15.68 GiB of available commit. The independent machine heartbeat recorded 6,072 MiB available in the same second. |
| 00:03:25 | Windows reports this boot time. |
| 00:03:28–42 | Windows wrote a failed dump event, unexpected-restart records and a fatal memory error. |

Event 6008 includes an earlier shutdown time that conflicts with the
live samples, so the table uses the measured heartbeat and boot
timestamps. Log-write time after a boot is distinct from fault time.
The 12 recorded transport bytes were four empty SSE comment frames.
There were no model data events, no executed actions and no final.

## Hardware evidence

* Kernel-Power 41 recorded decimal 292, hex `0x124`, with parameter
  one equal to zero. [Microsoft's bugcheck reference](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-0x124---whea-uncorrectable-error)
  identifies this combination as a machine check exception.
* WHEA-Logger 46 reported memory. The crash monitor decoded both
  platform memory and CPU machine-check information, including an
  LS_V2 load-store report. The reporting block by itself does not
  identify a failed part.
* Volume manager 161 recorded a failed dump write. There was no new
  minidump at inspection. All four 16 GiB modules reported 2133 MT/s
  after reboot. Nine available Event 46 records pointed to nine
  different 4 KiB pages. This does not isolate a specific module.
* The lowest observed headroom was 5.66 GiB physical and 15.16 GiB
  commit. Sampled process peaks were 1.50 GiB resident and 1.02 GiB
  private. No recorded sample crossed the 3 GiB physical stop.
  Sampling cannot establish what happened between the last sample
  and the reboot.

## What stays open

**Checkpoint reporting correction.** The saved commands specify
`--ctx-checkpoints 2` for both the 3K and 4K live checkpoint trials
and both cold 128-token trials. In the three previously published
records the summary field `context_checkpoints` inherited a zero
default. Use the saved commands and [measured restoration](2026-12-17-inkling32-lantern-live-cache.md)
for those rows. Their original seals remain unchanged. The new record
checks the numeric field against the command. A configured checkpoint
count describes capacity. No restore was demonstrated in this cold run.

The [earlier replay](2026-12-17-inkling32-lantern-final-request-cap128.md)
hit the low-memory guard and closed cleanly. This replay used identical
native arguments and request bytes in a new controller scope. It
ended with the system restart. Neither result measures answer quality.
The [three earlier live sessions](2026-12-17-inkling32-lantern-live-cache.md)
and [completed Qwen comparison](2026-12-17-qwen35-0p8b-prior-answer-format.md)
remain separate.

Keep this exact condition and the previous hardware stops quarantined.
Preserve the old queue and all 79 original monitored records. The
review observed 86 records including 28 stop records. No old process
or listener survived the boot. An absent process after a restart
cannot substitute for a clean exit record. Review the memory fault
before authorizing a fresh inference workload. Continue work on
existing results and client behavior without sustained inference.
No firmware, timing, driver, overclock or permanent editor settings
changed during the review.

[Sanitized evidence](2026-12-18-inkling32-lantern-final-request-cap128-whea124.json) ·
[Ledger adoption](2026-12-18-inkling32-lantern-final-request-cap128-whea124-adoption.json) ·
[Active plan](../docs/tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#current-position)
