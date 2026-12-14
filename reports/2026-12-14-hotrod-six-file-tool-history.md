# HotRod Qwen4 six-file history and tool controls

HotRod preserved all six exact archived file bodies on every final-answer
request. With `tool_choice: auto`, its tokenizer also reproduced the stock
llama.cpp vector of **1,765 input tokens**. With `tool_choice: none`, HotRod
removed the tool catalog and delivered **1,614 input tokens**. The default
warm primer then shared only **11 tokens** with that final-answer request.
Giving the primer the same `tool_choice: none` restored a **1,000-token
shared prefix**. [Exact HTTP and token receipts](2026-12-14-hotrod-six-file-tool-history.json)

| Request | Stock input | HotRod input | Shared prefix with original HotRod primer | Exact file bodies |
|---|---:|---:|---:|---:|
| Automatic tools | 1,765 | 1,765 | 1,151 | 6/6 |
| `none`, catalog supplied on the wire | 1,765 | 1,614 | 11 | 6/6 |
| `none`, catalog omitted on the wire | 1,614 | 1,614 | 11 | 6/6 |
| `none`, catalog supplied and final-answer cue added | 1,792 | 1,641 | 11 | 6/6 |
| One-token warm primer, automatic tools | 1,151 | 1,151 | 1,151 | 3/3 |
| One-token warm primer, `none` | — | 1,000 | 11 against the original primer | 3/3 |

Cold and warm request flags produced the same input vectors in each pair.
The no-catalog HotRod vector exactly matched the stock arm that omitted the
catalog on the wire. The 1,000-token matched primer shared all of its input
with the HotRod `none` request. These are token-prefix counts. Actual
checkpoint recovery and cache reuse need a loaded model.
[Stock calibration](2026-12-13-qwen4-six-file-native-token-calibration.md)

The same authored reply containing two `read_file` calls reached SSE as
two structured calls with intact arguments and separate IDs in all three
controls. That included `parallel_tool_calls: false` and `tool_choice: none`.
The benchmark client must enforce its own final-only and serial tool
rules. Record and preserve an unexpected call in a final-only run with
execution disabled. For a prompt-matched comparison across engines, send
`auto` with the same catalog, and enforce the final-only rule in the
client. Keep the native `none` test as a separate runtime behavior arm
with its matched primer. [Pinned HTTP route](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/serve/server.py#L7138-L7150)

The Python server used HotRod's actual template, tokenizer and output parser
on loopback. The nine frozen requests came from the prior stock calibration.
One new request changed the primer's tool policy, and three requests used the
same authored tool output. The eight scripted final replies matched the
original saved answer bytes. Those bytes came from the earlier graded Qwen4
run. No model weights loaded, no file tools executed and no new quality
score was assigned. The final bounded Windows Job exited empty in **2.203 s**
with **145.07 MiB** peak commit. One earlier attempt stopped at module import
and a later partial attempt stopped at the resource or ownership guard. Their
receipts remain available. [Earlier Qwen4 quality result](2026-12-06-qwen4-35b-q4-experts4-file1200-reasoning512.json)
· [Replay program](../scripts/verify_hotrod_tool_history.py)
