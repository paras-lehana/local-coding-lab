# Bonsai memory residency during plain decoding

Bonsai's CPU process incurred a median of **453,962 page faults per
second** while its working set stayed essentially at the **2.75 GiB**
ceiling. Windows' system-wide disk-backed page-read counter was zero in
eight of ten samples. This is consistent with frequent in-memory page
resolution in this window. The system counter cannot attribute either
nonzero interval to Bonsai, a particular drive, or the pagefile.
[Windows working-set and page-fault definitions](https://learn.microsoft.com/en-us/windows/win32/memory/working-set) ·
[Windows hard-fault counters](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/how-to-determine-the-appropriate-page-file-size-for-64-bit-versions-of-windows)

| Counter during the 29-second window | Median | Range |
|---|---:|---:|
| Owned process page faults/s | 453,962 | 439,404–502,829 |
| System disk-backed page reads/s | 0 | 0–931 |
| System pages read from disk/s | 0 | 0–2,889 |
| Owned process counted read bytes/s | 0 | 0–0 |
| Owned process working set | 2.750 GiB | About 2.750 GiB throughout |
| Owned process private memory | 0.571 GiB | 0.571 GiB throughout |
| System available RAM | 4.78 GiB | 4.70–4.89 GiB |
| System available commit | 10.74 GiB | 10.68–10.79 GiB |

The ten passive reads followed the one owned process from 04:11:19 to
04:11:48 IST. No model request, memory setting, or app state changed.
The earlier snapshot of Windows standby memory remains a separate
measurement. [Recorded counters](2026-12-17-bonsai-plain-residency-and-page-faults.json) ·
[Prior run and standby measurement](2026-12-17-bonsai-extended-plain-prefix-and-strata-build.md)

## Controlled follow-up

The new **3.5 GiB** working-set profile preserves the command, exact
frozen 164-token prompt, 1,536-token reply limit, 3,600-second request
deadline, and 9.5 GiB commit entry rule. It preserves the existing
2.5 GiB system RAM reserve by raising the native physical entry from
5.25 to 6.0 GiB. Review needs 6.2 GiB. The physical and commit stop
floors stay fixed. This isolates the resident ceiling in the model
comparison and leaves room for the extra resident pages on the host.

Compare 128, 256, 384 and 512-token boundaries and the full answer
where delivered. Keep prefill, visible decode and the Windows counters
separate. Record whether the larger ceiling lowers fault counts and
elapsed time on the same visible text. It follows the current Bonsai
closeout, Strata and the Qwen4 editor disposition. Offline binding
passed, including rejections at 6.19 GiB review RAM and below the
commit or disk thresholds. No higher-residency native request started.

| Registration | SHA-256 |
|---|---|
| 3.5 GiB control | `85366efff61645feeec015e281bf479b74695ed1bba0be917372d79973b122a2` |
| Exact-source closeout grader | `783fc2a2b04d93ce5ee76c52f71ac547b0b749b52730a9532e3409ad70e9262e` |

The current plain run still matched the MTP reply byte for byte at
**512 tokens**. It reached that point in 1,570.78 s versus 1,059.97 s
with one proposal. A queued grader runs the frozen suite after verified
Job closure if the complete reply and selected source exactly match
the earlier reviewed bytes. A changed answer waits for source review.
An incomplete response stays unscored. The Strata build waits for that
verified report. [Reviewed MTP source and grade](2026-12-17-bonsai-extended-frozen-ttl-lru.md) ·
[Strata and Qwen4 queue](2026-12-17-qwen4-reread-and-two-save-budget.md)
