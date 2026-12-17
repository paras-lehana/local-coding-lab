# When the file changes, does the model look again?

**Qwen3.5 0.8B passed 12/12 cases across Q4_K_M, Q6_K and Q8_0 when
the client required a file read and a separate, structured answer.**
Automatic tool choice produced just two verified reads. Q4 opened
both original files, then repeated the previous marker on both follow-ups
without calling the tool. The earlier answer was still in the conversation.
The server reported zero reused prompt tokens. Disabling the KV prefix
cache cannot remove an old answer that the client sends again.

## The test

Each case permits one named function, `read_file`, in a new synthetic
Windows directory. Only three predeclared fixture paths can be opened.
The original Hindi path, its English alternative and a transliterated
decoy all exist with different contents. The changed case replaces the
Hindi marker. The missing case omits that file and keeps the alternatives.
Both follow-ups branch independently from the original Hindi exchange.
If the model never established an original read, the follow-ups are cold
controls and do not measure recall of that source.

A strict pass needs one valid current call, the literal requested name,
a matching tool response ID, exact file bytes or `FILE_NOT_FOUND`, and a
single JSON object with the right path and marker. Missing means a JSON
null. Fenced JSON can expose a correct value but fails the machine-facing
contract. Each response has a 128-token maximum, with 90 seconds for the
whole case. The client uses non-streaming requests so there is no observed
time to first visible text. The wall clock covers both turns and template
checks. The 270-second native Job deadline remains separate.

## Which change mattered?

Each cell gives **correct current reads / correct inner answers / strict
passes**, each out of four. Reading a missing file successfully means
requesting the exact path and receiving the verified absence result.

| Client policy | Q4_K_M | Q6_K | Q8_0 |
|---|---:|---:|---:|
| Automatic, tools offered on both turns | 2 / 2 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Required opening read, tools still offered on final | 4 / 4 / 0 | 4 / 4 / 0 | 4 / 4 / 0 |
| Required opening read, free-text final without tools | 4 / 4 / 0 | 4 / 4 / 0 | 4 / 4 / 0 |
| Required opening read, JSON schema on tool-free final | 4 / 4 / 4 | 4 / 4 / 4 | 4 / 4 / 4 |

With automatic tool choice, Q6 and Q8 never established the first read.
Their changed and missing cases are cold controls. Only automatic Q4
demonstrated reuse of stale information. All 36 unconstrained answers
arrived in Markdown fences. Requiring a read fixed retrieval in all 24
unconstrained cases with that requirement. Removing the tools alone
left the formatting problem intact.

### Time for the complete structured workflow

| Weights | Hindi | English | Changed | Missing |
|---|---:|---:|---:|---:|
| Q4_K_M | 6.45 s | 5.84 s | 7.17 s | 7.61 s |
| Q6_K | 9.33 s | 9.58 s | 11.55 s | 9.86 s |
| Q8_0 | 8.70 s | 8.47 s | 11.73 s | 12.58 s |

These are single runs under changing desktop pressure. The free-text
and schema final turns had byte-identical saved prompt renders for all
six independent Hindi and English pairs. The follow-up renders differed
because each included its own previous answer. The schema permits any string for the path and
any string or null for the marker. It supplies no answers. The model's
earlier completion can differ between policies, so later prompts carry
each policy's own actual conversation. The no-tools and schema stages
show how the client can help. They do not establish an improvement in the
model's independent planning.

An earlier API attempt asked for both tools and structured output on the
same second turn. This build rejected it with HTTP 400. The first call
returned successfully. There is no answer score for the rejected turn.
On the first strict preflight Windows fell to 4.234 GiB available at
the final 4.25 GiB load gate. No server launched. The next attempt used
extra preflight margin and kept the same native gates.

## Using the result

For a project rule that can change between turns, require a fresh read
of the named path. Verify the returned bytes and the matching call ID.
Then produce the small decision record with the tool list removed.
Use the recorded path and marker to check the source before saving a
patch. Require separate behavior checks on the saved file. An agent
with several tools still needs a test of its ability to *choose* the
right source. This one-tool API diagnostic cannot establish live VS Code
success, general coding skill or native Hindi fluency.

## Evidence and reproduction

The matrix adds 49 workflows and 87 model replies. Forty-eight workflows
have a score. The remaining one includes the HTTP 400 described above.
All 2,812 preceding attempt hashes were preserved. Each native run
reserved 12.75 MiB of CPU attention KV. The private verifier compared
the requests against the public builder, checked the file bytes, tool
IDs, response hashes and previous exchange, then checked process closure
and the monitored Windows event history.

[Per-case measurements](2026-12-17-qwen35-0p8b-tool-freshness-native.json) ·
[Ledger proof](2026-12-17-qwen35-0p8b-tool-freshness-adoption.json) ·
[Updated tables](2026-12-17-experiment-tables-qwen35-0p8b-tool-freshness-v1/index.md)

All cases used the CPU-only b13016 no-prefetch runtime, one 2,048-token
slot, Q8 K and V on CPU, four threads, 16/16 batches, a 1 GiB working-set
cap, thinking off, temperature 0, seed 73 and no prompt reuse. Use
[the request builder](../scripts/protected_path_protocol.py) with the
[fixture and strict grader](../scripts/protected_path_fixture.py).
Compare with the [matched literal controls](2026-12-17-qwen35-0p8b-hindi-path-copy.md)
and [real editor retrieval problems](2026-12-17-qwen35-q6-lantern-cued-recovery-omission.md).
