# HotRod Qwen4 Windows command and layout qualification

The delayed-cuBLAS Windows binary accepts the corrected serve command.
Its production CPU layout reader also resolved **120 of 120 expert
routes** to the installed Q4 GGUF tensor indexes. Both checks ran
with CUDA disabled. The first native model load and reply are pending.
[Sealed evidence](2026-12-14-hotrod-native-command-qualification.json)

| Windows check | Exit | Observation |
|---|---:|---|
| Frozen arguments with positional `generate` | 2 | The parser reports an unknown argument. |
| Same arguments without `generate` | 0 | Help renders before model setup. |
| Same parser path with a missing token file | 2 | The parser reports the file could not open. |
| Final `--serve` arguments with help | 0 | The hardware-disabled Job closes in **0.109 s**. |
| Production layout object with exact pack and shards | 0 | **40** layers, **256** experts, **8** routed per token and **one** layer with roles across different shards. |
| Same layout reader with wrong layer count | Refused | The reader returns its model-depth mismatch. |

The CLI usage text says `strata generate`, but this Windows executable
expects flags directly. Removing the verb fixed the parser. Reading the
native branch then exposed two additional issues. The pack requires a
verification width of at least two and a positive prefill chunk. The
one-shot verifier also requires the device residency table. The serve
loop has a separate zero-cache path. The third frozen plan uses it with
width two, a 128-token prefill chunk, explicit mapped experts, no
optional resident expert tier, no expert GPU cache, no prompt
checkpoints, and int8 KV in the 2,048-position device slot. No MTP
weights are supplied, and suffix drafting is disabled.
[Pinned native validation](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/program/generate.cpp#L5058-L5070)
· [Serve branch](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/program/generate.cpp#L10261-L10275)

The frozen 28 token IDs are unchanged. The first model Job must wait
for `READY 2048 stop`, send the sealed `GEN` request with a 16-token
output cap, preserve the streamed token IDs and terminal `DONE` line,
then close the owned Job. The visible body is expected to be exactly
`READY`. This tests the engine before comparing cache or drafting
settings on long inputs.

A transport double recognized the exact frozen bytes, returned two
synthetic tokens and received `QUIT`. Four controls verified that the
transaction rejects a different startup banner, an early EOF, a native
error line and a mismatched cold-input count. The five controls ran
in 0.844 s with a synthetic decoder. Model execution and native
token detokenization were outside the scope.
[Recorded pipe cases](2026-12-14-lfm3-invoice-format-admission-terminal.json)

The first transport check was superseded by the
[source-shaped Windows pipe control](2026-12-14-hotrod-qwen4-owned-literal-pipeline.md).
It handles the native `INFO`, cold prefill frames and emitted EOS while
keeping the same frozen request, command and tokenization.

## Reproduce the CPU layout witness

Compile the [witness](../experiments/strata/hotrod_native_layout_check.cpp)
with C++20 and the same MSVC dynamic runtime as the production build.
Link the production `expert_layout.cpp.obj`, `strata_kernels_cpu.lib`,
`ggml-cpu.lib`, `ggml-base.lib` and `advapi32.lib`. Pass the direct
pack directory and first GGUF shard. The first link attempt used the
compiler's default CRT and lacked the Registry imports. The corrected
`/MD` and `advapi32.lib` link and execution took **6.797 s** with
**206.39 MiB** peak Job commit. Its PE has no CUDA or cuBLAS imports.

The model header reports **10** QSA and **30** recurrent layers. The
expert manifest describes **16.875 GiB** of routed weights. This value
describes the complete byte layout. Process RAM, VRAM, cold disk reads,
KV allocation, first visible token and quality will come from the native
run. Keep the prior plan revisions and their receipts during that run.

The later [lookup I/O witness](2026-12-14-hotrod-qwen4-ple-io-witness.md)
loaded real table rows from the installed shards and compared the frozen
prompt's rows with ggml. It confirms lookup correctness in direct and
mapped modes before the native run.

The [runtime artifact audit](2026-12-14-hotrod-qwen4-runtime-artifact-audit.md)
then verified the installed executable, CUDA dependencies, direct pack
and first GGUF shard. It also pinned the exact runtime tokenizer.
