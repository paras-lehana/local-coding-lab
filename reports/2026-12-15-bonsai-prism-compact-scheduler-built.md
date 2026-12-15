# Bonsai 2.5 · built and tested Prism CPU scheduler

The rebuilt Prism scheduler reduced the two Bonsai-size scheduler arenas
by **622.00 MiB**. I measured the candidate's allocations using the exact
graph capacities from the previous native dry probes. This is the memory
requested by those two scheduler arenas. Peak memory for a paired model
run and any effect on generation still need their own measurements.
[Exact results](2026-12-15-bonsai-prism-compact-scheduler-built.json)
· [Stock allocations and graph sizes](2026-12-15-bonsai-prism-scheduler-source-match.json)

| Archived graph capacity | Earlier stock request | Linked candidate arena | Reduction |
|---|---:|---:|---:|
| 27,232 nodes, 4K target | 550,227,616 B | 1,230,496 B | 548,997,120 B |
| 5,120 nodes, 1K draft | 103,500,240 B | 281,040 B | 103,219,200 B |
| Total | 653,727,856 B | 1,511,536 B | 652,216,320 B |

The newly built stock DLL, candidate with the flag disabled and candidate
with it enabled each passed **8/8 arithmetic and graph-reset checks**.
The enabled candidate selected the 5,312-byte compact arena for the
128-node single-copy control, and its parallel-copy control also passed.
The matched binaries had the same 13 imported libraries and the same
**712 export names and ordinals**. They supplied all **352 distinct
names** required by the shipped Prism CPU closure. [Stock ABI inventory](2026-12-15-bonsai-prism-stock-abi.md)
· [Stock arithmetic reference](2026-12-15-bonsai-prism-stock-arithmetic.md)

## Build on Windows

Use the [Prism source patch](../experiments/cpu-memory/prism-b12303-cpu-compact-sched.patch)
at the exact revision `ba8becbe83fc7026ead9775f9f9696b576f64417`. The
isolated build used MSVC x64 14.50.35717 and Ninja. Configure two parent
projects, each adding its pinned `ggml` source via
`add_subdirectory("<source>/ggml" ggml)`. Pass absolute tool paths using
forward slashes. The direct standalone configure needs a pkg-config
template absent from this Prism tree. The parent project skips that
packaging step.

Set `BUILD_SHARED_LIBS=ON` and `GGML_BACKEND_DL=ON`. Disable building the
CPU plugin, accelerators, RPC and OpenMP for this matched
`ggml-base` build. The arithmetic tests use the separately pinned
release CPU plugin. Compile the nine `ggml-base` object targets
individually with one Ninja compile job, then link the DLL. The 28
build and inspection stages all closed successfully. The largest Job
measured **193.60 MiB** of commit. The installed Prism files were
unchanged.

## Next comparison

The candidate 4K target and 1K draft dry test is registered behind the
stock dry comparison and Qwen3's weighted reservation. It uses the
stock dry run's 2.50 GiB physical RAM entry floor, 8 GiB available commit
floor and 896 MiB Job cap. Weight allocation stays disabled for that
comparison. Once both dry runs have results, compare the plain model,
external draft loaded with zero attempts, and the one- and three-token
drafting arms under the same coding tasks.
[Original Bonsai comparison order](2026-12-15-bonsai-external-mtp-artifact.md#next-matched-runs)
