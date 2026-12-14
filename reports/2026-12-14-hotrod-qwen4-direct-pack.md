# Qwen4 HotRod pack with direct GGUF reads

The Windows experiment built a **370.72 MiB** dense file from the
installed Qwen4-35B-A3B Q4_K_M shards. The original packer’s layout
requires **1,505.15 MiB**. The alternative uses two NTFS hardlinks
and the loader’s existing file slots to read **506** contiguous,
unchanged spans directly from the installed files. It avoided
**1.11 GiB** of new dense-file allocation, a **75.4% reduction**.
[Exact layout, output hashes and timing](2026-12-14-hotrod-qwen4-direct-pack.json)

## What the verification covered

| Check | Result |
|---|---:|
| Dense-file rows | 202 |
| Rows read through the two hardlinks | 506 |
| Remaining rows served through native GGUF metadata | 193 |
| Index rows checked | 901 |
| Pack creation | 13.53 s and 327.12 MiB peak Job commit |
| Full byte comparison | 17.14 s and 230.14 MiB peak Job commit |

The independent verifier recomputed the original standalone packer’s
outputs and compared every stored payload, dimension, index code, and
destination offset. All **1,578,258,944** stored payload bytes matched.
The rounded BF16 conversions therefore match that packer’s output.
The planned device arena still has the same byte count. Model
correctness, cold-load timing, SSD reads, actual VRAM, and saved-edit
behavior require a live engine run. An early verifier mistook a native
row’s type field for its code field. A later memory-mapped scan hit
the RAM watchdog. The successful comparison used bounded reads and
retained the original packer’s row selection and conversion functions.
[Pinned loader source](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/core/weights.cpp)

## Reproduce the experimental pack

Apply the [packer patch](../experiments/strata/hotrod-qwen4-direct-pack.patch)
at HotRod commit `e7de63f2f414c92acfd33ae74932b7ee993a1b0d`.
The patch targets the exact three-file GGML Q4_K_M layout tested here.
Use `git -c core.autocrlf=false apply --unidiff-zero` to reproduce
the verified overlay bytes. The patch replay kept the original LF
line endings.

1. Create a new pack directory on the same NTFS volume as the weights.
2. Create `embd.bin` as a hardlink to
   `Qwen4-35B-A3B-Q4_K_M-00002-of-00003.gguf` and `extra.bin` as a hardlink
   to `Qwen4-35B-A3B-Q4_K_M-00003-of-00003.gguf` in that directory.
3. Run the patched `tools/iq_pack.py` with `--gguf` pointing to shard 1,
   `--out` pointing to that directory, and `--compat-bf16`.
   Supply the pinned `gguf-py` through `STRATA_GGUF_PY`.
4. Compare the index, completion marker and hashes with the recorded
   receipt. Keep the source shards and the two link names available for
   the comparison. The source shard entries and pack aliases share the
   same file records. Release alias names explicitly when retiring the pack.

The patch only changes pack creation. The matched engine settings and
an actual model reply remain pending.

## Build, disk and model queue

- Two later compiler attempts stopped on low available RAM, including
  a retry that had two independent eligible samples. Both Windows Jobs
  closed and preserved the **117**-step remainder. A subsequent serial
  batch completed **12** required host objects while the LFM3 invoice
  arm waited for RAM. The next batch saved two more objects before
  its watchdog stopped it. A three-object batch then passed, and a
  second three-object batch hit the RAM floor before saving an object.
  The latest Ninja dry run left **100** steps.
- Lossless NTFS compression of eight inactive files reduced their
  allocation by **242.87 MiB**. Volume free space fell immediately during
  those operations and later recovered. Three replaceable Windows ZIP
  copies released **121.78 MiB**. Each archive matched its current
  published asset digest. The installed moe-cache plugin and llama.cpp
  executable matched the archive members and remain available.
  [Strata release](https://github.com/Niko1221/Strata/releases/tag/v0.2.30)
  · [moe-cache release](https://github.com/IbrahimSiddiqui007/moe-cache/releases/tag/v0.3.9.2)
  · [llama.cpp release](https://github.com/ggml-org/llama.cpp/releases/tag/b13129)
- LFM3’s awake comparison closed before load after **597** samples
  with **4.23 GiB** peak available RAM and a **5.25 GiB** requirement.
  The invoice-format successor verified that handoff and began sampling.
  The later task batches retain their registered order.
  [LFM3 follow-up plan](2026-12-14-lfm3-inventory-worker-native-registration.md)
