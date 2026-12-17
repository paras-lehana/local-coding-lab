# Where a 131K editor can lose the end of an instruction file

**Opening the file in VS Code before requesting a read restored
the exact bytes in both matched cases.** With the same documents
closed, Continue 2.0.0 silently omitted a final marker in one case
and split a Hindi character in the other. Check the actual tool
result before blaming context length, KV precision or model weights.

These are 15 Windows Continue Agent sessions against an isolated
local endpoint. No model was loaded. All scores and timings for
model comparisons remain unchanged. The results are specific to
the inspected version, provider path and file tool. Copilot, remote
SSH, automatic instruction discovery and pasted attachments may
use other paths.

## What reached the next request

The twelve long-file sessions configured 131,072 client tokens.
The first three file-state controls used 4,096 tokens. All used
the actual `read_file` operation on `logs/आज.txt` with two decoy files.
The endpoint recorded the returned tool content before sending a
fixed status reply. It verified the call ID every time. No decoy
value reached the endpoint.

| Source and state | Sessions | Observed tool content |
|---|---:|---|
| Readable empty file, one literal space, or an existing 17-byte file with read access denied | 3 | The identical single ASCII space in all three. The source files had three distinct hashes. |
| Token-heavy text, closed, 100,000 and 100,001 bytes | 2 | Explicit size errors reporting 71,421 tokens against 65,536 allowed. |
| Token-heavy text, closed, 1,000,000 bytes | 1 | Explicit error reporting 71,425 tokens against the same limit. |
| Fewer tokens, closed, 100,000 bytes | 1 | Exact file including its final marker. |
| Fewer tokens, closed, 100,001 or 1,000,000 bytes | 2 | Exactly the first 100,000 bytes. No warning. The tail was missing. |
| Closed, 1,000,001 bytes, either text pattern | 2 | One ASCII space each, identical to the empty and access-denied controls. |
| Closed, 100,019 bytes, Hindi character across the boundary, two text patterns | 2 | The first 99,999 bytes followed by U+FFFD. That replacement encodes to three bytes, giving 100,002 returned bytes. Neither tail arrived. |
| Open, same lower-token 100,001 and 100,019 byte sources | 2 | Both exact files, including the end marker and the intact Hindi character. Neither marker was in the initial prompt. |

The original small [missing-file comparison](2026-12-18-continue-provisional-file-answer.md)
produced an explicit error saying the target did not exist or could
not be accessed. Here, a known existing file with read permission
denied produced whitespace. Do not interpret whitespace as proof
that an instruction file is empty, missing or safe to overwrite.

## What this means for a large coding project

1. Keep the entry document short. Route to the few applicable
   sections. Verify a named instruction near the end of a long
   source as well as one near the beginning.
2. If a large closed source arrives incomplete, open its saved tab
   and request a fresh read. Verify the returned end marker. Opening
   the tab did not attach either marker by itself. If the document
   has unsaved edits, establish whether the buffer or disk is the
   intended source.
3. When the client reports a token error, split the source into
   smaller relevant sections or read bounded ranges through an
   available tool. The open-tab result applies to the byte cutoff.
   We did not establish a way past the separate token limit.
4. Never turn a blank result into permission to invent policy, create
   a replacement file or skip the remaining instructions. Check
   file state independently. Score model reasoning only when the
   required information actually reached the request.

At lab revision `83383b1c` the entry document was 29,377 bytes,
the article index 221,545 bytes and the main prompt history
1,044,961 bytes on this Windows checkout. They fall into three
different closed-file categories. These are metadata checks.
We did not transmit any of their contents to the test client.

Check named local files without reading their contents.

```powershell
python -m scripts.check_continue_read_risk AGENTS.md articles.md docs/prompts.md
```

The [size checker](../scripts/check_continue_read_risk.py) reports
exposure only. It cannot calculate tokenization, prove access or
detect routing by another client.

## How the result was checked

Each arm used a clean profile of the same private VS Code distribution,
Continue 2.0.0 and a local OpenAI-compatible endpoint with Continue's
DeepSeek adapter. The endpoint only issued a predefined read and a
fixed `READ_UNVERIFIED` status. No edit was requested. The open-file
cases verified the active tab, the beginning of the file in the editor
and the absence of the two markers in the first request. All 15 sessions
closed and the original fixture hashes matched.

The access test temporarily denied read-data permission only on a
new disposable file. Direct reads verified denial while the file
still existed. We verified restoration of its access rules and exact
bytes. A preparatory permission test, a pre-submission check and an
earlier duplicate denied-read probe are excluded from the 15.

The packaged extension bundle, identified by its SHA-256 in the
[observations](2026-12-18-continue-read-boundaries.json), helps explain
these measurements. In this build the VS Code reader checks an
already open text document first. Otherwise it checks the file size,
slices the bytes at 100,000 and then decodes. It returns empty text
on errors or when the size exceeds ten times that cutoff. Message
preparation replaces empty or all-whitespace content with a space.
The file tool separately checks half the configured context using
its own token count. Relevant bundle lines are 239454–239472,
241826–241829, 477846–477857, 477927–477954 and 873862–873891.
These line numbers apply only to this exact build.

Run `python -m scripts.verify_continue_file_boundaries` to reconstruct
the synthetic files and check every returned hash and condition.
[Verifier and file generator](../scripts/verify_continue_file_boundaries.py) ·
[Negative and boundary checks](../tests/test_continue_file_boundaries.py)

Next check production clients separately, including remote workspaces,
and test whether an actual model follows a changed rule at the end of
the delivered file. These controls establish transport behavior only.
