# Three Bonsai packings on one Prism CPU build

All three draft-free packs returned exactly `READY` from the same
15-token input. **PQ2_0 was quickest on this Prism build**, taking 16.20
seconds versus 19.02 for PTQ1_0 and 38.02 for Q2_0. The same Q2_0 file on
the separate upstream CPU build took **9.67 seconds**. Measure an engine
and packing together when choosing a workable configuration. Each row
comes from one first request.
[PTQ1_0 native evidence](2026-12-17-bonsai-ptq1_0-prism-literal.json) ·
[PQ2_0 native evidence](2026-12-17-bonsai-pq2_0-prism-literal.json) ·
[Same Q2_0 file on both engines](2026-12-17-bonsai-q2-llama-vs-prism-cpu.json)

| Packing on Prism | File size | First visible | Finished | Native prefill |
|---|---:|---:|---:|---:|
| PTQ1_0 | **5.58 GiB** | 15.83 s | 19.02 s | 0.95 tok/s |
| PQ2_0 | 6.76 GiB | **12.97 s** | **16.20 s** | **1.16 tok/s** |
| Q2_0 | 7.15 GiB | 33.02 s | 38.02 s | 0.46 tok/s |

The RTX 3080 workstation used its Ryzen 7 5800X CPU, four threads,
batch and microbatch 16, a 2.5 GiB resident ceiling and one 4K slot with
256 MiB F16 CPU KV. Runtime files, input, sampler, deadline, thinking and
drafting were held fixed for the three Prism rows. Each loaded 402
Hadamard-folded weights, and the PQ2_0 runtime identified its group-128
format. All owned Jobs exited with unchanged reviewed Windows events.
[Publisher format description](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/MODEL-FORMATS.md) ·
[Recorded configurations](../docs/experiment-matrix.md)

PTQ1_0 remains smallest and has the completed four-file MTP baseline.
Stock Q2_0 has the verified upstream four-file result and 8K checkpoint
comparison. PQ2_0 now qualifies for the same four-file coding task. Its
greeting contains two output tokens, which is too small a sample to choose
a coding model or estimate sustained generation.
[Prior four-file results](2026-12-17-bonsai-stockq2-four-source.md) ·
[Stock Q2_0 prefix reuse](2026-12-17-bonsai-stockq2-context-reuse.md)
