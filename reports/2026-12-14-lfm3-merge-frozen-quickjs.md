# Frozen JavaScript merge checks in QuickJS

LFM3 1.7B Q4_K_M returned two JavaScript alternatives for the frozen
merge request. Both are preserved in answer order. The same user
prompt also produced a reviewed Qwen4 35B Q4 response with one fenced
implementation. All three exact source extracts ran against the
original eight checks in separate QuickJS guests. [Exact source hashes,
runtime receipt and per-check results](2026-12-14-lfm3-merge-frozen-quickjs.json)

| Reviewed implementation | Frozen checks | Behavior |
|---|---:|---|
| LFM3 first alternative | 4/8 | Merged the basic nested case and handled object and primitive replacements. Returned aliases into the inputs and failed the recursive key-filtering checks. |
| LFM3 second alternative | 0/8 | Six cases raised a `ReferenceError` on `rightVal`. The other two exposed shallow copying or missing filtering. |
| Qwen4 reviewed implementation | 8/8 | Reproduced its earlier isolated Node result, including deep copying and recursive filtering. |
| Authored shallow-copy control | 3/8 | Failed both deep-copy controls and the nested merge. |

The archived LFM3 reply contained two code blocks, and the archived
Qwen4 reply contained one. Both failed the original source-only
format requirement. The LFM3 alternatives' earlier **4/9** and **0/9**
verdicts came from a separate ordinary-behavior suite. The experiment
matrix preserves both new alternative scores and displays the four
failures they agree on. [Prior nine-check and Node results](2026-12-10-lfm3-isolated-three-coding-finals.json)
· [Qwen4's original Node result](2026-12-10-three-model-isolated-coding-grades.json)
· [Matrix adoption](2026-12-14-lfm3-merge-quickjs-matrix-adoption.json)

The replay used the original evaluator's setup and merge assertions.
The QuickJS bridge ran each source in a fresh WASM guest with a 32 MiB
memory limit and an 800 ms guest deadline. The four arms finished in
**0.250 s** with a sampled peak of **65.36 MiB** of host working set.
The bridge supplied only the source and fixtures. Guest probes found
no bindings for filesystem reads, package loading, process access or
network fetch. The replay submitted zero model requests.

For this merge contract, use Qwen4's proven behavior as the comparison
baseline and keep source-only delivery as a separate requirement for
any saved edit.
