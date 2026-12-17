# Chariot Indic Shift tokenizer trial on the Windows workstation

Chariot's **131K and 262K** tokenizers both preserved all **15/15**
synthetic inputs exactly, with the same result when decoding one token
at a time. On four selected Indic-language instructions the 262K variant
used **63 tokens versus 122** for the pinned Qwen3.5-0.8B tokenizer. On
the mixed-script file list, Qwen3.5 was slightly smaller at **33 tokens
versus 34**. Token counts depend on what the prompt contains.
[Exact fixture text and token counts](2026-12-17-chariot-indic-shift-tokenizers.json) ·
[Chariot's tokenizer and streaming specification](https://github.com/Chariot-AI/indic-shift)

| Synthetic input | Indic Shift 131K | Indic Shift 262K | Qwen3.5-0.8B |
|---|---:|---:|---:|
| Hindi instruction | 19 | 17 | 30 |
| Bengali instruction | 15 | 15 | 28 |
| Tamil instruction | 18 | 17 | 37 |
| Marathi instruction with a protected path | 15 | 14 | 27 |
| Mixed-script repository paths | 35 | 34 | **33** |
| Python function | 21 | **18** | 19 |
| CRLF and tabs | 13 | 13 | 16 |
| Digits and currency across scripts | 26 | 26 | 58 |
| Byte-exact full string | **15/15** | **15/15** | 13/15 |

Both Qwen3.5 byte differences matched standard NFC normalization. One
composed an accented Latin character and one decomposed a Bengali letter
with nukta to its canonical NFC sequence. That matters when a program
compares raw file or identifier bytes. Unicode-equivalent text still
needs the right filename on disk. The test used the raw tokenizer JSON
from the pinned Qwen3.5-0.8B revision, with special tokens disabled, and
isolated PyPI packages on E:. It compared tokenizers without a chat
template or generated model output.
[Pinned Qwen3.5 tokenizer](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/tokenizer.json) ·
[Indic Shift 1.0.0 release](https://pypi.org/project/indic-shift/1.0.0/)

The launch announced 10.7B, 1.7B and 745M Chariot-1 language models. The
three model weights remain unverified for local testing. The published
tokenizers add a useful Indic control, while actual instruction following
and coding require the matching trained weights.
[Official Chariot model launch](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2341725&lang=1&reg=48) ·
[Tokenizer launch and released variants](https://chariot.in/news/indic-shift/)
