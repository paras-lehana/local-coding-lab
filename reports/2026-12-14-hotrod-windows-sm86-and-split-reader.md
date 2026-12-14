# HotRod on Windows with the RTX 3080

Strata-HotRod’s Qwen4 branch configured with CUDA 13.5.37, MSVC
19.50.35725 and Ninja for `sm_86`. Its production Gated DeltaNet
CUDA source compiled, and its Windows GGUF reader opened the installed
Qwen4 Q4_K_M shard set. The serving executable still needs its full
build and the model needs a pack before the coding benchmark.
[Build and shard evidence](2026-12-14-hotrod-windows-sm86-and-split-reader.json)

## What passed

| Check | Result |
|---|---|
| Pinned HotRod source | Verified **1,715** build-input files against Git blob IDs at `e7de63f2f`. One Windows batch file arrived with CRLF in the archive. Restoring LF reproduced the exact Git blob. |
| Pinned dependency | The installed ggml tree matched `3cf03257f2` for the `ggml` build subtree. |
| Build graph | CMake generated **255** compile commands. All **93** CUDA commands target `sm_86` and limit NVCC to one compiler thread. |
| CUDA compilation | Ninja built `native_gdn.cu.obj` in **8.03 s** including Job cleanup. The **50,762-byte** object is sealed by SHA-256. |
| Windows CPU reader | The upstream `strata-gguf.exe` built and linked. A C++ witness using the same reader header opened all **3** installed shards, passed the architecture guard and checked payload bounds for all **882** tensor entries. |
| Split controls | The reader rejected a swapped shard and a missing shard through its split metadata checks. The **11,520,258,048-byte** PLE table resolves to shard **2**. |

The configuration uses Release, CUDA enabled, tests disabled, the
explicit local ggml tree, `CMAKE_CUDA_ARCHITECTURES=86-real` and
`CMAKE_CUDA_FLAGS=--threads=1`. Native experts, K-quant MMQ and Q6
expert support were enabled in the generated cache. CMake reported the
unused `FETCHCONTENT_FULLY_DISCONNECTED` setting because the explicit
local ggml tree took the dependency branch. The four Windows Jobs closed
with exit code zero and no owned processes remaining. Their environment
masked the GPU. The split witness checked directory entries and the
declared payload bounds without reading the full tensor payloads.
[Pinned CMake recipe](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/CMakeLists.txt)

## What still needs a live test

- **Build and pack.** Ninja’s dry run lists **166** outstanding engine
  build steps. The disk observer finished all three verified linked DLL
  groups, covering **seven** aliases. Their file allocation fell by
  **274.39 MiB**. The final report snapshot measured **13.90 GiB** free
  on E:. The pack needs another **102.65 MiB** including the side-file
  budget and the **12.50 GiB** reserve. Check the volume again after the
  engine build and before packing.
- **LFM3 priority.** The LFM3 QAD prelaunch observer recorded **459**
  samples, with **zero** admissions and a **4.11 GiB** peak against its
  **5.25 GiB** requirement. Its latest sample was **3.32 GiB**.
- **Comparison.** Use one text slot with no MTP head and expert
  substitution disabled. Verify that draft proposal counters stay at zero.
  Then compare the six-file prompt, changed rule, and saved edit against
  llama.cpp. The packer converts some stored values to BF16, so treat this
  first run as a deployment comparison and track that conversion separately.
  These build and reader checks issued zero model requests.
  [Pack conversion and benchmark controls](2026-12-14-hotrod-qwen4-windows-packer-preflight.md)

## Follow-up engine build

The serial build completed **49** steps in **206.81 s**. The
Windows watchdog observed **2.94 GiB** available RAM against its
**3.00 GiB** floor and closed the compiler Job. Ninja lists **117**
steps left and kept the completed outputs, including the BF16 GEMV
object. The build’s peak Job commit was **599.86 MiB**. A bounded
retry is watching for **3.59 GiB** available RAM, based on that peak
and the existing running floor. LFM3 retains priority if it qualifies.

The full pack dry run counted **708** dense records. Every record was
already aligned to 64 bytes, making the dense file exactly
**1,578,258,944 bytes**. The largest single record is **17 MiB** and
the largest BF16 conversion writes **8 MiB**. These sizes describe the
records, while the process’s peak RAM still needs a measurement.
At the follow-up snapshot the precise pack, side files and reserve
required **188.97 MiB** more on E:.
[Guarded build and exact pack sizing](2026-12-14-hotrod-windows-build-ram-stop-and-pack-layout.json)
