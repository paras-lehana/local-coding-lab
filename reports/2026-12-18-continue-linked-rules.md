# Which project instructions actually reached Continue?

**For this Windows build, put a short entry point in the workspace
root `AGENTS.md`. Name the other instruction files and request an
explicit read of each current version.** In a fresh profile the
automatic system message included the root file and a Continue rule.
It omitted four other tested filenames. The first automatic rule
stayed in the next request after we changed the file. In the long-file
test the ordinary reader could even return an old rule in the chat
alongside a truncated document that omitted the replacement.

This report covers **25 isolated Windows VS Code sessions** with
Continue 2.0.0 and a purpose-built local endpoint. The endpoint
selected the reads. The extension assembled real requests and returned
actual files. No inference engine was loaded. No credit for model
reasoning, discovery, coding or saved edits is assigned. The
[earlier 22 model conversations](2026-12-18-lantern-read-repetition.md)
are separate evidence.

## Automatic instructions in a new chat

Nine fresh profiles started with a neutral question that named no file.
We gave each synthetic document a distinct marker. After the first
reply we replaced every marker on disk, waited at least 4.5 seconds
and asked again in the same conversation. No file tool ran in this
part. We checked the actual system message on both turns.

| Files in the workspace | First request | Follow-up after disk change |
|---|---|---|
| `AGENTS.md` | Included | Original revision |
| `AGENT.md` | Absent | Absent |
| `CLAUDE.md` | Absent | Absent |
| `.claude/CLAUDE.md` | Absent | Absent |
| `.github/copilot-instructions.md` | Absent | Absent |
| `.continue/rules/lantern.md` | Included | Original revision |
| All six | Root `AGENTS.md` and Continue rule | Both originals |
| Four alternatives without `AGENTS.md` or a Continue rule | None | None |
| No rule files | None | None |

The installed bundle's `loadMarkdownRules` lists three candidate root
names. Its loop can exit after the first existence check even when
the file is absent. Continue rules are loaded separately. This agrees
with the local observations. We did not measure another version, a new
chat after an edit, an explicit refresh, a multi-root workspace, Remote
SSH, Copilot or Claude Code. An omitted automatic instruction can still
be delivered by a read tool.

## Same chat, different rules

The twelve main sessions used the [Lantern repository](../benchmarks/fixtures/failed-read-v1/AGENTS.md)
with read-only tasks. No attachment supplied the files. We asked the
client for the root, followed its two links, tried the primary policy
and used the fallback index only after a verified missing-path result.
The controller stopped on an explicit withdrawal. It requested the
implementation when a current rule existed. On the next turn we repeated
the reads against the workspace on disk. The controller could only
request known fixture paths. In every opening request the system
message contained the main instruction text and neither linked body.

| Second turn | Returned evidence | Qwen4 input at 4K | Qwen4 input at 128K |
|---|---|---:|---:|
| Unchanged | Both reads showed the old 2,000 ms cap | 2,083 | 2,083 |
| New rule at the same path | New cap of 1,800 ms alongside the earlier 2,000 ms | 2,094 | 2,094 |
| Primary moved | Explicit error, active index, replacement, then code | 2,248 | 2,248 |
| Policy withdrawn | Error and withdrawal index. No further file read | 1,995 | 1,995 |
| Valid primary, obsolete fallback | Read new primary, skipped misleading index and archive | 2,094 | 2,094 |
| New rule beyond 100,000 bytes | 4K returned a size error. 128K delivered a prefix without the new rule. | 2,089 | 21,652 |

These are the final request sizes for the scripted exchange. The
first five comparisons matched **every token ID at every corresponding
request** across the two settings. The actual messages still contained
the old answer and the previous tools' results. When the rule moved,
the 4K slot left 824 tokens after reserving 1,024 tokens for the answer.
A longer model-generated answer, more tools or reasoning history will
consume additional space. This does not establish that 4K is sufficient
for production.

### Recovery of the late rule

The new policy occupied the five specified lines at the end of a
112,402-byte file, after 2,200 lines of synthetic reference text.
At 4K the extension reported 19,608 tokens against a 2,048-token
file limit. At 128K the whole-file tool delivered exactly 100,000
bytes and no warning. The visible 2,000 ms rule was from the
**previous** turn. The new 1,800 ms cap was absent in both cases.

Two more sessions enabled the experimental tools only in their
disposable profiles. We repeated the whole-file read, then explicitly
requested lines 2,201–2,205. Both received all 201 requested bytes,
including the replacement timing rule. Final inputs were 2,684 and
22,247 tokens. These totals also include the larger tool list.
The controller knew the span. Finding the correct span unaided remains
a separate evaluation. Check [bounds and returned bytes](2026-12-18-continue-line-ranges.md)
before relying on a citation.

## Spotting a stalled read without blocking verification

The [local progress checker](../scripts/check_continue_progress.py)
examines a saved request and prints only counts and message positions.
It requires distinct, matched call IDs and identical literal path and
returned text. It warns once at the third consecutive result and
resets on a user turn, a different operation, new content or a new
path. A separate field records changes of result, including an error
replacing a previous successful read. A different result does not
prove an authorized policy revision.

In two deliberate controls the endpoint requested the same primary
twice, received a new user message, then requested it three times.
One file stayed unchanged. The other changed after the first two reads.
Only the third read of the follow-up produced a warning in each case.
The fourteen normal and late-range sessions produced no warnings.
The five archived Qwen3.5-0.8B Q6 repetitions were identified at
the first request carrying the third identical result. Each still
contained the owner question. Those five examples supplied the original
threshold. They are regression checks, independent of the two new
scripted sequences. No intervention, speedup or claim about natural
false-positive rates follows from these tests.

## Measuring the actual prompt

We used the exact Qwen4 Q4_K_M chat template in the installed first
GGUF shard and the [publisher's compatibility tokenizer](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8/tokenizer-compat).
The offline counter reproduced the **rendered bytes, individual token
IDs and counts** for three [archived native requests](2026-12-11-qwen4-continue-native-reasoning-context-cost.json)
at 1,399, 1,601 and 1,746 tokens. It did not load weights or run
publisher code. This is a calibrated estimate for the new requests.
Template, tool schema, content, output allowance and sampler settings
can differ in another client.

From the lab root, run the evidence and utility checks with Python.
The first two commands only need the standard library. For the third,
use the tested environment with Jinja2 3.1.6 and tokenizers 0.22.2.
Use your local saved chat completion JSON, the matching first GGUF
shard or literal template, and the pinned compatibility tokenizer JSON.

```powershell
python -m scripts.verify_continue_routes
python -m scripts.check_continue_progress $requestJson
python -m scripts.measure_qwen4_request $requestJson --context 131072 --template $firstShard --tokenizer $tokenizerJson
python -m unittest discover -s tests -p "test_continue_linked_rules.py"
```

The calculator returns a negative remaining budget when a packet does
not fit. It requires the tested text-only default template settings.
Raw requests, private paths and extension files remain outside the
repository. The [normalized evidence](2026-12-18-continue-linked-rules.json)
supports fixture reconstruction, programmatic joins and arithmetic.
It cannot reproduce the desktop or recover the private inputs from
their hashes. We checked the controlled client process and profile,
all 214 request bodies and 164 tool returns, original and changed
files, both displayed markers, clean closure and unchanged incident
history. One setup attempt failed before launch. A separate early
trial received an unplanned extra request and ended without a final
client receipt. Both remain excluded. We disabled automatic title
generation for the nine no-tool origin trials. A [separate pair of
greeting tests](2026-12-18-continue-title-and-fresh-read.md) isolates
the title request and confirms what a fresh root read adds.

[Fixture and link checks](../scripts/continue_linked_rules.py) ·
[Verifier](../scripts/verify_continue_routes.py) ·
[Token counter](../scripts/measure_qwen4_request.py) ·
[Tests](../tests/test_continue_linked_rules.py)
