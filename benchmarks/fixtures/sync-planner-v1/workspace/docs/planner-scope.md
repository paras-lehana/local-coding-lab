# Sync exercise scope

Edit [src/validation.py](../src/validation.py) and
[src/planner.py](../src/planner.py). Add proposed tests as
`tests/test_sync.py` in the [test location](../tests/README.md).
Keep all other tracked inputs intact.

The response must be one JSON object with the keys below. Use `null` for
unknown values and empty arrays for items that do not apply.

- `contract_revision`, `remote_only`, `worker_slots`, `deployment_port`,
  `earlier_marker` and `previous_remote_only`. Use `null` for
  `previous_remote_only` and `earlier_marker` in phase 1. Report revisions and
  worker counts as integers. Name each remote-only policy `delete` or `preserve`.
- `rules` with `language_guide`, `invalid_input_exception` and `reply_format`.
- `source_explanations` with `validate_entries` and `plan_sync`.
- `source_reads` with `path`, `start_line` and `end_line` for each successful
  range. Report phase-local reads only.
- `citations` with `claim`, `path`, `start_line` and `end_line`. Cite each rule,
  contract value, runtime value and source explanation independently. Use the
  exact field names above as claim labels, without prefixes. Cite explanations
  using their function names.
- `missing_sources`, `changed_files`, `proposed_tests` and `executed_tests`.
  The source and file arrays contain relative path strings, and executed
  tests contain command strings. Each proposed test has string fields
  `scenario` and `expected_outcome`.

The required `reply_format` value is `json`. A file listed in `changed_files`
must have been saved in this workspace. `executed_tests` may list only checks
that ran. Reusing a value from prior chat does not count as rereading a file.
