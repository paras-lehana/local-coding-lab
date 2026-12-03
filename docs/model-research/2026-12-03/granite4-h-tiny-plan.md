# Granite4.0-H-Tiny: conditional next architecture experiment

Status: source research only, not downloaded or inference-tested. This is M44
in the [50-checkpoint roster](../../../catalog/candidate-roster-50.json), not a
new tested model or a replacement recommendation. Current model reports and
unfinished checklists remain open. Researching this candidate does not retire
them or waive their live VS Code checks.

## Why it is relevant

The unresolved requirement is accurate use of linked instructions, current
files and long conversations. IBM describes instruction, document-grounded,
tool and code/FIM capabilities. Its different hybrid cache geometry provides a
useful capacity hypothesis after the recent Qwen coding and source-use defects.
Those publisher claims are not measured local GGUF quality. Hindi is absent
from IBM's supported-language list and must be exploratory here. This checkpoint
is text-only: native vision and image generation are not applicable.
[Publisher card](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/blob/791e0d3d28c86e106c9b6e0b4cecdee0375b6124/README.md).

| Identity | Pin |
|---|---|
| Publisher | ibm-granite/granite-4.0-h-tiny, revision791e0d3d28c86e106c9b6e0b4cecdee0375b6124, Apache2.0 |
| Quant repository | ibm-granite/granite-4.0-h-tiny-GGUF, revision240a43d5efe7bdcfa4205b0019bb95e4cc6e5315 |
| First proposed artifact | granite-4.0-h-tiny-Q4_K_M.gguf,4,230,976,352bytes; expected SHA2565a38b08c441ae1adbafb1d2b8a7167e0d48734d83af68b268cefea1eec553dcd |
| Later precision arm | Q6_K,5,710,939,232bytes; expected SHA25608ba6d279731929c644683969324801dddd15cf1b2bd345e91311a4e5e988798 |
| Existing source inspected | llama.cpp4231b23dc2c46661d01157aac5245bdcf03ce4b1: granite-hybrid.cpp, GraniteHybridModel converter, hybrid/recurrent allocation and hparam formulas |

Artifact bytes/hashes are retained remote metadata, not a local payload check.
The observed publisher revision does not establish the quant's exact conversion
input revision. Verify actual GGUF headers/tensors/templates before a native
profile; do not reuse a Qwen graph approval for a different architecture.
[Quant snapshot](https://huggingface.co/ibm-granite/granite-4.0-h-tiny-GGUF/tree/240a43d5efe7bdcfa4205b0019bb95e4cc6e5315).

## Cache forecast and its limits

The pinned configuration has40blocks, with attention at zero-based5/15/25/35
and36Mamba2blocks. Four KV heads of128 give8192bytes per token for f16K+V
across attention layers. The source-derived single F32 recurrent row is
58,060,800bytes, approximately55.37MiB, separate from attention precision.
[IBM configuration](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/blob/791e0d3d28c86e106c9b6e0b4cecdee0375b6124/config.json).

| Context capacity | f16 attention MiB | f16 attention + one recurrent row MiB | q8 attention + one recurrent row MiB, conditional |
|---:|---:|---:|---:|
|2048|16|71.37|63.87|
|4096|32|87.37|72.37|
|16384|128|183.37|123.37|
|32768|256|311.37|191.37|
|65536|512|567.37|327.37|
|131072|1024|1079.37|599.37|

q8 includes34/32block overhead and still requires actual runtime acceptance.
These are calculated capacities, excluding extra state/rollback rows, alignment,
compute buffers, mapped weights, backend/driver costs, controller and editor.
At16K this estimate is378.88MiB below Qwen3.5's512MiB attention +50.25MiB state;
it does not establish a process-commit reduction or better recall.

The latest approximately1.5GiB spare Windows commit leaves approximately0.5GiB
above the unchanged1GiB runtime stop before a new engine/editor allocation.
No native or IDE fit follows. Do not download on a presumed fit, reduce an old
gate, close owner apps or automatically retry a rejected launch. Free physical
RAM, spare commit and free VRAM are independent constraints.

Occupied sequence positions can increase within an already allocated cache;
resident/private bytes need not rise per token. A server context is not durable
document storage: clients must deliver the required history/files again after
unload. Logical counters, reserved buffers and physical residency need separate
evidence, including cold/reuse/edit/omission tests.

## Compatibility traps to test

- IBM config specifies131072positions. The inspected NoPE converter writes
  2**20context metadata. A loader label of1M would not prove trained/reliable1M
  recall. Do not add RoPE stretching to this NoPE checkpoint.
- IBM provides a separate Jinja template. The inspected local copy matches
  after CRLF/LF normalization, but raw hashes differ. The actual GGUF template
  is uninspected. Calibrate actual rendered tokens and server parsing.
- The inspected template has tools/documents and Granite role/XML delimiters,
  with no native thinking-effort switch. Do not inherit Qwen enable_thinking or
  advertise high/ultra support. Output budgets/planning prompts are separate
  controls. Prove normalized tool calls and returned-result follow-ups first.
- CPU0 in a CUDA runtime does not prove a CPU-only module set. Existing source
  supports this graph, but exact-artifact loading and live module identity are
  unqualified. More VRAM residency remains a separately admitted GPU experiment.

## Ordered checklist; nothing armed

| Order | Work | Completion evidence / current state |
|---:|---|---|
|1|Resolve current model disposition and capacity; select one candidate|Current expanded checklists incomplete; no retirement implied |
|2|Download pinned Q4; verify full artifact and independent graph/template contract|Not tried; remote hashes only |
|3|Native CPU2K/f16, mmap/no repack/no prefetch; cold/repeat hi64|Not tried; fresh capacity/events/ownership and actual module/allocation proof required |
|4|Actual tool/result round-trip and linked instruction/file workflow|Not tried; successful returned bytes, precedence, absent facts and grounded citations |
|5|Frozen common coding then useful full12 condition|Not tried; complete-source review followed by unchanged isolated grading; incomplete answers stay null |
|6|4K/16K/32K counted context ladder before larger rungs|Not tried; cold/reuse/middle edit/omitted history, beginning/middle/end facts, latency and separate memory measures |
|7|Matched f16/q8KV, Q4/Q6, then threads/batches and GPU residency|Not tried; one factor at a time when possible; no automatic accuracy or speed benefit |
|8|FIM plus Hindi/Hinglish/Unicode literal controls|Not tried; distinct completion versus chat tasks; no promised Hindi parity |
|9|Normal live VS Code greeting/file/code edit/freshness|Not tried; owned synthetic workspace, real selected identity/budgets, paired frontend/native admission; API health is insufficient |
|10|Complete standalone report, comparison/articles/config matrix/checklist|Pending actual trials; only then consider exact-file retirement |

The source-only private review is retained under the dated autonomous evidence
root: NOTE SHA2566052bbd2f435279eda53155738fc43f33afc3096a0edd8eba0f7969f201c77bb;
source pins99d683627ed508bde7df05271003029097612d4fc20d10f9d1f94941efa093a7.
Root read the pinned publisher config/template, relevant card sections and
existing loader/converter/allocation source. No Granite model/runtime/UI test
has run, and no new engine/controller/dependency is introduced by this plan.
