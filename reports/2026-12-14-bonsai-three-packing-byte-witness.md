# Bonsai 2.5 27B weight samples across three packings

The sampled **PTQ1_0, PQ2_0 and Q2_0** weights decoded to exactly the same
values. Each comparison with PTQ1_0 covered **6,144 ternary weights** from
six tensors across attention, recurrent output and feed-forward layers.
Signed codes and fp16 scales agreed, including the two group-64 Q2_0
scales corresponding to each group-128 scale. Another **2,048 values**
from two F32 normalization tensors had identical bytes. All three
directories agreed on **851 names and shapes** and the complete
Hadamard metadata arrays.
[Exact byte ranges, hashes and decoder evidence](2026-12-14-bonsai-three-packing-byte-witness.json) ·
[Prism's format documentation](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/MODEL-FORMATS.md)

The three **MTP** packages preserved four sampled backbone ranges from
their corresponding plain packages. A sample from **each of the 15
draft tensors** had identical bytes across all three MTP packages. The
Hadamard metadata also matched the plain files. The operator read bounded
HTTP ranges from the immutable publisher revision and compared them
with the on-disk PTQ1_0 reference. It checked the recorded SHA-256 of
the 16 MiB headers, each range's exact server-reported offset and size,
and authored sign, scale, and block-order controls. The result covers
sampled weights and whole header metadata. Runtime parity, full-file
payload parity and coding quality require separate measurements.
[Pinned model artifacts](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf) ·
[Reference quantization code](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/ggml/src/ggml-quants.c)

The stock b13016 source includes group-64 Q2_0 and the relevant Qwen3.5
Hadamard path. A static header check matched all **401** folded weight
names, the inverse token-embedding lookup and the head grouping for all
**48** recurrent output projections against that source. Use layer split
mode for the stock control. Native load and device execution still need
to qualify. [Pinned stock loader](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-model.cpp#L2192-L2364)

## What to measure on the RTX 3080

| Order | Comparison | Decision it supports |
|---|---|---|
| 1 | Installed PTQ1_0 control at the next qualified load | Establish the one-slot greeting and six-file edit with the existing reviewed settings. Preserve the interrupted GPU30 profile separately. |
| 2 | The same plain Q2_0 file on stock and Prism, with drafting off | Measure the runtime difference on the same weights. Confirm exact Hindi path, six-source grounding and code behavior before timing comparisons. |
| 3 | Plain PTQ1_0, PQ2_0 and Q2_0 in one compatible Prism build | Measure actual host and device allocation, prefill, decode and output equivalence at fixed slot, effort, seed and input. PTQ1_0 saves 1.17 GiB on disk against PQ2_0 and 1.56 GiB against Q2_0. |
| 4 | One pinned PTQ1_0-MTP file at draft depths 0, 1 and 3 | Measure draft acceptance, cold and warm prefill, time to a correct final and saved-code behavior. Its embedded head adds 227.91 MiB on disk. |

E: had **12.72 GiB free** at the admission snapshot. With the **12.50 GiB**
reserve, the Q2_0 transfer needs another **6.93 GiB** before scratch. The
PTQ1_0-MTP transfer needs another **5.59 GiB**. This check made zero model
requests and left the published coding ranks in place.

## RAM while the weighted queue waits

In six separate Windows samples, the **two lab observers** used **88.17 MiB**
of private resident memory combined. The **regular VS Code session** used
**14.42–14.47 GiB** private resident across one process tree. No isolated
lab editor tree appeared. System availability was **2.16–2.47 GiB** RAM
and **10.02–10.33 GiB** commit during those samples. The measured standby
memory is already part of the available-RAM figure.

LFM3's 250th admission check was still ineligible. Its peak was **3.99 GiB**
against the **5.25 GiB** floor. HotRod stayed queued after it. The observed
lab working set is too small to cover that gap. The editor session and
both observers remained live. [Counter samples and registered thresholds](2026-12-14-bonsai-three-packing-byte-witness.json)
