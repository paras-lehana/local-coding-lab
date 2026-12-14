# Bolt 74B projector head precision on the Windows CPU

The installed AtomicChat Q8_0 projector produced **0.31% to 0.53% relative L2 error** against NVIDIA's BF16/F32 reference at the output of the complete learned MLP. All three inputs retained the same **16 largest absolute output channels**. This supports using the installed Q8_0 package for the first full image run. The test begins at the merged-feature interface with authored inputs. Real screenshot embeddings and answers still need the full image trial. [Native measurements and tensor hashes](2026-12-15-bolt74-projector-mlp-precision.json)

| Authored input | Error after the 20,480-channel hidden layer | Error across the 4,096 output channels | Output cosine similarity |
|---|---:|---:|---:|
| Dense sine | 0.994% | 0.532% | 0.9999858 |
| Seeded uniform | 0.913% | 0.468% | 0.9999901 |
| Sparse | 0.608% | 0.313% | 0.9999952 |

The pinned b13016 native CPU kernels applied RMS normalization, the exact learned scale, both full matrices, and squared ReLU between the matrices. NVIDIA's normalization scales and the installed Q8_0 scales matched byte-for-byte. The probe streamed **360 MiB plus 20 KiB** of NVIDIA tensor data from exact revision-pinned ranges and kept no second model on disk. One Windows Job closed cleanly after **41.25 seconds** with **61.59 MiB** peak commit. [Windows probe](../scripts/probe_bolt_projector_mlp_precision.py) · [NVIDIA projector](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF/blob/e0fecb69cb3e4c5e8a056fa2aec98c78e91246/mmproj-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB.gguf) · [AtomicChat Q8_0](https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/blob/c97139a87ff245eab583c457f411101ba11dd906/mmproj-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Q8_0.gguf)

## Whether to test both Q8_0 downloads

The Dario and AtomicChat files have **391 identical tensor descriptors and all 966,891,520 payload bytes match**. A complete payload comparison followed the three-tensor head witness. Both reconstructed whole-file hashes matched their separate publisher pins. The only differing raw metadata key is `general.name`. The pinned MTMD loader reads it for logging. The payload starts at byte 24,032 in AtomicChat and byte 24,000 in Dario. [Dario Q8_0 artifact](https://huggingface.co/darioooooo0o/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/blob/b739f8c7c5484413ae3e55e6da8383f0f2570cee/mmproj-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Q8_0.gguf) · [Complete payload evidence](2026-12-15-bolt74-projector-mlp-precision.json)

Use AtomicChat as the installed Q8_0 package for numerical comparisons. Both packages represent the same weight condition. Keep their separate file identities for packaging or load-time tests, where header placement can matter. The payload comparison took **97.77 seconds** in a Windows Job at **32.52 MiB** peak commit and stored no second projector. The BF16/F32 full-vision comparison and the actual Q8_0 canvas embeddings remain open. [Current full encoder queue](2026-12-15-bolt74-native-image-preprocess.md)
