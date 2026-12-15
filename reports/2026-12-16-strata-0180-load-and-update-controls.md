# Strata 0.2.31 — Qwen4 load, update, and download planning

The checksum-verified Windows Control 0.1.80 package reproduced the
release's Qwen4 Compact loading fix. The identical fixture had an
existing engine path, the model and lookup filenames, `--max-ctx
131072`, and INT8 KV. Both Control versions reported the fixture as
ready. Control 0.1.79 returned a null context, and Control 0.1.80
returned **131,072**. Passing the actual records into the new app's
decision function reproduced setup for the old record and direct load
for the new record when the displayed settings matched. A real context,
KV or loop change selected setup. A missing engine made the new record
unready. [Upstream release](https://github.com/Niko1221/Strata/releases/tag/v0.2.31)
· [Exact evidence](2026-12-16-strata-0180-load-and-update-controls.json)

| Control | Result |
|---|---|
| Publisher Python tests | **32/32** passed. Includes context aliases, valid older installs, tokenizer recovery, engine-first update ordering, disk-reserve checks and rollback. |
| App route checks | **7/7** passed. Six publisher test groups ran through Node's native TypeScript loader. The seventh used the actual old and new Control records and exercised the missing-engine record. |
| Engine inventory fixtures | Verified, missing and integrity-rejected states were distinguished. An unexpected inventory read error still leaves `engine_usable: true`. |
| Download preview fixture | The model's estimated download stayed at **0 GB** while the separately listed engine offered about **0.91 GB**. This is a mock inventory size and varies by signed package. |

The checked release ZIP was **63,731,451 bytes**. The fixture tests
used the release's own Rich/Textual packages and local, small temporary
files. The Python harness blocked external connection and child-process
calls. The owned test Jobs closed and the largest used 100,036,608
bytes of Job commit. Engine availability in the actual benchmark must
still come from the installed engine's inventory and integrity check.
The new app route and updater were exercised through their functions.
Actual desktop clicks, a populated model load, file-grounded coding and
throughput still require the weighted run. [Earlier inventory behavior](2026-12-14-strata-plan-package-integrity-controls.json)

The first run of the publisher suite had one dependency error when
Rich was absent from the selected extraction. The fresh run used the
dependencies in the same verified release and passed the unchanged
tests. No model files were fetched and no GPU process was started.

The owned Windows observer continued sampling throughout preparation.
At the report seal it was live after **154** samples with no native
dispatch in that window. Available RAM was **3.72 GiB**, and available
commit was **6.67 GiB**. The process inventory found no idle lab model
to release, so desktop applications stayed open.
Keep Qwen4 and LFM3 first when they reach weighted admission.
[Current serial queue](2026-12-15-qwen35-event-answer-budget-followup.md)
