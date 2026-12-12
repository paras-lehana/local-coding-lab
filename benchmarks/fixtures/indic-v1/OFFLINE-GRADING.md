# Offline deterministic grading adapter

The new `scripts/grade_indic_v1.py` reads saved delivered answers. It sends no
requests and never compiles, imports or executes model-generated Python. This
extends the initial fixture README's declarative checks; code behavior remains
pending isolated review/execution, and translation remains pending human review.

Prepare a UTF-8 JSON receipt under a fresh ignored run directory:

```json
{
  "fixture_id": "indic-v1",
  "answers": {
    "INDIC-01-numerals": {
      "status": "complete",
      "answer": "the exact delivered final content, as a JSON string"
    },
    "INDIC-02-negation": {
      "status": "incomplete",
      "answer": "partial text retained as evidence, not scored"
    }
  }
}
```

The shown answer is a schema illustration, not a positive control. A record can
instead have `status: "infrastructure_error"`. Missing IDs remain unscored;
unknown IDs/statuses reject the receipt. Keep the original full stream separately.
The converter must not extract final-looking text from reasoning or repair JSON.
It is responsible for determining actual completion from the collector's receipt.

From the repository root, with the campaign interpreter and inference stopped:

```powershell
python scripts/grade_indic_v1.py --answers local-data/my-indic-run/answers.json --output local-data/my-indic-run/offline-grade.json
python -m unittest discover -s tests -p test_indic_grader.py
```

Existing output paths are refused. The report stores hashes of the input receipt,
questions, rubric and grader. Model identity/configuration/seed/timing stay in the
collection manifest; join using that run's exact receipt, not a model-name guess.
No external dependency is introduced.

Six deterministic cases are graded. JSON format, exact keys/types and semantic
values are reported separately. Format-invalid completed deterministic answers
fail the complete-case contract while semantic correctness stays ungraded; the
adapter does not extract a convenient JSON substring. Incomplete/missing/error
records are unscored. Boolean false cannot pass a numeric-zero type check.
Duplicate keys, NaN/Infinity, overflowed numbers and trailing content are rejected.

INDIC-06 receives only JSON/schema inspection and remains
`pending_isolated_execution`; even a valid code string has no syntax/behavior
grade. INDIC-08 receives schema and literal-name checks but remains
`pending_human_review`, including when all literal checks pass. The report is
therefore explicitly partial and never emits an eight-case accuracy percentage.
Human/isolated results must be separate evidence linked to the unchanged answer
hash; this adapter has no override that can turn them into fabricated passes.

## Command-copy punctuation diagnostic

Eleven archived INDIC-03 replies were scored on the original fixture. A
separate source review records whether the command retained the terminal
period from the prompt. A complete single Markdown fence can be inspected
as an inner diagnostic. The original JSON and exact-copy results stand.
[Archived review](../../../reports/2026-12-13-indic-command-and-translation-archive-review.json)

For a separately labeled follow-up, replace the single literal
`command: npm run type-check .` in the prompt with this wording.

```text
command between brackets (brackets are delimiters): [npm run type-check].
```

Keep the rest of the prompt, expected output, model profile, seed and
generation budget fixed. The prepared replacement prompt's UTF-8 SHA-256
is `2cfe1ae0a7172b1df96170cbaf81439bce36d8695e9e83f8cc180e3bfdbfebd5`.
Record the new prompt under its own condition. Compare raw JSON and exact
command, path and identifier fidelity.
