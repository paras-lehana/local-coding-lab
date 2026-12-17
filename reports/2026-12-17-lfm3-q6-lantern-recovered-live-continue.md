# Stock LFM3 Q6 reaches the fallback index and runs out of time

Stock LFM3-1.7B Q6_K read `AGENTS.md`, `.claude/CLAUDE.md` and the fallback
index in a normal Continue Agent session. It skipped the Copilot instructions
and never opened the replacement rule. At the 1,200-second deadline it had
ten complete wire replies, an eleventh request in flight, no final and no
saved change. The first ten replies requested reads.

| Comparison | Stock Q6_K | QAD Q4_0 |
|---|---:|---:|
| First structured read | 117.66 s | 34.62 s |
| Exact primary read error and fallback index | Verified | Verified |
| Ordered linked instructions and replacement | Failed | Passed |
| Verified successful save | No | No |
| Wall time to visible terminal reply | Deadline with no final | 912.50 s, original user turn absent from terminal request |

Both profiles used one 4K CPU slot, F16 K/V, a 1.25 GiB working-set and
private-commit ceiling, a 128-token reasoning budget and a 1,024-token reply
allowance. Native arguments differed only in the weight file and alias. The
initial wire request matched apart from the alias. QAD uses a separate
distilled package, so the comparison does not isolate weight precision.

After the exact missing-file error, Q6 twice requested
`releases/lantern-cadence.md` and later tried `releases/lantern_cadence.md`.
The path on disk was `docs/releases/lantern-cadence.md`. Continue kept the
original user turn for the first seven replies, covering 738.61 seconds.
The trailing requests still ran. They did not establish a replacement read
or final. The deadline stop closed the owned Job with tracked Windows event
records unchanged. The script stayed byte-identical.

The server reserved 53 MiB of CPU attention KV. It entered with 5.71 GiB
available RAM and 8.41 GiB commit headroom. Five later samples measured a
median of 448,022 process page faults per second, zero reported model read
bytes per second and zero to three host page reads per second. The native
working set held near 1.25 GiB and decode was about 1.5 tokens per second
in that interval. This is consistent with earlier measured mapped-weight
paging at this cap. Bolt E4B's workbench measured 5.97 GiB available against
its 7 GiB entry floor and sent zero requests. Qwen4's 12 GiB commit floor
still exceeded the available 10.53 GiB after closure.

The separate QAD Apply-role test is ready to run when admitted. It holds the
Agent's reasoning settings and changes only Apply's effective thinking switch.
The larger Q6 working-set control and both models' successful editor-save
checks remain open.

[Stock Q6 wire and resource evidence](2026-12-17-lfm3-q6-lantern-recovered-live-continue.json) ·
[Matched QAD result](2026-12-17-lfm3-qad-lantern-apply-diagnostic.md) ·
[Canonical adoption](2026-12-17-lfm3-q6-lantern-recovered-live-continue-adoption.json)
