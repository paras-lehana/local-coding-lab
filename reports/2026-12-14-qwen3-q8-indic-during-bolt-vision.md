# Qwen3 0.6B Q8 CPU on the eight frozen Hindi and Hinglish prompts

**Six replies finished, and two reached the 64-token cap.** The model ran
all eight exact inputs with thinking off, one 2K slot, and q8_0 K and V in
system RAM. The five completed deterministic replies failed strict JSON.
Two of their fenced objects contained all the expected values.
[Sealed requests, native streams and grades](2026-12-14-qwen3-q8-indic-during-bolt-vision.json)

| Case | Original result | Separate content check |
|---|---|---|
| Numerals | Finished inside a Markdown fence | Correct ASCII `042`, zero retries and 15 minutes |
| Negation | Finished inside a fence | Correctly withheld deletion because verification was absent |
| Exact path and identifiers | Reached the output cap | Repeated the instruction without delivering the required object |
| False, zero and empty string | Finished inside a fence | Substituted true, three retries and a default label |
| Absent facts | Finished inside a fence | Kept the two unknown values null and lost the known health path |
| Bilingual code fix | Reached the output cap | Closed draft matches a prior isolated 8/9 result byte for byte. The draft returns `None` when it should use the default. |
| Current inline precedence | Finished inside a fence | Missed the current retry, enabled and port values and swapped the ports |
| Translation | Valid JSON | Preserved both names, then repeated the output instructions. AI rubric review passed 1/6 meaning and literal checks. |

All terminal replies were reassembled from archived stream events and
matched to their exact requests and responses. Startup took **3.797 s**.
First visible text took **0.672–1.391 s** and decoding ranged from
**21.8–29.4 tok/s**. Available RAM was **4.297 GiB** at admission and
reached **3.356 GiB** during the 29.36-second Job. Sampled working set
peaked at **0.780 GiB** and peak Job commit was **234.0 MiB**. The Job
closed empty with all 25 reviewed Windows stopping records preserved.
The same Bolt vision observer resumed admission polling.

The matched follow-up produced five valid objects with JSON mode. Raising
only the output cap completed both formerly clipped replies. The exact
request controls and output scores are recorded separately. The prior
identical-code check uses the older isolated execution receipt, and this
baseline's capped reply remains unscored.
[Matched controls](2026-12-14-qwen3-q8-indic-format-and-length.md)
· [Prior isolated code check](2026-12-03-qwen3-17b-q6-gpu16k-indic.json)
· [Canonical coverage addition](2026-12-14-qwen3-q8-indic-canonical-adoption.json)
