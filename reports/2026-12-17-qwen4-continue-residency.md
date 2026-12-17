# What made Qwen4 take ten minutes to ask for a file?

**The first read in Continue took 619.20 seconds.** Qwen4 spent 432.99
seconds consuming the first 1,399 tokens and 186.18 seconds producing
a 110-token tool response. It asked for the correct file and Continue
delivered its exact contents on the following request. The first call
still did not produce visible prose. A transport heartbeat, a file
read and a visible answer are three separate milestones.

## The same opening request on three Windows working-set limits

The first request bytes and the native server command matched by SHA-256.
Each run used Qwen4-35B-A3B Q4_K_M, one 8,192-token CPU slot, a 512-token
reasoning budget and a 1,024-token output limit. The working-set cap
limits how many pages a process can keep resident. It does not compress
the weights or cap the Windows file cache. The RTX 3080 was present but
these tests used no CUDA layers.

| Resident ceiling | Read input | Generate tool call | Total | Outcome |
|---|---:|---:|---:|---|
| 3 GiB | 281.95 s | 80.31 s | 362.28 s | Exact source request |
| 2 GiB | 386.43 s | 207.54 s | 594.00 s | Exact source request |
| 1.25 GiB | 432.99 s | 186.18 s | 619.20 s | Exact source request |

The 1.25 GiB trial took 71% longer overall than the earlier 3 GiB trial.
Its decode beat the 2 GiB trial while its prefill ran slower. Each
ceiling has only one matched observation. Desktop load, file-cache state
and available RAM changed between runs. These observations justify
preferring the 3 GiB profile when it fits and repeating the pair before
attributing a speed difference to the cap alone.

## Where the time went

In a 30.06-second sample near the end of prefill, the physical drive
hosting the weights read 409.41 MiB/s. During 180.20 seconds of decode,
that fell to 45.12 MiB/s. These are whole-drive counters and include all
applications. The process's own ordinary read counter did not increase
in either interval. Memory-mapped access and soft faults make that
counter and the page-fault count poor estimates of physical storage I/O.

The resident ceiling was selected only after reserving room for the
dedicated editor. At the final pre-open sample Windows had 8.97 GiB
available RAM and 17.61 GiB commit headroom. At native admission the
figures were 7.50 and 15.57 GiB. This cleared the original 7.25 and
12 GiB thresholds. The window used more than the estimated 1.35 GiB RAM
reserve in this run. Retain the post-open check.

## Reuse on the next turn

The next input had 1,601 tokens. The live slot reused 1,508 and needed
to process 93 new ones. That took 27.77 seconds. Generating the next
49 tokens took 87.01 seconds. The full second call took 114.84 seconds,
compared with 123.47 seconds at 2 GiB and 60.03 seconds at 3 GiB.
The third request included the exact contents of `docs/host.md`
and reused 1,649 of its 1,746 tokens.

The server had allocated 85 MiB of attention
KV plus a 21.25 MiB sparse index buffer. It used Q8 K and V on CPU.
Reusing a prefix inside a running slot is possible even with the
separate prompt RAM cache disabled. A restart, a client removing an
instruction or a changed file all require separate tests.

The first two tool calls used **734.05 seconds** together. The earlier
3 GiB run used 422.31 seconds and the 2 GiB run used 717.47 seconds.
Even with substantial reuse, starting the third request took over
12 minutes on this profile. Before lowering the working-set cap again,
compare a larger cap with the same visible workspace. Count the time
the user waits through the final saved change.

## Saved-file checkpoint

At **1,200 seconds** the third request was still running. All ten
original fixture files were byte-identical, including the target.
There was no recorded save. The editor deadline result is a delivery
miss. The two verified reads retain their own credit. An incomplete
response cannot establish patch correctness or changed-rule behavior.

At the **1,800-second** extended cutoff the third response was still
incomplete. The server's last progress sample reported 597 generated
tokens. The controller cancelled the request and closed the dedicated
window. The process exited, the Job was empty and the monitored event
history matched. The ten files were still unchanged. No code was
available to grade and the changed-rule question was never reached.

The third input matched the earlier 3 GiB run after replacing generated
call IDs consistently. That earlier request needed 914 output tokens.
The 2 GiB trial also timed out. For a repeat of this workflow, first
allow 3 GiB resident when the desktop can support it. Then compare
a separately labelled longer run or a smaller reasoning allowance on
the same input. Preserve both missed deadlines. A larger context slot
alone would not address this case, which used only 1,746 input tokens.

[Current three-turn evidence](2026-12-17-qwen4-editor-residency-and-first-tool.json) ·
[Earlier 2 GiB timeout](2026-12-11-qwen4-editor-ws2-closed-without-save.json) ·
[Earlier matched first calls](2026-12-11-qwen4-editor-identical-first-tool-2gib-3gib.json) ·
[Earlier second tool calls](2026-12-11-qwen4-editor-second-tool-cache-2gib-3gib.json) ·
[Window scheduling thresholds](2026-12-17-qwen4-editor-reserve-and-sarvam-order.json) ·
[Earlier 3 GiB saved edit](2026-12-11-qwen4-continue-exact-saved-merge-behavior.json)
