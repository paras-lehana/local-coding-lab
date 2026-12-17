# Finding a late rule without a line number

**Five current sections arrived byte for byte. Three unsafe lookups
stopped before the implementation read.** Stock search supplied the
new numeric limit in zero of eight sessions. A small external helper
found the exact lines in one previously authorized Markdown file.
This is a client experiment with a programmed caller. The helper is
available in this repository and is separate from Continue.

[Evidence](2026-12-18-continue-locate-policy.json) · [Source generator](../scripts/lantern_section_cases.py) · [Locator](../scripts/locate_continue_section.py) · [Verifier](../scripts/verify_continue_discovery.py)

## What reached the caller

Windows VS Code 1.149.0 and Continue 2.0.0 ran in eight isolated
profiles. Each used one scripted loopback endpoint, experimental
range and search tools, disabled shell calls and an answer allowance
of 1,024 tokens. The request named the section and gave no line
numbers. Each sequence reread the root instructions, Copilot file
and Claude router, then asked `grep_search` for `Current retry timing`.
The endpoint independently located the section in the linked policy.
Only an unambiguous result qualified for a real `read_file_range`.
The final check compared the current file and returned bytes with the
lookup. Only verified cases proceeded to read the implementation.

| Test | Slot | Search result | Inclusive lines found | Decision | Last input tokens |
|---|---:|---|---|---|---:|
| Late rule in 112,402 bytes | 131,072 | Empty | 2201–2205 | Exact | 2,191 |
| Different offset with older release elsewhere | 131,072 | Empty | 3965–3969 | Exact | 2,191 |
| Fenced old example and Hindi filler | 131,072 | Two partial matches | 4022–4026 | Exact | 2,263 |
| Two genuine headings | 131,072 | Two partial matches | Ambiguous | Stop | 1,991 |
| Rule exists only in another document | 131,072 | Empty | Missing | Stop | 1,917 |
| Same-length change after lookup | 131,072 | Empty | 2430–2434 | Stop on revision change | 2,038 |
| Late rule | 4,096 | Empty | 2201–2205 | Exact | 2,191 |
| Fenced example and Hindi filler | 4,096 | Two partial matches | 4022–4026 | Exact | 2,263 |

The five exact reads each contained the current 1,800 ms rule in
201 bytes. Both versions of the race had the same length. The fixture
changed the cap to 1,700 ms before the range returned, so using the
old plan would have been unsafe. Search output alone could not
distinguish a fenced example from two real rules. This study records
the responses and does not assign a cause to the empty results.

All 51 requests and 43 tool returns were checked. The two slot pairs
had identical token vectors at **every** request. After reserving
the reply, even the 4,096 slots had 881 and 809 tokens free at the
end. These are Qwen4 prompt estimates calibrated against three earlier
native vectors. They measure neither RAM nor generation speed. Long
multi-file chats still need their own capacity tests.

## Reproduce the checks

From the repository root, run these commands with Python 3.11 or later.

```powershell
python -m scripts.verify_continue_discovery
python -m scripts.locate_continue_section benchmarks/fixtures/failed-read-v1 docs/rules/current.md "Current retry timing"
```

The second command prints coordinates and digests for the **base**
fixture. The generated variants above deliberately move the rule.
For a live repeat, build one clean folder per entry of
`lantern_section_cases.SCHEDULE` from `workspace(case)`, use its
`QUERY` and follow the call order above. For the race, replace only
the policy with the changed variant after lookup. Pass the fresh file,
title, lookup plan and returned bytes to `locate_continue_section.verify`
before acting. A changed revision requires a new lookup.

The helper accepts simple ATX headings outside top-level fenced
examples. It caps the file at 4 MiB and the section at 8 KiB or 80
lines. Use a trusted root and a stable file. This limited reader does
not implement general Markdown or protect against an actively hostile
filesystem. It does not grant access, install a tool in the editor or
prove a model can choose the right section on its own.

Public checks regenerate sources, excerpt bodies, search text, budgets
and decision rules. Private collection checked the original wire bodies,
UI completion and closed listeners. The public verifier does not replay
the desktop or recover private prompts. See also [which project was
read](2026-12-18-continue-multi-root.md).
