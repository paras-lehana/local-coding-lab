# Qwen4 12K source order and reusable prefix

Moving the one changing file from the middle to the end of the source
bundle added **6,000 identical prefix tokens** between the original and
edited requests. Every full request was **12,267 tokens**, with the
same source contents, question, template and generation settings.
[Exact request and tokenizer receipts](2026-12-13-qwen4-12267-source-order-prefix.json)

| Position of the changing file | Actual prompt tokens | Identical prefix after edit | Maximal prefix share | Minimum fresh tokens with full prefix reuse |
|---|---:|---:|---:|---:|
| Near beginning | 12,267 | 640 | 5.22% | 11,627 |
| Original middle | 12,267 | 6,043 | 49.26% | 6,224 |
| End of bundle | 12,267 | 12,043 | 98.17% | 224 |

The synthetic bundle contains three files and fixed archive padding.
Only the regional source changes, from \`amber-east-6\` to \`violet-west-9\`.
The experiment moves its entire block. All other bytes stay in the same
relative order. Each layout includes the original request, byte-equal
repeat prompt, changed region and the identical 67-token source-omission
control. A 16,384-token slot leaves **3,093 tokens** after reserving
1,024 for output.

The stock archived 12K run used zero checkpoints and reused **zero
tokens** on its edited turn. The matching tokens in this table bound
what *could* be reused. Actual reuse depends on the saved checkpoint,
the slot and the runtime. The calibration ran seven distinct prompt
vectors through the pinned Qwen4 tokenizer with zero weight tensors,
and retested all 12 request and render hashes. The child peaked at
**122.13 MiB working set**. No generation requests were sent.
[Original native profile](2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)

Run the original middle and late layouts in fresh instances after the
queued checkpoint comparison identifies a usable setting. Keep native
build, output cap, sampling, context, KV placement, checkpoints and
admission fixed. Run the early layout as a control for an edit near the
beginning. Measure restored prefix, new input tokens, prefill and
elapsed time. A layout advances only if the edited result preserves
all seven facts, six exact source mappings and the absent-key null,
the omitted-source case returns exactly \`UNKNOWN\`, and the edited
prefill is at least **20%** faster. Test the same source ordering in an
actual editor request before applying it to IDE sessions.
[Already queued checkpoint comparison](2026-12-13-qwen4-12267-checkpoint-live-queue.json)
