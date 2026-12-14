# Longer CSV records and whole-stream buffering

The original coding task requires arbitrary input chunks and prohibits joining the entire stream. Twelve archived implementations ran four valid inputs under two chunk layouts. Qwen4 Q4 high/512 scored **2/8** on the longer inputs. The other eleven scored **0/8**.

| Fixture | Input bytes | Expected records |
|---|---:|---:|
| Mixed Hindi, Latin text and quoted CRLF records | 4,780 | 96 |
| LF records containing blank records | 1,004 | 128 |
| Long quoted field with embedded newlines and escaped quotes | 28,023 | 3 |
| Final record without a terminator | 1,923 | 72 |

Each fixture is compared as one chunk and as uneven chunks with interior empty chunks. The expected records are constructed independently of the parser under test and checked against the standard-library CSV reader. A second diagnostic traces parser locals for the presence of one exact 44-character stream in a single string.

| Authored control | Output checks | Full stream observed in a traced local |
|---|---:|---|
| Streaming reference | 8/8 | No |
| Whole-input concatenation | 8/8 | Yes |
| Parse each chunk independently | 4/8 | No |

A parser can pass every output check while buffering the full input. A negative trace covers the sampled string and the traced frames. The source scan found zero direct joins or direct `list` or `tuple` conversions of the stream parameter in the 12 candidate entry points. That scan does not cover aliases, indirect calls or other buffering strategies.

| Model and setting | Frozen /120 | Prior supplement /32 | Longer single chunks /4 | Longer uneven chunks /4 |
|---|---:|---:|---:|---:|
| Qwen4 35B Q4, high with 512-token reasoning cap | 75 | 12 | 1 | 1 |
| Qwen2.5-Coder 14B Q4 | 44 | 1 | 0 | 0 |
| Qwen2.5-Coder 7B Q4 | 17 | 0 | 0 | 0 |
| Phi-4-mini Q6 | 16 | 0 | 0 | 0 |
| Qwen3.5 2B Q6 | 6 | 0 | 0 | 0 |
| Qwen3 1.7B Q6, thinking off | 4 | 0 | 0 | 0 |
| Qwen3 1.7B Q6, thinking cap 512 | 4 | 0 | 0 | 0 |
| Qwen3 4B Instruct 2507 Q6 | 4 | 0 | 0 | 0 |
| Gemma 3 4B QAT Q4_0 | 4 | 0 | 0 | 0 |
| LFM2.5 1.2B Q6 | 0 | 0 | 0 | 0 |
| Dhir 2B Q4, publisher no-repack | 0 | 0 | 0 | 0 |
| Dhir 2B Q4, stock repack | 0 | 0 | 0 | 0 |

Qwen4 passed both layouts for the 72-record input without a final terminator. It returned one row for each fixture with quoted CRLF and one extra row for the LF fixture with blank records. Its short trace did not observe the whole input in a local, and the parse itself returned one row instead of three. This is evidence about one archived implementation. The same deployment scored **75/120** on the frozen checks and **12/32** on the earlier supplement.

Coder 14B returned the wrong field values with one chunk and sometimes the wrong row count under uneven chunks. For the long quoted field, it returned three rows with one chunk and 614 rows under the uneven layout. No candidate held the whole stream in a traced string local during the short diagnostic. Three earlier output-limited replies lack complete implementations and were excluded. [Previously excluded replies](2026-12-13-csv-v2-wasi-archived-results.md)

The first trace caught a harness frame and gave the streaming reference a false positive. The corrected control excluded harness frames and ran in the same mount-free Python 3.12 WASI runtime with network access and inherited environment disabled. It completed in **3.468 s** with a **295.7 MiB** peak sampled working set. The first candidate group started with **3.377 GiB** available and the host stopped it at **2.974 GiB**, below the existing **3 GiB** reserve. The next grouped guest exhausted its execution fuel. Splitting the pair yielded a complete Qwen4 grade in **3.485 s**. Coder 14B needed an isolated retry with **7.8 billion** fuel instead of **3.9 billion**, with the same 8-second guest timeout, memory limits and input bytes. The retry completed in **4.000 s** and reproduced the stdout hash of the fuel-stopped attempt.

Locally compiling the pinned Python WASM to a version-matched Wasmtime artifact is a follow-up for reducing repeated compilation overhead. Compare the same authored controls and resource limits first. The compiled artifact must come from the pinned runtime and input module. Measure the host peak and elapsed time before changing the grader's admission profile. [Wasmtime compilation and trust model](https://docs.wasmtime.dev/examples-pre-compiling-wasm.html)

[Exact fixtures, source bindings, controls and receipts](2026-12-14-archived-csv-long-streams-wasi.json) · [Matrix adoption](2026-12-14-csv-long-streams-adoption.json)
