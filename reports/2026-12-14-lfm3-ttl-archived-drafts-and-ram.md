# LFM3 TTL/LRU drafts and a bounded Windows RAM trim

Eight archived requests used the same frozen TTL/LRU instructions.
Their original answers all reached an output limit or request deadline.
This replay checks exact, visibly closed Python blocks. It keeps each
unfinished original answer in its existing cohort.

| Deployment | Original stop | Closed visible fences | Syntax failures | First fence closed | Best executable draft |
|---|---|---:|---:|---:|---:|
| q6-1gib | deadline | 1 | 1 | 955.94 s | — |
| q4-1gib | deadline | 0 | 0 | — | — |
| qad-1gib | length | 0 | 0 | — | — |
| q6-2gib | length | 7 | 7 | 130.70 s | — |
| q4-4gib-off | length | 0 | 0 | — | — |
| q4-4gib-on | length | 0 | 0 | — | — |
| q4-publisher-2gib-off | length | 1 | 0 | 31.41 s | 4/34 |
| q4-publisher-2gib-on256 | length | 0 | 0 | — | — |

- Q6 at 1 and 2 GiB closed the same malformed draft first. At 2 GiB it
  closed about **825 seconds earlier**. The body includes prose inside
  its Python fence. Six later closed Q6 fences also failed syntax parsing.
- Q4 at the publisher sampler, thinking off, closed the only runnable
  draft at **31.407 s**. It passed all four invalid-constructor checks and
  failed all 30 operation traces. The cache returned None on a miss where
  the caller had supplied a distinct default.
- Q4 at 4 GiB with thinking on produced reasoning text and no visible
  answer. The Q4 and QAD 1 GiB streams each opened a visible fence and ran
  out of time or output before closing it.

The authored cache passed **34/34**, and the broken authored control
passed **0/34**. The executable archive ran in the same bounded, mount-
and network-free WASI guest. The Q6 1 GiB archive also retains the one
informational EventLog 6013 entry added between its event snapshots.

## RAM measurement

The RAM check applied Windows working-set trimming to three verified idle
lab observers. Their reported working sets dropped by a combined
**87.2 MiB** immediately, and all three process identities and
private commit readings matched. The two readings before trimming were
below the guest entry requirement, with the last at **3.337 GiB**.
Samples over the next nine seconds peaked at **3.404 GiB**. The draft
grader subsequently started at **3.460 GiB** available.
These readings include other concurrent Windows activity. LFM3 native
inference still requires **5.25 GiB** for its registered profiles.

[Exact stream, grade and memory evidence](2026-12-14-lfm3-ttl-archived-drafts-and-ram.json) ·
[Ledger adoption](2026-12-14-lfm3-ttl-draft-adoption.json) ·
[Windows working-set API](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-emptyworkingset)
