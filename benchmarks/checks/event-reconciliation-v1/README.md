# Event reconciliation checks

Send only the [frozen prompt](../../fixtures/event-reconciliation-v1/prompt.md)
as the user message. The prompt is the versioned-event task in the
[Nov 10 plan](../../../docs/tasks/2026-11-10-plan/2026-11-10-plan-v0.12.1.md#84-held-out-contract-b-versioned-event-reconciliation).
The grader, expected results and maintainer controls stay outside the model's
request and accessible files.

After a terminal reply, inspect the complete visible source. Save its exact
code to `candidate.py` in an ignored grading directory, alongside a copy of
`behavior_checks.py`. Record the format of the unchanged answer separately.
For the existing [isolated runner](../../../docs/grading.md), also include
`model_tests.py`. Use an empty file when the prompt did not require model tests.

The grader runs twelve behavior groups. Record passed and failed groups from
the `unittest` result. A behavior pass requires all twelve. The 24 seeded
batches and the small-set permutations count together as group 4. A missing
answer, an interrupted stream or a sandbox failure keeps its own disposition.

Run the trusted reference and deliberate defects with:

```powershell
python -B -m unittest discover -s tests -p test_event_reconciliation_fixture.py -v
```

The [preflight receipt](../../../reports/2026-12-14-event-reconciliation-fixture-preflight.json)
pins the prompt, checker, authored controls and compact tokenizer result.

The [Q4 tokenizer replay](../../../reports/2026-12-15-qwen3-q4-event-ready.md) verifies the
same prompt and token vector as Q8 and records the compact native case.

## Windows WASI grading

Save the selected reviewed answer bytes as `candidate.py` and record their
SHA-256 independently. The packet preparer embeds those exact bytes and the
frozen checker. It writes a fresh file for the guest and validates both
hashes. Keep the original answer and record its delivery format separately.
[WASI controls and output example](../../../reports/2026-12-15-event-wasi-packet-controls.md)

Use Windows Command Prompt, with the pinned Wasmtime executable and WASI
Python available at the paths shown. Substitute the recorded candidate hash.
Run these commands from the checkout, using an existing ignored run folder.

```bat
py -3 -B scripts\prepare_event_reconciliation_wasi.py --candidate local-data\my-run\candidate.py --candidate-sha256 REVIEWED_SHA256 --output local-data\my-run\event-grade.stdin
E:\llm\tools\wasi-grade-probe-20261213\wasmtime.exe run -C compiler=winch -C cache=n -C parallel-compilation=n -W max-memory-size=134217728 -W fuel=3900000000 -W timeout=8s -S inherit-env=n -S inherit-network=n -S tcp=n -S udp=n -S threads=n E:\llm\tools\wasi-grade-probe-20261213\python-3.12.0.wasm -I -B - < local-data\my-run\event-grade.stdin
```

The campaign runs this command inside a bounded host Job and logs the
process receipt. A successful guest returns the per-group verdicts, both
source hashes and whether the candidate wrote to the console. A load error
or incomplete group execution returns an unscored disposition. Preserve
timeouts and launcher failures alongside the grade.
