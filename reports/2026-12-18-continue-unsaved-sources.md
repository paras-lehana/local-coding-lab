# Which version of a file reaches Continue?

**Continue 2.0.0 read unsaved text from the open VS Code tab.**
It sent the full unsaved value on both the short and the long
nonempty test. In all six sessions, the opening request contained
none of the file markers. Keep a file open if needed, then explicitly
request a read. For an edit that must reflect committed instructions,
first check for unsaved changes and confirm which version is intended.

## What reached the local endpoint

The same Hindi path was used throughout. The original and edited
headers had identical byte lengths. The table compares exact SHA-256
digests with both the saved file and the expected editor document.
Each case used a fresh disposable VS Code profile.

| Action before the read | Saved bytes | Editor bytes | Tool bytes | What came back |
|---|---:|---:|---:|---|
| Open the original | 50 | 50 | 50 | Original, matching both |
| Change the header and leave unsaved | 50 | 50 | 50 | New header from the editor |
| Change the header and undo | 50 | 50 | 50 | Original again |
| Change the header and save | 50 | 50 | 50 | New header, matching both |
| Edit the long document without saving | 100,042 | 100,042 | 100,042 | New header and complete Hindi ending |
| Select all and erase without saving | 50 | 0 | 1 | A single ASCII space |

The unchanged and undone responses had identical content hashes.
The short unsaved and saved responses also matched one another.
Comparing byte counts alone would have missed the content change.

**The blank case matters.** Erasing an open document left the original
50 bytes intact on disk. The provider sent one space. In the
[previous checks](2026-12-18-continue-read-boundaries.md), an empty
file, a file containing one space and a denied read also produced
one space. A blank tool result alone cannot support a conclusion
about whether a project has instructions.

## How we checked

- We set the test client to 131,072 tokens and turned off automatic
  saving in the disposable workspace. We opened `logs/आज.txt`
  and confirmed the requested tab, visible header and initial disk hash.
  Each edit used the test tab and a scoped editor connection.
  The saved case wrote only the disposable file.
- We recorded the dirty indicator, visible markers and disk digest
  before and after the interaction. The local endpoint received the
  initial message, replayed a fixed file call and captured the
  subsequent tool content. We matched the call ID, checked for two
  decoys and withheld the obsolete preliminary text. A fixed final
  message marked the result unverified.
- Every initially unsaved change still pending after the read was
  undone and verified before teardown. Every test window and local
  receiver closed. The monitored event history remained unchanged.
  The check used no inference and produced no new model scores.
- The client exercised one local provider path on Windows. Results
  for Remote SSH, Copilot, alternative extensions and models that
  choose their own tools remain open. We collected a single observation
  for each state. The larger source was sparse and did not hit the
  separate token limit observed in the earlier dense inputs.

[Six receipts](2026-12-18-continue-unsaved-sources.json) ·
[Independent byte checks](../scripts/verify_continue_unsaved_sources.py) ·
[Regression tests](../tests/test_continue_unsaved_sources.py)

Run `python scripts/verify_continue_unsaved_sources.py` from the
repository root. It recreates the synthetic inputs and expected
provider content, checks each digest and compares the client build
against the earlier study. It does not start VS Code. Private
editor profiles and raw request bodies remain outside the repository.
