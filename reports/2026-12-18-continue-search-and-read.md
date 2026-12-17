# When Windows search misses a real instruction

**For known instructions, open the exact path first.** With the stock
Windows build of Continue 2.0.0, search found a match in **3 of 10**
positive projects. A single change to the path separator in an isolated
copy raised this to **8 of 10**. Both versions missed the two rules in
hidden directories. A direct request for the first two lines delivered
the exact editor text in **22 of 22** sessions, including the two cases
with a change that had never been saved. This is a test of the client.
The prompt supplied the target path. No model chose a tool or earned
points in this experiment.

## Eleven paired cases

Each row used a fresh workspace and profile per version. Counts show
the number of occurrences of `orbitrule=` passed back to the endpoint
by the search tool. The program count is the raw Windows search result
before either version formatted it. The last column covers **both**
direct reads of the designated file.

| Synthetic project | Program | Stock | Separator change | Direct read, lines 1–2 |
|---|---:|---:|---:|---|
| One match in `logs/आज.txt` | 1 | 0 | 1 | Exact Hindi text and value |
| Two separated matches | 2 | 2 | 2 | Exact opening rule |
| Same file with an unsaved change | 2 | 2 | 2 | Both returned the new working copy. Both searches returned old disk text. |
| Two different files called `rule.md` | 2 | 0 | 2 | Active policy only. The improved search also included the obsolete policy. |
| `docs/instructions/rule.md` | 1 | 0 | 1 | Exact visible rule |
| `.github/instructions/rule.md` | 0 | 0 | 0 | Exact hidden rule |
| `.claude/skills/verify/SKILL.md` | 0 | 0 | 0 | Exact hidden skill |
| Query absent from an existing file | 0 | 0 | 0 | Confirmed the different key |
| Changed value saved to disk | 1 | 0 | 1 | Both returned the saved change |
| Neither optional ignore file present | 1 | 0 | 1 | Exact. The program also produced a warning. |
| 50 matches in one long file | 50 | 19 | 19 | Exact opening rule. Both searches reported truncation. |

A search hit means some matching text arrived. It does not establish
that the text is current or authoritative. The missing-query control
returned the same empty-result message as both genuine hidden rules.

## Where the evidence disappeared

1. **The search returned text that the client discarded.** The pinned
   Windows executable emitted headings beginning with `.\` (a dot and
   a backslash). The formatter recognizes `./` or a separate `--`
   group marker. A single run of matches could therefore look empty.
   The three positive stock cases all had a group separator. Asking
   the same executable for `--path-separator /` recovered the five
   missing visible cases without changing the query or source.
2. **Some paths were never searched.** The program skipped hidden
   directories. Two extra command-line checks using `--hidden` in
   synthetic folders found the rules. That switch was absent from
   both client versions. Enabling it for a whole project could expose
   unrelated private files. Read approved paths individually instead.
3. **File versions differed.** In both unsaved cases search found
   `header-143` on disk. The explicit reader returned `buffer-725` from
   the open document. After the equivalent change was saved, the
   comparison search also found the new value.
4. **Search output had its own budget.** At 7,500 characters the
   formatter cut the result and added a warning. A context setting
   of 131,072 tokens did not change this limit. See the separate
   [whole-file and range comparison](2026-12-18-continue-line-ranges.md)
   for the hazards of a single-line or out-of-bounds citation.

## Test design and limitations

We used 22 real local Windows VS Code sessions and a scripted
loopback endpoint. The endpoint requested `grep_search` and then
`read_file_range` for a named two-line range. It returned a fixed
final marker. For each session we checked the three request hashes,
tool IDs and delivered text, final display, original disk content,
disposable process closure and unchanged incident history. No opening
request included the source markers. The unsaved changes were undone
in the disposable workspaces. No owner files or normal extension
installation were changed.

All 398 extension files were compared. Only one bundle in the test
copy changed. The experimental tools were enabled in the isolated
profiles for both arms. We replayed the bundled program 24 times
on the same saved fixtures with its two lines of context, ignore
settings and original 147 exclusion entries. These checks isolate
program output from client formatting. We excluded a fixture setup
failure before launch and a closed trial missing final display evidence
after a short-lived approval card disappeared. Fresh runs covered both.
The trial order was fixed. These are paired functional checks on this
build, with no timing claim or statistical estimate of failure rates.

The inspected local search handler explicitly rejects a remote
environment in this build. That is a source observation. Neither
Remote SSH nor Copilot was exercised here. The historical
[22 actual model conversations](2026-12-18-lantern-read-repetition.md)
used a different task and tool sequence. Their repeated reads cannot
be attributed to this formatter.

## Verify or reproduce

Run from the repository root with Python 3.11 or newer.

```powershell
python -m scripts.verify_continue_search
python -m unittest discover -s tests -p "test_continue_search.py"
```

The verifier rebuilds the synthetic files, possible filename orders,
group boundaries, truncation and expected content digests. It checks
the [normalized observations](2026-12-18-continue-search-and-read.json)
without a model, an editor or private transcripts. For a new comparison
on Windows, use a trusted copy of exactly the pinned build and an absent
destination outside the normal extension directories.

```powershell
python -m scripts.prepare_continue_search_comparison $pinnedExtensionFolder $newExtensionsDirectory
```

The [copy helper](../scripts/prepare_continue_search_comparison.py)
checks the package, bundle and ripgrep digests, rejects links and
existing destinations, and stops after creating the isolated copy.
It does not install, activate or launch anything. Use separate
disposable profiles and extension roots for each arm. Create the
[fixture](../scripts/verify_continue_search.py) contents as UTF-8
with LF, keep the dirty case open with the unsaved value and repeat
the two calls above. Inspect each returned tool message including the
path and version. The private desktop controller is not distributed.

## Action for the next model test

Resolve the named main instruction first, follow its allowed links and
check the actual returned lines against the intended revision. Keep
search as a discovery aid. Record a missing result, a denied read, an
empty file, an obsolete copy and a truncated response separately. If a
tool keeps returning identical content, check the path and intended
operation before enlarging the context window.
