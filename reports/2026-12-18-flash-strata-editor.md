# Flash-Next in Strata and llama.cpp with real editor requests

**Keep the runtime choice separate from the context fix.** With
the reduced VS Code tool selection, switching the Flash-Next prompt
formatter saved only **36 tokens** on the busiest request. Two copies
of the same skill update cost **21,026**. Start by measuring what the
editor sends, then choose the engine on correctness, stability and
the time to a usable saved change.

[Full comparison](2026-12-18-flash-strata-editor.json) ·
[Live picker trial](2026-12-18-copilot-tool-picker.md) ·
[Long-chat calibration](2026-12-13-flash-long-history-close-retry-controls.json) ·
[Flash-Next research](../docs/tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md)

## What actually changed

The archived Strata 0.1.79 frontend used the Q2 Flash-Next tokenizer
from the exact metadata also used by the llama.cpp b13016 comparison.
The template hashes matched. The Strata count on the archived long
chat was **51,534**, matching the original native prompt count. The
[earlier routing test](2026-12-15-flash-loop-frontend-replay.md) used a byte counter.
This comparison used the model tokenizer.
It establishes one matching length, without asserting that the
original native token IDs were identical.

| Declared functions | Comparisons | Fewer tokens with Strata per request |
|---:|---:|---:|
| 52 | 23 | 473 |
| 49 | 23 | 445 |
| 5 | 24 | 45 |
| 4 | 28 | 36 |
| 3 | 4 | 27 |
| 2 | 7 | 18 |

Across **109 paired inputs**, removing declarations from private
copies made both counts agree every time. The [Strata converter](https://github.com/Niko1221/Strata/blob/68d642db54d4e41054f74ff09d9d173dbcaa446d/terminal/serve/frontend.py)
passes the inner function object to the template. Parsing its rendered
tool section recovered the exact list of function objects, including
every parameter schema, without the original outer wrappers. Both
formatters retained the distinctive tool descriptions, names, three
project rules and all expected file versions on Copilot traffic.
Continue was checked for tool delivery separately. Equal counts alone
cannot demonstrate equal model behavior.

## Context needed for the two real workflows

Every result after the peak column is **requests fitting out of 44**.
Each heading gives total slot and reply reserved **inside** that
slot. No extra client cap was applied. The original trace and the
smaller picker trace were captured separately. The first-update
control removes only byte-identical repeats from four requests in
the picker trace. The two renderers always received matched inputs.

| Traffic | Formatter | Peak | 32K + 1K | 32K + 16K | 64K + 16K | 64K + 8K | 128K + 16K |
|---|---|---:|---:|---:|---:|---:|---:|
| original | llama.cpp | 73,837 | 22 | 0 | 37 | 40 | 44 |
| original | Strata | 73,364 | 22 | 0 | 39 | 40 | 44 |
| picker | llama.cpp | 53,676 | 40 | 0 | 43 | 44 | 44 |
| picker | Strata | 53,640 | 40 | 0 | 43 | 44 | 44 |
| first | llama.cpp | 32,650 | 40 | 0 | 44 | 44 | 44 |
| first | Strata | 32,614 | 40 | 0 | 44 | 44 | 44 |

Strata's smaller representation moved two original requests inside
the 64K slot with 16K reserved. Neither formatter covered the whole
original exchange at that size. For the real reduced selection, **both
missed the same one request**. A 64K slot with an 8K reply fits
arithmetically if the client permits that much input. With the old
49,152 input ceiling, the peak Strata request still exceeds it by
4,488. Even the first-update control at 32,614 leaves only 154
tokens for output in a 32K slot. A long greeting allocation and a
complete coding conversation are different requirements.

The separate three Continue prompts were 1,516, 1,724 and 1,875 tokens
in Strata and 1,534, 1,742 and 1,893 in llama.cpp. They had two tools
and requested 1,024 output tokens. The assignment and history differ
from the remote Copilot trace. Use a matched task before ranking
editors.

## How to verify and what is still open

1. The [signed release record](2026-12-15-flash-loop-frontend-replay.json)
   pins the bundle. All 777 staged files were checked before importing
   its frontend. The GGUF used for tokenization contained zero tensors.
   The engine object was a test double. No model process generated an
   answer.
2. The comparison covered 44 previous requests, 58 new ones, four
   offline variants and three Continue requests. Each Strata prompt
   decoded back to the rendered text and its IDs matched an independent
   fresh service encode with the same tokenizer. Repeating the 109
   requests produced the same prompt and ID digests. All three
   isolated Windows jobs exited successfully with no owned workers left.
3. Run `python -m scripts.verify_flash_strata_editor` for the public
   evidence checks. The [verifier](../scripts/verify_flash_strata_editor.py)
   checks source hashes, request coverage, calibration, returned content
   markers, paired counts and the displayed table. Captured bodies stay
   private. The no-tools variants are diagnostic and were never sent
   to an editor or a live model.

This is the **archived** release. It does not settle newer Strata
versions, VRAM fit, expert caching, adapter quality or generation
speed. After hardware qualification, compare the current eligible
build and the stock model first. Keep effort, answer space and
drafting fixed. Then compare bypass and two-pass adapters with a
larger-output control, including a changed instruction and a verified
on-disk edit.
