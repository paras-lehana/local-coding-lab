# Disk recovery and compact model admission

E: rose from **12.55 GiB to 12.72 GiB free** after I removed one downloaded
LLVM-MinGW ZIP, reclaiming **181.86 MiB**. The release SHA-256 matched the
publisher and the recorded archive receipt. All **327** extracted compiler,
DLL and header files matched their saved hashes before and after removal.
The queued HotRod runtime binds the built executable, DLLs, pack and model
shards directly. Its launch input check has no dependency on the ZIP.
[Exact receipt](2026-12-14-hotrod-storage-and-compact-terminal.json) ·
[Publisher release](https://github.com/mstorsjo/llvm-mingw/releases/tag/20261202) ·
[Built HotRod artifacts](2026-12-14-hotrod-windows-startup-delay-load.json)

Windows confirmed that HotRod's `embd.bin` and `extra.bin` share storage
with Qwen4 shards 2 and 3, respectively. Both names remain available to
their callers. Each pair occupies one allocation. Model weights remained
installed through this check.
[Windows hard links](https://learn.microsoft.com/en-us/windows/win32/fileio/hard-links-and-junctions) ·
[Direct pack evidence](2026-12-14-hotrod-qwen4-direct-pack.md)

The Qwen4 UD-Q6_K trunk needs **39.68 GiB free before scratch** with the
12.50 GiB reserve and the current lookup table reused. This leaves a
**26.96 GiB shortfall** after archive recovery. The earlier Bolt 74B and
Sarvam-M donor scenario would leave **264.61 MiB** beyond the reserve
before scratch at this reading. Their exact retirements remain conditional
on checklist and dependency review. Full native inference with the reused
lookup table is also a prerequisite for the trunk-only route.
[Precision storage assumptions](2026-12-14-qwen4-ple-reuse-current-disk-margin.json)

The **Qwen3 0.6B Q8** event observer closed after **250** samples with zero
eligible checks and zero model requests. Its separate peaks were **3.93 GiB
available RAM** and **12.94 GiB available commit**, below the **4.4375 GiB**
and **13 GiB** entry floors. The exact observer exited and created no
native worker. The event reconciliation quality case remains open.
[Registered case and admission rules](2026-12-14-event-pilot-lfm3-window-registration.md)

At **22:47 IST**, LFM3 Q4's first inventory and worker-pool coding arm was
still watching, with **141** samples and a **3.99 GiB** peak against the
**5.25 GiB** RAM floor. HotRod's direct, mapped-prefetch and mapped-demand
comparison remains queued after it. The latest LFM3 sample measured
**3.46 GiB available RAM**, **12.40 GiB available commit**, and **6,744 MiB
free VRAM**. The two main observers together had **113.95 MiB** resident.
The archive release improves disk headroom. A larger physical RAM window
is still needed for the next weighted run.
[Live priority](../docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md)
