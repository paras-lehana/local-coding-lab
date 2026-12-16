# Qwen3 Q8 single-read cue in the two-phase sync planner

The prior 16K read-only opener proposed two `read_file` calls in one turn.
The strict collector rejected both. The new arm kept the one-tool catalog,
binary, slot, seed, and output allowance. Only the opening system message
received a short instruction to issue one read and wait for its result.
The first input rose from **318 to 344 tokens**. It sent one valid read
of `CLAUDE.md` lines 1?10.

| Phase | Native input tokens per turn | Reads delivered | Code saves | Final format |
|---|---|---|---:|---|
| Before the rule change | 344 / 711 | `CLAUDE.md`, lines 1?10 | 0 | Prose, failed JSON |
| After the rule change | 1,041 / 1,359 | `CLAUDE.md`, lines 1?10 | 0 | Prose, failed JSON |

Both phases produced terminal responses. The revised `docs/current-contract.md`
and `docs/runtime.md` were never read. `src/planner.py` and
`src/validation.py` matched their before-state hashes in both phase archives.
The source verifier confirmed the replies did not parse as JSON. There was
no saved implementation available to grade. The owned Job closed empty with
unchanged Windows event history, and the weighted process resumed sampling.

The cue repaired the immediate tool sequencing error. File traversal,
changed-policy reasoning and correct saves remain open for this profile.
[Exact native witnesses](2026-12-16-qwen3-q8-sixteen-k-single-read-cue-native.json)
? [Previous read-only failure](2026-12-16-qwen3-q8-sync-16k-read-opening-native.json)

The ledger records this as one diagnostic workflow backed by four native
requests, all with the original model and same source fixture. The saved
edit and two-phase coding verdict remain incomplete.
[Canonical workflow adoption](2026-12-16-qwen3-q8-sixteen-k-single-read-cue-adoption.json)
