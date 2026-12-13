# Dhir2B Q4: measured Hindi/Hinglish CPU diagnostic

**13 December ? CPU stock and no-repack replay.** Both Q4 CPU4K
profiles completed all twelve requests. Omitting repack improved
median decode from 11.79 to 12.64 tok/s, with seven shorter paired
completions and zero full passes in either profile.
[Matched native settings and stream timings](../../../reports/2026-12-13-frozen-coding-visible-delivery.md)

**13 December ? separate Dhir's missed files from answer delivery.**
The archived Q4 run received five of six exact source files and stopped
with invalid JSON. Its earlier manual review recorded three correct facts.
Q8 received all six and exhausted the 4K slot before a final. Use the two
outcomes as separate controls when testing more context.
[Verified route and output dispositions](../../../reports/2026-12-13-six-file-archived-fact-and-citation-errors.md)

**13 December archive comparison.** The same Hindi translation prompt produced
strict JSON and all six rubric passes on Dhir 2B Q4 CPU and GPU. Its
Q8 CPU run passed all six meaning checks inside Markdown and failed the
raw JSON contract. This is one recorded case per profile.
[Exact reply bindings and Codex review](../../../reports/2026-12-13-indic-translation-rubric-archive-extension.json)

**12 December · matched Q4 coding results adopted.** The stock and no-repack runs completed all twelve frozen responses and each passed **0/12** complete tasks after isolated grading. The matrix retains both deliveries and grades as separate attempts, including the JavaScript compile/load failure and its unrun behavior vector. [Full matched evidence](../../../reports/2026-12-12-gpt-oss-dhir-passive-handoff-and-ledger-recovery.json) · [Canonical adoption](../../../reports/2026-12-12-dhir-full12-pair-canonical-adoption.json)

Dhir completed all eight short questions quickly, but **passed only2/6 exact
deterministic contracts**. Its proposed Python fix passed5/9 independent behavior
vectors and retained the central false-value bug. The translation passed6/6 rubric
items in a **Codex AI review**, not a native-speaker or human validation. These
separate denominators must not be presented as perfect accuracy or a full coding
benchmark score. No promotion is warranted from this run.

[Sanitized measurements, configuration and evidence hashes](../../../reports/2026-12-02-dhir-q4-indic.json)
come from `dhir-q4-cpu4k-indic-c` on2December2026,22:32IST. Raw requests, streams,
answers and isolation receipts remain in that run's ignored `local-data` folder.
The earlier `a`/`b` launch attempts are separate controller evidence, not model
quality results or additional samples in this report.

## Why this model and configuration

This was a compact Hindi/Hinglish and publisher-runtime compatibility control,
not an assumption that a2B model would replace the larger coding candidates.
The artifact is `zenteiq-ai/Dhir-2B-GGUF`, revision
`47ec37e770738564032c7216d0223a2d349ef792`, `Dhir-2B-Q4_K_M.gguf`,
1,286,077,216bytes, Apache2.0; SHA256 is
`c3c36fe99e06fc768eac5a441359785188d6be621f5beb7b5b12a0b55a57dfeb`.

The runtime is the publisher's `zenteiq-research/llama.cpp` at
`4e70a3aa6f6f3511aff4985b4e45c1f88929651c`, built for **CPU only**. The profile
uses zero GPU layers, four CPU threads,4096total context, CPU f16K/V, native
`nothink` template, no context shift, one slot and batch/microbatch128. No
verified high/xhigh thinking control was used. The JSON report preserves full
effective server arguments, profile identity and binary hashes.

Every question used an independent user message, T0, seed73,1024output-token
allowance and600second outer request cap. All eight reported zero reused prompt
tokens with `cache_prompt=false`. Actual inputs were only79–190tokens: this
does **not** test4K,16K or long instruction context.

## Results by question

| Question | Result | Observed behavior |
|---|---|---|
| Devanagari numbers | Pass | Correct ASCII leading-zero ticket and numeric values |
| Negation | Format fail | Correct no-delete/checksum values, but prepends `JSON:`; automatic semantics remains ungraded |
| Exact identifiers/path | Fail | Not JSON and changes the Hindi path segment to `cache`; visible identifier and command are preserved |
| False/zero/null merge | Fail | Preserves false/zero/empty string but leaves null note instead of applying its default |
| Absent facts | Fail | Correctly leaves unknown port/region null; loses leading slash from `/healthz` |
| Bilingual Python fix | Format and behavior fail | Prose/fence instead of JSON; executed behavior5/9 |
| Inline priority/current facts | Pass | Correct active, overridden and obsolete values; no actual file tools were provided |
| Translation | Codex review pass | All6meaning/literal criteria pass; native-human review pending |

Five of eight answers satisfy the JSON-object format. The six deterministic
cases are01,02,03,04,05 and07; only01/07 pass the full exact contract. Formatting
and semantic findings remain separate. An answer can visibly understand negation
while failing an API consumer's required JSON format.

The proposed replacement was extracted unchanged from its sole Python fence:

```python
def read_limit(config):
    return config.get("limit", 5) or 5
```

Source review preceded execution. The existing WSL/bubblewrap runner verified
isolated network, hidden host homes/mounts and restricted resources. The independent
checker passed9/9 with a separately labelled positive control. Dhir's unchanged
code passed5/9, failing zero, false, empty string and empty list. **Missing and
None correctly return5**. Successful import establishes syntax here; it does not
fix behavior. No model-provided tests existed, and the required empty test
placeholder is explicitly recorded as “not supplied,” not a passing test suite.

## Speed and memory

| Measurement | Observed |
|---|---:|
| Controller load to readiness |8.750s |
| Cold / repeated greeting completion |0.703 /0.703s |
| Cold / repeated greeting first text |0.125 /0.109s |
| Eight question wall times |2.594–6.063s; median3.594s |
| Decode rate across these short answers |7.96–12.79t/s; median11.69 |
| Peak sampled process working set |2.497GiB |
| Peak sampled process private commit |1.351GiB |
| Minimum available system RAM / commit |8.416 /2.658GiB |

Working set includes resident mapped pages and differs from private commit. System
memory includes owner apps; its movement is not exclusively model allocation.
This CPU profile has no model CUDA offload, so desktop VRAM usage is not model
usage. There is no per-buffer KV growth measurement here. The controller records
an owned normal stop and no new monitored hardware event during this short run;
that is not a hardware-stability certification.

## Assessment and next comparison

The useful positives are responsive CPU chat, numeral extraction, basic inline
precedence and a good short translation. Exact file paths, schema compliance,
null/default handling and executable precision are weaknesses in this sample.
For the owner's instruction-heavy coding workflow, these defects matter more
than the short-response speed.

Compare Q8 under the same CPU/template/tasks before attributing any defect to
Q4. Independently qualify actual source-read/tool behavior. Real linked instruction
discovery, changed-file rereads, long context, additional seeds, editor integration
and a GPU comparison remain untested by this run. The coordinator separately
reported CUDA-build admission below its commit floor; that is a resource decision,
not a GPU model-quality failure. Owner applications were left open.

Validation performed: six-case offline grader; reviewed unchanged code in WSL
bubblewrap; positive-checker control; Codex translation rubric review; request,
response and answer hashes matched the collector. No generated code ran on the
Windows host. This report is a public development diagnostic, separate from the
frozen1200 and extended full coding scorecards.

The JSON preserves the automatic grader's initial `pending_isolated_execution`
field for case06 as stage provenance. The later `code_review` evidence records
the completed isolated execution; that earlier field is not current pending work.
