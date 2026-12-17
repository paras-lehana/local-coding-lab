# Matching 12K supplied context on Qwen3 4B and 1.7B

17 December 2026 · Eight archived native replies, zero new inference calls

Each condition received byte-identical supplied text for the four variants.
The audit verified the original request and response hashes, rendered prompt
and token files, then reconstructed the final text, stop reason, usage and
timings from the archived event streams. The variants use one prompt per
request, so this measures text supplied by a caller. It gives no credit for
tool usage or live repository discovery.

| Deployment | Cold actual input | Cold / repeat / edited time | Reused on repeat / edit | Facts on all three | Exact source paths cold / repeat / edit | Omitted sources |
|---|---:|---:|---:|---:|---:|---|
| Qwen3 4B Instruct 2507 Q6, 37 GPU layers, Q8 K/V | 12,298 | 14.578 / 2.078 / 9.078 s | 12,297 / 6,055 | 7/7 each | 6/6, 6/6, 6/6 | `UNKNOWN` |
| Qwen3 1.7B Q6, 29 GPU layers, F16 K/V | 12,302 | 7.047 / 1.531 / 4.547 s | 12,301 / 6,055 | 7/7 each | 0/6, 0/6, 6/6 | `UNKNOWN` |

On both the cold and repeated turns, the 1.7B reply placed six correct
fact labels and values in the citation fields where the contract expected
paths. Its edited request changed only the `region` value in the source,
and the resulting reply produced all six correct paths. The output shows
why correct recall alone misses a concrete failure in instruction format.
Both deployments used a 16K slot and recovered the edited fact. Their
different models, GPU placement and cache precision prevent an isolated
performance claim about any one setting.

The reported GPU KV buffers were 1,224 MiB for 4B Q8 and 1,792 MiB for 1.7B
F16. Buffer reservation and token reuse are measured. Physical cache-page
growth was outside this capture. The prior six-file audit measures actual
tool-return delivery and grades a different task.

[Request and stream verification](2026-12-17-qwen3-supplied-12k-archive-recheck.json) ·
[Previous six-file audit](2026-12-17-historical-six-file-wire-review.md)
