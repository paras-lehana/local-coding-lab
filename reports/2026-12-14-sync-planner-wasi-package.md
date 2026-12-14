# Sync-planner grading on the Windows WASI runtime

The pinned Wasmtime runtime ran the **exact frozen behavior grader** against
both authored sync-planner revisions. Phase one passed **11/11** groups
with a package-relative import. Phase two passed **1/1** with the legacy
flat import pointing to the same source module. Each phase also discovered
and ran one authored unittest case and one plain test function. Running the
old delete implementation against the revised preservation rule failed the
intended check. An empty test module produced a separate nonpassing result.
[Machine-readable evidence](2026-12-14-sync-planner-wasi-package.json)
· [Frozen benchmark](../benchmarks/checks/sync-planner-v1/README.md)

The code bytes traveled through stdin. The guest loaded its source modules
in memory and reused the trusted generated-test discovery. Both runs had
zero preopened directories and no inherited host network or environment.
The guest's attempts to inspect an unmapped root, open an unmapped file,
and create a socket failed. This is a Windows isolation control using
authored inputs. Weighted candidate grading and the Linux namespace launch
remain separate checks.

| Attempt | Individual host process cap | Total Windows Job cap | Peak Job usage | Outcome |
|---|---:|---:|---:|---|
| Initial | 256 MiB | 384 MiB | 276.09 MiB | A host allocator request for another 16 MiB failed. |
| Retry | 352 MiB | 384 MiB | 369.16 MiB | Same guest input and limits, all authored verdicts in 4.453 s. |

The retry retained the 128 MiB WASI memory limit, eight-second guest timeout
and fuel cap. The host entry observation increased from 3.35 to 3.45 GiB
available RAM. Both Windows Jobs closed and cleared their process trees.
The retry's peak individual process usage was 336.82 MiB.

A separate regression run hit `WinError 5` while publishing a new synthetic
workspace. Staging now retries the Windows sharing and access errors within
a 375 ms window and rechecks the destination before attempting the move.
The regression controls reproduce the transient error and verify that an
independently created destination survives untouched.

At 22:12 IST, the three weighted-queue observers and their launchers
reported a combined 177.90 MiB of working set, before accounting for
shared pages. Windows had 3.79 GiB available. Even freeing the whole
observed working set would leave several GiB of the 8.625 GiB Bolt entry
gap. The queue stayed live with the owner apps open. No model response or
rank changed in this check.
[Current run order](../docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md)
