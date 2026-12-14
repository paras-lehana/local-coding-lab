# Frozen coding tasks and checks

`suite.py` is the byte-identical public copy of the locally authored
12 October 2026 synthetic coding suite. Its SHA256 is
`d69a90527dc9939d32c7a7751bb080064fcc24acfeeef97ab8c1fada84bceea5`
(20,467 bytes, UTF-8, LF line endings). It contains twelve task prompts plus
the original Python and SQLite checks. This file is not an all-language
grading runner. The adjacent `evaluate.py` and `evaluate_js.cjs` preserve
the original evaluator implementations, now packaged with the fixture.

| File | SHA256 |
|---|---|
| `evaluate.py` | `bf64b9d20732ba3dba8caf4a48012fad0d77719d5b44058790077b1738dd217c` |
| `evaluate_js.cjs` | `8d82f5384f037ead61b9f3dd69db3ac07622059146905480ca83f49a019e19c2` |

The Python copy is the established12October evaluator. The JavaScript copy is
the shared local-LLM skill's evaluator with its established TypeScript compiler
environment override; its JavaScript checks are unchanged. Legacy formatting
is retained for exact identity. The JavaScript source has CRLF line endings;
the local `.gitattributes` disables conversion for that file so Git clones keep
its frozen hash. Do not run either evaluator directly on the
ordinary host with generated answers. Use the reviewed, isolated
[four-task workflow](../../../experiments/coding/README.md).

The entire source was reviewed before publication. It contains synthetic
algorithms, cache, parser, inventory, money, SQL and JavaScript/TypeScript
contracts, with no credentials, owner files or private repository data.
Keep its bytes unchanged: changing a frozen check or question requires a
separate version and cohort, not an update to historical results.

`scripts/run_coding_candidate.py` uses this repository-relative default and
verifies its full hash. Its static reader selects only literal `TASKS` entries;
the existing collector imports the trusted pinned fixture but sends only each
selected task's `prompt` to the model. Do not include this file, its checks or
this README in a model-facing source map. These are public frozen questions,
not a claim of secret held-out evaluation.

Collection does not run these checks or execute model answers. Completed
answers require source review followed by the isolated process described in
[the grading guide](../../../docs/grading.md). Preserve partial answers as
unscored. The default four-question Dhir screen and its output budget form a
separate diagnostic cohort; they are not a complete twelve-task result.

The separate [TTL clock-boundary module](ttl_clock_boundaries.py) checks
fractional ticks, exact large-integer expiry, eviction and replacement
on reviewed implementations in the isolated Python guest.
[Example results and controls](../../../reports/2026-12-14-ttl-clock-boundaries.md)

## Reapplying JavaScript settings

The [six application checks](merge_reapplication.js) supplement the frozen
`js_merge` prompt. Keep the original score and record the supplemental
verdicts separately. Use the exact reviewed source from a terminal reply.
Each selected check runs in its own bounded QuickJS context. An interruption
or guest failure leaves that assertion unscored.

With the pinned QuickJS 0.32.0 packages installed, pass the
[standalone bridge](../../../experiments/coding/merge_reapplication_quickjs.cjs)
a JSON packet containing `fixture` (the check source as a string), `setup`
(the `js_merge` evaluator's guest setup string), `labels` (the selected check
names), and `arms` (deployment names mapped to reviewed source strings).
The second argument points to the installs' `node_modules` directory. The
campaign runs the bridge in a bounded host Job and keeps the exact packet and
JSON Lines output in ignored local storage.
[Validated packet and all verdicts](../../../reports/2026-12-15-js-merge-reapplication.md)
