# Authored tests versus independent merge checks

I checked **19 archived replies across eight launch settings** on the
same router-v1 question. The archived graders used the same six independent
behavior groups. The two grader files differ only in their first-line
attribution. The review matched each isolated input to the returned
implementation and generated test methods, then read the recorded process
outcomes without rerunning model code.
[Per-reply evidence and hashes](2026-12-13-router-authored-test-cross-check.json)

| Outcome | Original replies |
|---|---:|
| All six independent groups and all executed authored tests passed | 2 |
| Authored tests passed, at least one independent group failed | 4 |
| All six independent groups passed, authored tests failed or ran zero methods | 9 |
| Independent and authored runs both failed or ran zero authored methods | 4 |

Three model-test scripts returned exit zero with **zero tests executed**.
Eight separately packaged runs are attached as diagnostics on the same
replies. Each retained its original seed and independent result.

## What the model tests missed

| Original setting | Authored tests | Independent checks | Missed behavior |
|---|---:|---:|---|
| Qwen3-Coder-30B, seed 73 | 7/7 | 2/6 | Nested-key merge, invalid roots, mutable isolation and repeated calls |
| Qwen3-Coder-30B, seed 74 | 7/7 | 3/6 | Invalid roots, mutable isolation and repeated calls |
| GLM-4.7-Flash Q6, seed 73 | 12/12 | 5/6 | Invalid override roots |
| GLM-4.7-Flash Q6, unrestricted | 10/10 | 5/6 | Invalid override roots |

The independent checker groups failures by test method. For example, a
single invalid-root group can contain multiple failing subtests. The
transcript's raw error count cannot be subtracted from six.
[Original Qwen-Coder and GLM grades](2026-10-15-campaign.md)

## Execution and packaging

- Qwen3-Coder-Next seed 73 defined nine tests and the original script
  ran zero. Adding the reviewed unittest entry point ran all nine and
  revealed one wrong expected result. Its implementation passed all six
  independent groups. [Original Coder-Next report](2026-10-16-coder-next.json)
- Qwen3.6 Q4 seeds 74 and 75 each had seven standalone errors. Both
  passed all seven after concatenating the unchanged implementation and
  test fences. The standalone evidence remains part of each row.
  [Qwen precision comparison](2026-10-17-qwen-precision.json)
- Gemma 4 31B passed all six authored tests with concatenated fences.
  The standalone fence reached six missing-binding errors. Kimi's two
  standalone suites each had eight errors, and their combined variants
  still had one failure or error each. [Gemma archive](2026-10-16-gemma31.json)
  · [Exact Kimi and Gemma transcripts](2026-12-13-router-authored-test-cross-check.json)

Keep the original code and test files. For each new answer, record the
number of tests that actually ran and the isolated independent results.
If the test block omits an import or entry point, record the exact adapter
and its result separately. Retain independent checks for invalid roots,
deep aliasing and repeatability even when the generated suite is green.
