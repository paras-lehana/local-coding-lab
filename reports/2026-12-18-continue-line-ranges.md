# Continue can read past the cutoff and still cite the wrong line

**On Windows, the experimental line reader recovered the Hindi ending
of a closed file that a whole-file call had cut short.** It also
returned the final real line when we asked for a line that did not
exist. Verify the requested line numbers against the intended source
before trusting a citation.

We used Continue 2.0.0 with 131,072 client tokens in twelve isolated
VS Code sessions. All twelve used experimental tools in the test profile.
Nine calls requested explicit line ranges and three requested whole
files. A loopback endpoint sent a fixed tool call and inspected the
returned content. No model was loaded. None of these tests measure
whether a model would choose the right tool.

## Results

| File and state | Tool and one-based lines | Actual returned bytes | What arrived |
|---|---|---:|---|
| 100,041 bytes of repetitive text, closed | Whole file | 100,000 | Silent prefix, final marker missing |
| Same repetitive file, closed | 3–4 | 31 | Both late lines exact, including the Hindi ending |
| 100,041 bytes of numbered lines, closed | Whole file | 186 | Explicit rejection, 99,991 tokens reported against a 65,536-token limit |
| Same file, closed | 1–2 | 25 | Exact opening |
| Same file, closed | 12,499–12,502 | 47 | All four lines exact, including the end |
| Same file, closed | 12,502 only | 24 | The full final line with an extra leading LF |
| Same file, open | 12,502 only | 24 | Same extra LF |
| Same file, unsaved first line | 1–2 | 25 | The edited header and next line, exact |
| Three lines, closed | 3 only | 24 | The real final line plus leading LF |
| Same three lines | 4 only | 24 | The same result as line 3, despite line 4 being absent |
| 1,000,041 bytes, closed | Whole file | 1 | A single space |
| Same file, closed | 125,002 only | 24 | The actual final line plus leading LF |

**All four valid multi-line calls were byte-exact.** All four valid
single-line cases had one additional leading line feed. The ninth
range request was out of bounds. We used a file with no final
line terminator, so the fourth line was unambiguously absent. Raw
lengths and hashes are in the [twelve observations](2026-12-18-continue-line-ranges.json).

We also ran the citation checker on four actual responses. The four
lines crossing the cutoff were exact. It rejected the nonexistent
fourth line, the unsaved header compared against the disk revision,
and the additional newline on a single-line read.

## Why these tools differ

The pinned extension bundle has separate implementations. Its
whole-file tool uses an adapter with the closed-document size checks
measured in the [earlier comparison](2026-12-18-continue-read-boundaries.md).
The range helper reads the open document or uses VS Code's file
provider, decodes the content, then extracts lines. This can reduce
the amount sent to a model while still reading the full local source.

In this build the helper joins the requested lines before the last
one, inserts a newline and appends the final requested line. A
one-line request has no preceding lines to join. That explains the
extra newline. The final index is clamped to the last available
line. This explains why lines 3 and 4 returned identical content in
the three-line fixture. Neither response proves the requested line
number was valid.

## What to do in an instruction-heavy repository

1. Check the tools the client really offers. Our normal isolated
   configuration offered only `read_file` and `edit_existing_file`.
   The experimental profile also offered `read_file_range`, a repo map,
   directory view and codebase search. Only the two read tools were
   invoked. No production profile was changed.
2. Ask for a bounded group of lines that includes an identifiable
   heading and the applicable rule. Check the line count and the
   expected content using a trusted version. An [unsaved tab](2026-12-18-continue-unsaved-sources.md)
   can contain different text from the saved copy.
3. Preserve raw bytes. Extra whitespace matters in code and patches.
   A missing line, blank response or leading LF does not earn an
   exact match. A model that never received the source should be
   assessed separately from one that received and ignored it.

For the lab checkout at the time of the review, the shared instruction
router and experiments guide were under 100,000 bytes. The article
ledger, experiment index and task history exceeded that threshold.
The prompt history exceeded 1,000,000 bytes. These are metadata risks.
We did not submit those documents or any private code to a model.

## Verify a citation locally

Save the decoded tool content as raw UTF-8, preserving every newline.
Run the following at repository root with two explicitly selected files.

```powershell
python scripts/check_continue_span.py source.txt tool-result.txt 21 25
```

The [checker](../scripts/check_continue_span.py) compares one-based
inclusive lines, prints metadata only and returns 0 only for an exact
nonblank match. It treats LF as the line separator and keeps any CR
bytes in the source. A single extra leading LF is reported separately.
For an unsaved document supply the intended snapshot. Comparing a
different revision can produce a genuine mismatch. The command does
not guarantee provenance of the supplied files.

## Reproduction and limits

Each trial used a new profile, the same file name `logs/आज.txt` and
the same installed extension. Every request was checked against the
expected tool ID and decoys. No file marker appeared in the opening
request. Tests kept the target closed except in the two specified
rows. The unsaved edit was undone. All sessions closed with unchanged
event history. No credentials, global settings, model weights, owner
documents or production agent permissions were changed.

Run `python scripts/verify_continue_line_ranges.py` to reconstruct
the synthetic files, compare every expected and observed digest and
confirm the matched client versions. Run
`python -m unittest discover -s tests -p "test_continue_line_ranges.py"`
for [regression and rejection checks](../tests/test_continue_line_ranges.py).
These commands verify recorded observations. They do not drive the
editor. One measurement per case cannot establish a reliability
rate. Remote SSH, Copilot, other versions and native tool selection
still need separate checks.
