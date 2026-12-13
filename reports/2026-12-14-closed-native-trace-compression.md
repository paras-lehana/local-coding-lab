# Closed benchmark trace compression

On 14 December 2026, 184 archived request files were compressed in
place on E:. The files consumed **36.20 MiB** less physical allocation,
and the volume reported **36.50 MiB** more free space during the
operation. It ended at **12.62 GiB** free against the ordinary
**12.50 GiB** reserve. The reserve still excludes nearly all new model
transfers.

| Measure | Observed |
|---|---:|
| SSE event files | 181 |
| Request JSON files | 3 |
| Verified closed-receipt paths | 88 |
| Distinct closed-receipt fingerprints | 87 |
| Logical bytes before and after | 50,903,347 |
| Physical allocation before | 50,903,347 |
| Physical allocation after | 12,947,456 |
| E: free space before, bytes | 13,515,403,264 |
| E: free space after, bytes | 13,553,672,192 |
| Native requests during compaction | 0 |

Only independent regular files under the lab's ignored local evidence
archive qualified. Each native Job receipt attested to an exiting owned
process, an empty Job and zero cleanup errors. The script compressed
each file under an exclusive Windows handle and compared its contents
afterward under the same handle. An independent verification then
reopened all 184 paths, confirmed their compression flags and SHA-256
digests, and resolved every closure back to its exact receipt. Two
receipt paths have the same bytes.

The private 184-line receipt stream is pinned by SHA-256
`3becb181f16eb81d79fcbc1983b55cbef3c35e894e95b532b9b286423c425c9d`.
The machine result is pinned by SHA-256
`b82877e65da56452854b26b4fdd8f3259889ae21ee49a53d4df5013417813781`.

The model queue continued to sample in parallel. Across the first
158 samples of the Qwen4 cache comparison, peak available RAM was
**3.81 GiB** against a **10 GiB** admission floor. The comparison
holds the real 12,267-token input, q8_0 K/V, and a 16K slot fixed.
Its first arm compares four saved checkpoints with zero in the follow-up
arm. LFM3 follows the pair. These are admission and storage
measurements. The [current ranks and queue](../docs/tasks/2026-12-11-december-article-review/2026-12-13-article-decisions-and-current-ranks.md)
contain the completed generation evidence.
