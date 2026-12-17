# Sarvam 30B can encode the filename it translated

Both the community Indic IQ2_M and the official Q4_K_M vocabularies
reconstructed the exact Hindi filename, the English version and the two
original user messages. **Only the middle token changes** between the
two file paths. This explains why raising the output allowance alone
is a weak intervention for the observed translation.

| Raw string, no chat wrapper or BOS | Both CPU tokenizers | Tokens |
|---|---|---:|
| `logs/आज.txt` | 49396, 236786, **27880**, 236761, 7090 | 5 |
| `logs/today.txt` | 49396, 236786, **31524**, 236761, 7090 | 5 |
| Original Hindi message | Last five IDs match the Hindi filename | 25 |
| With the English verbatim cue | Same first 25 IDs, then the extra instruction | 50 |

All 14 GGUF tokenizer fields matched between the pinned metadata-only files
and the first installed official shard. That includes tokens, scores, token
types, special-token policy and the embedded chat template. The two native
tokenizers gave identical IDs on the paired cases. Every completed original
Hindi reply in the archived Sarvam 30B comparison nevertheless translated
the filename. That is seven wrong literal answers across both packages.
The two other original-message attempts ended at their output limits.
The translated word takes the same number of tokens, so neither missing
vocabulary nor needing a longer output explains these seven substitutions.
The evidence does not isolate the internal reason for the choice.

[Raw token IDs and fingerprints](2026-12-17-sarvam30-native-tokenizer-and-literal-routing.json) ·
[Paired IQ2 and Q4 inference](2026-12-17-sarvam30-official-q4-literals.md) ·
[Archive and actual file replay](2026-12-17-exact-hindi-path-across-models.md)

## Indic text and local hosting

All **38** native tokenizer invocations finished under the 3 GiB entry
check. Both vocabularies preserved all **14 nonempty shared inputs**
and the four additional path and prompt cases byte for byte. The empty
file controls both loaded their vocabularies, exited normally and emitted
zero tokens. Empty input stays separate from the nonempty copy score.

| Raw input | Sarvam 30B | Indic Shift 131K | Indic Shift 262K | Qwen3.5 0.8B |
|---|---:|---:|---:|---:|
| Hindi instruction | 20 | 19 | 17 | 30 |
| Bengali instruction | 18 | 15 | 15 | 28 |
| Tamil instruction | 21 | 18 | 17 | 37 |
| Marathi instruction and path | 20 | 15 | 14 | 27 |
| **Four instructions** | **79** | **67** | **63** | **122** |
| Mixed paths | 35 | 35 | 34 | 33 |
| Python | 21 | 21 | 18 | 19 |
| CRLF and tabs | 15 | 13 | 13 | 16 |
| Digits and currency | 39 | 26 | 26 | 58 |

Sarvam preserved both composed and decomposed accents on this Windows
CPU runtime. The earlier Qwen tokenizer JSON normalized the decomposed
accent on this fixture. The earlier Qwen and Indic Shift measurements use
their own tokenizer libraries. Model-specific token counts can forecast
the space used by a block of instructions. They cannot establish accuracy,
usable context, tool calls or latency. Keep the model's own vocabulary.
[Exact shared inputs and previous tokenizer results](2026-12-17-chariot-indic-shift-tokenizers.md)

## How to repeat

Use the [community zero-tensor metadata](2026-12-11-sarvam30-indic-cpu-vocabulary-roundtrip.json)
and the [official control](2026-12-11-sarvam30-official-vocab-and-q2-runtime.json).
Check the recorded SHA-256 values and CPU dependencies. Run each saved
UTF-8 input sequentially using `llama-tokenize -m <metadata> -f <input>
--no-escape --no-bos --verbose`. Compare raw output pieces after
reversing Windows stdout newline expansion. Join the bytes before UTF-8
decoding to preserve byte fallback tokens. Hash each original input and
compare the decoded byte sequence, including trailing newlines.

This run used no weight tensors, attention cache or GPU inference. For the
next weighted comparison, give the two filenames different contents and
check the actual tool argument and returned bytes. Repeat after changing
or removing only the target. [Four registered read cases](2026-12-17-protected-path-routing-replay.json)
