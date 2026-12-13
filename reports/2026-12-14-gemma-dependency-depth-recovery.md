# Gemma 3 4B QAT dependency replay

The archived GPU35 QAT reply passed **2/4** complete cases and
preserved the caller's input in all four. Both long cases now have
clean verdicts. The other two verdicts come from the first isolated
review of the same response. [Exact replay evidence](2026-12-14-gemma-dependency-depth-recovery.json)

| Case | Verdict | Observation |
|---|---|---|
| Reverse dependency chain | Pass | Returned all 1,250 tasks in order in a separate 5.281 s guest |
| Wide frontier with duplicate prerequisites | Fail | Raised a false cycle from duplicate prerequisites |
| Unicode order and implied nodes | Fail | Returned six tasks in the wrong order |
| Disconnected cycle beside the long chain | Pass | Raised the required ValueError in a separate 5.512 s guest |

The earlier 3.9-billion-fuel guests emitted no verdict on the two deep
cases. This replay ran each in its own mount-free WASI guest with 7.8
billion fuel units and the prior eight-second timeout, 128 MiB guest
memory limit and host memory checks. The iterative and recursive
controls both exited normally. The native GPU35 setting belongs to the
original archived request. The replay did zero model inference.
[Initial cohort](2026-12-14-dependency-scale-archive.md)

All **17 archived replies** now have complete supplemental verdicts.
Gemma's **54/64** original frozen checks and the short-case results retain
their earlier evidence. The matrix adds the two deep verdicts and three
four-case totals to the existing Gemma configuration. [Adoption receipt](2026-12-14-gemma-dependency-matrix-adoption.json)
