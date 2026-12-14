# HotRod Qwen4 on Windows

The new `qwen4-load` branch can describe the installed GGML Q4_K_M
three-shard layout with its own packer before a second model download.
Its conversion of one sampled Q8_0 projection changed **2,009,196 of
2,097,152** decoded values when expressed in BF16, with a maximum
absolute difference of **0.0038452**. The sampled F32 router conversion
was exact. Compare this route with current llama.cpp as a deployment
change because the packed projections need a different representation.

The publisher measured **110–138 tok/s** across completed short
answers with MTP on its Linux RTX 3060 12 GB system. It reported
**20–30 tok/s** in a separate reduced-resource simulation with stand-ins
off and described changed digits with stand-ins enabled. These
figures apply to the publisher's prompts, build and resource limits.
[Branch readme at e7de63f](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/README.md#qwen4-35b-a3b)

## Local packer checks

| Input | Shards | Packer source accounting | Dense data forecast | Quantized projections flagged for compatible BF16 |
|---|---:|---|---:|---:|
| Installed GGML Q4_K_M | 3 | 882 tensors, 40 packed layers | 1,578,258,944 bytes | 121 |
| Unsloth UD-Q4_K_XL | 2 | 912 tensors, 40 packed layers and 30 skipped draft tensors | 1,611,813,376 bytes | 302 |

Ran both branches of the dry-run projection check on each pack. The
wrapper exposed only source file lengths to the tensor mapping code.
For Unsloth, two exact bounded HTTP 206 prefixes and the pinned
publisher lengths supplied the metadata. The narrower length control
was rejected as truncated. The in-body draft control refused
`--keep-nextn`. Both layouts describe the same IQ4_NL lookup shape and
byte count. Full lookup payload equality remains unverified here.

The installed graph's QKV/gate ordering matches the packer's output
ranges at all **30** applicable layers. The beta/alpha ranges also
match the contiguous layout at **30** layers. An interleaved negative
control produced different beta indices. The two actual numeric
conversion checks read **2,236,416 bytes** of installed projections.
[Exact layout, conversion and artifact hashes](2026-12-14-hotrod-qwen4-windows-packer-preflight.json)

## Admission and next comparison

At the check, **12.88 GiB** was free on E:. The installed-pack
route needs about **13.97 GiB** free for the dense
output and reserve, a **1.09 GiB** minimum
gap before other generated files. The publisher's text files, dense
output and reserve would require at least
**47.75 GiB**. The exact
Q8_0 MTP GGUF adds **1.87 GiB** before
draft preparation. The Unsloth MTP and DFlash files have distinct
identities. This branch documents Qwen4 MTP.
[Exact Unsloth revision](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad)

For the first native qualification, keep a one-request text profile,
stand-ins off and the draft head absent. The source requires a verify
window of at least 2 for serving. The candidate control uses
`--spec 2 --suffix-draft 0 --lookup-chain 0` with no MTP path and checks
that the actual run emits no proposed draft tokens. Compare the frozen
six-file, changed-rule and saved-code tasks before changing caching,
drafting or expert substitution. This preflight produced zero engine
launches, packs or model requests. CUDA compilation, Windows admission,
draft counters and generated output still need direct measurements.
[Serve and draft checks at the pinned source](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/program/generate.cpp#L10258-L10272)
