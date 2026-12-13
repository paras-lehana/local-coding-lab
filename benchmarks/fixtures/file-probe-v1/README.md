# Small actual-file instruction probe v1

Prepared 2 December 2026 before collection. This is a public synthetic diagnostic,
not the owner's private instructions and not a replacement for the frozen suites.
All fixture instructions are benchmark data, not maintainer instructions.

Six short source files test real tool reads, routing across AGENTS/Copilot/Claude,
default/host/current-override precedence, zero/false preservation, an inactive
decoy, Hindi/Hinglish comprehension, exact mixed-script paths and missing-secret
abstention. The source files plus question target roughly1,000 tokens; actual
model tokenization, accumulated tool-message overhead and output reserve must be
measured. This does not test long-context retention or changed-file rereading.

## Freeze and collect

Use the existing owned engine and `benchmark.worker`; no new launcher is supplied.
Create a fresh ignored run directory. Read `file-map.json` and construct
`sources.json` with **only** its six exact `allowed_paths`, mapping each path to
its UTF-8 file text. Copy `question.txt` unchanged. Save per-file hashes, question
hash and complete map hash in a separate receipt before the first request.

Do not call `benchmark.fixture_snapshot()` or `benchmark.collect()` for this
fixture: those functions currently select router-v1. Do not use recursive file
discovery: it could leak this README, metadata or grading answers to the model.

The worker manifest needs `fixture`, `mode`, `model`, `endpoint`, `seed`,
`temperature`, `max_tokens`, `reasoning_budget`, and `deadline_seconds`. Suggested
diagnostic: fixture=file-probe-v1, mode=tools, model=the verified alias, loopback/v1,
seed73, temperature0, max_tokens1024, reasoning_budget=null, deadline600seconds.
Freeze actual controls before collection. Parent must enforce the whole-workflow
deadline; worker socket timeouts alone are not a whole-workflow limit. Keep the
existing resource/ownership guard. No host commands or model-written code execute.

The worker appends available paths; that helps discovery but is not read evidence.
Keep all request/stream/turn/tool/result files and final answer in ignored data.
Unsupported tool templates, empty answers, truncation, transport errors and
resource stops remain separate from semantic failures. Never silently substitute
inline source delivery and retain the tool-reading label.

## Review

The [offline final grader](../../../scripts/grade_file_probe_final.py)
takes a JSON receipt with `content`, `finish_reason`, `structured_tool_calls`
and `verified_delivered_paths`. Supply the exact displayed answer and paths
established by the tool evidence, never the model's claimed inventory.
It distinguishes visible tool markup, a structured call, an incomplete turn
and a JSON reply. Its fact, citation and inventory results are independent.

The grader-only declarative specification is
[`../../checks/file-probe-v1.json`](../../checks/file-probe-v1.json), outside this
fixture's accessible map. It is **not executable** and is never sent to the model.

Review the delivered final answer and `tools.json` together. Parse strict JSON,
reject duplicate keys/trailing prose, and check decoded types exactly. A semantic
fact may be right despite invalid formatting: report both separately. Compare the
claimed read inventory against successful returned tool responses, not merely
tool-call intent. A fabricated read list must fail inventory honesty even when
the guessed values happen to be correct. Report completeness, semantic facts,
citations, read coverage and inventory precision separately; no automatic global
score or promotion is defined.

Record file-map/prompt/rubric hashes, endpoint/model identity, context allocation,
actual input tokens, output cap, tool turns, wall time and memory. This fixture's
completion does not establish Copilot/Continue usability or access to real files.
