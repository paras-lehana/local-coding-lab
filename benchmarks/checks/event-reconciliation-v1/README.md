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
