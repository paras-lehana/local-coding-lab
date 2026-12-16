# Reduce the Strata Inkling CUDA startup copy

The signed Windows binary stopped during Compact32 GGUF startup at
2.983 GiB available host RAM and 6,250 MiB free VRAM. Source review
traced one avoidable allocation to `InkModelFile::read_section1`.
The GGUF adapter already owns the assembled trunk. The CUDA runner
copies it into another buffer before uploading its bytes. The runner
reads the copy through the last layer-split upload, then releases it.
The owning model file outlives these synchronous copies.
[Native guard stop](../../reports/2026-12-17-strata-inkling-cuda-host-memory-stop.md) ·
[Pinned reader dispatch](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/ink_manifest.h#L497) ·
[Pinned CUDA upload](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/cuda/ink_runner.cuh#L1734)

The [patch](inkling-gguf-section1-borrow.patch) borrows a const view of
the GGUF arena for these uploads. The native and safetensors loading
paths keep their existing readers. Set `STRATA_INK_COPY_GGUF_SECTION1=1`
to use the original path in the same experimental binary. Both modes
emit the length of the Section 1 buffer once that stage is reached.
This can remove a full trunk copy from peak host commit. The initial
trunk assembly, mapped expert pages and backend workspaces still have
their original memory requirements.

The patch applies cleanly to both source files from
`4f07a6b1821ddb9f367ed113d68341d7761b1ceb`. The actual source checkout
matched that commit, and `git diff --check` passed. The Windows Release
target `strata-inkling` built successfully with MSVC 19.50.35725,
CUDA Toolkit 13.5.37 and `86-real`. The executable is 6,307,328 bytes
and has SHA-256
`76e8278e698779d0464ca6cf9be6758187740fd68abea220611872340d4e67c6`.
The guarded four-token qualification reached the runtime's borrow
message for 2.03 GiB, then exited with CUDA error 2 at the resident
expert-pool allocation. No token was generated. The signed binary's
earlier host-memory stop remains the reference for startup progress.
[Patched runtime result and next allocation control](../../reports/2026-12-17-strata-inkling-borrow-expert-allocation-stop.md)

Run a guarded four-token qualification with borrowing enabled on the
same 137 frozen input tokens and drafting disabled. If it passes, record
available RAM and commit, peak process commit, copied or borrowed bytes,
exact output IDs and total startup time. Compare the copy mode on the
same binary when its admission is viable. An output difference or a
resource-stop receipt must stay visible in the comparison. A successful
four-token request is startup evidence. A separate, complete SQL test is
needed to compare coding behavior.
[Prompt and guard registration](../../reports/2026-12-17-strata-233-inkling-exact-prefix-registration.md) ·
[Reasoning-budget comparison design](../../reports/2026-12-17-strata-inkling-reasoning-budget-preflight.md)

The follow-up [allocation telemetry patch](inkling-gguf-expert-allocation-telemetry.patch)
prints the requested primary GPU expert-pool bytes and planned pageable
host bytes immediately before the allocation that failed. It also
records expert counts, the planned peer pool and whether the caller asked
for SSD experts. The patch preserves the existing placement and memory
limits. Apply it after the borrowing patch. The first follow-up uses the
same single GPU, artifact and caps as the failed run. Use its logged
`host_bytes` together with the OS samples before selecting a smaller
GPU pool. This diagnostic patch still needs a native build and run.
