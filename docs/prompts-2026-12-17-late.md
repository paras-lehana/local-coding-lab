# Local Coding Lab prompt log for late December 17

[Main prompt history](prompts.md)

## Cold replay and previous-answer formatting

17 December 2026, 23:33 IST.

### Original prompt

The owner asked for article-based tests, comparisons across quantizations,
accurate references to changing project files and continued work within
available memory. The same request prioritizes correctness and safe
memory recovery.

### Pre-flight context

Reviewed the December 17 plan, the previous Inkling editor receipts,
the protected file benchmark, the Qwen tool-order observation and
the monitored Windows history. The previous shared experiment update
is on main at `00121a48`. The last lab publication is `515d186e`.
Both remote heads were verified after publication.

### A. Business Summary

A 32-token limit did not prevent repeated reasoning. The cold 128
replay stopped before generating any answer. On the next compact
test, a previous answer affected whether a model checked a file
again. Keep Qwen4 as the reference on the distinct saved-edit task.

### B. Technical Summary

Both resource stops preserve the original inputs, measured host
floors and clean closure. The first 121-sample retry opened no
model. The [previous-answer builder](../scripts/protected_path_history_format.py)
holds prior JSON and the current prompt constant within a pair.
The [comparison reader](../scripts/compare_protected_path_history.py)
checks actual prompt hashes, supplied history, bound reads and
ungraded cases. Fifteen focused history tests passed. The full
suite passed 696 tests, six PowerShell files parsed, and the
public scan found no issues across 14,308 files. The staged check
verified 22 exact evidence blobs and 424 added links.

### C. User Pointer Status Table

| Request | Status | Evidence |
|---|---|---|
| Try the larger reasoning budget | Interrupted | [Inkling prefill stop](../reports/2026-12-17-inkling32-lantern-final-request-cap128.md) with the same 1,781-token prompt. |
| Compare settings for real file work | Partial | [First Q4 and Q6 results](../reports/2026-12-17-qwen35-0p8b-prior-answer-format-initial.md) from a controlled file tool. No additional editor score. |
| Preserve every attempt and progress autonomously | Updated | [2,942 entries](experiment-matrix.md) with the two resource stops. The next fresh Q6 profile checks a larger starting reserve. |

### D. Additional Findings

The idle Ollama service held no model. The first watcher saw host
memory fall below 2 GiB without any lab engine. An unrelated
background launcher still had I/O. No application was trimmed or
closed during these checks.

### E. Pending and Deferred Items

| Item | Status | Next check |
|---|---|---|
| Q6 fourth case | Interrupted | Repeat in a clean Job. Omit the interrupted set from the matched comparison. |
| Matched 48 cases | Open | Continue Q6, Q8, the changed prior marker and mandatory read conditions. |
| Larger editor profiles and Tandem | Open | [Latest plan](tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#current-position) retains separate memory gates. |

### F. Recommendations

Keep a verified read for mutable instructions. Preserve Markdown
and avoid copying a stale value into provisional or final replies.

### G. Manager Copy Block

```text
What's done

We have published measurements from three real VS Code sessions with Inkling. Reusing prior model state cut the time for three matched follow-up calls by about 80 percent. A larger context preserved the original question, but the assistant still failed to finish in twenty minutes.

In the next comparison, a compact Qwen model correctly checked a changed and a deleted file when the previous answer was plain JSON. When that same answer appeared inside a code block, it copied the old value both times. Another version repeated that mistake on three completed cases. Two separate tests stopped because the PC was short on available memory. Neither received a quality score.

Suggested next steps

Keep Qwen4 as the current coding reference. Require a verified current file read before acting on a rule that may have changed. Finish the matched Qwen tests with another previous value, then check whether the stronger reading policy also improves real editor sessions.
```
