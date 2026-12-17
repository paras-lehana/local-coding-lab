# Local Coding Lab article notes

## Worth showing

### 2026-12-18 · A 131K chat can lose the last instruction
- In [15 isolated Continue trials](../reports/2026-12-18-continue-read-boundaries.md), two matched open documents arrived intact after the same closed-file reads dropped their tails.
- A closed 100,001-byte file returned a silent 100,000-byte prefix. Another split a Hindi character.
- The [file size checker](../scripts/check_continue_read_risk.py) needs no model or document contents.
- Possible angles for a technical article or short post include checking the returned end marker and distinguishing read failure from an empty source.
