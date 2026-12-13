# Qwen3.5-0.8B Hindi and bounded thinking comparison

Qwen documents a thinking switch for this checkpoint, which defaults to
non-thinking. The publisher also reports that enabling thinking can lead
to loops even with its recommended sampler. That makes **final delivery,
exactness and reasoning time** useful separate measures.
[Pinned Qwen model card](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/README.md)

## Offline control

The pinned template renderer ran both forms of each of the eight unchanged
Indic questions and three archived coding questions. Across all eleven,
thinking off rendered the closed thinking block. Thinking on left it open,
with the same preceding bytes and an 11-byte difference in the suffix.
On the exact mixed-script command case and the frozen TTL/LRU case, passing
`low`, `high` or `xhigh` through the template produced byte-identical
renders to thinking on without an effort label. This compares rendered
bytes. Native inference behavior under these controls still needs a live
test.

The installed server source merges explicit boolean template settings
from the request. It passes the proposed token budget to sampling when
the applied template provides thinking end tags. Native runs will record
the returned reasoning and final text separately.
[Pinned server parser](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/server-common.cpp#L1719)

## Registered native comparison

| Group | Per weight and thinking mode | Controls |
|---|---|---|
| Hindi and Hinglish | All eight questions | Unchanged question fixture, 1,024 total output tokens, 600 s per request |
| Frozen coding | TTL/LRU cache, streaming CSV and SQLite intervals | Original prompts and sampling, 2,048 total output tokens, 1,200 s per request |
| Weight and thinking | Q6_K and Q8_0, each off and on with a 256-token budget | Same exact CPU runtime, 16K slot, CPU q8 K/V, 2 GiB working-set ceiling, seed 73, `cache_prompt=false` |

The two weight profiles share the embedded template. The same server parser
serves both thinking modes. The serialized requests vary the explicit
`enable_thinking` boolean and keep the requested reasoning budget and
total output caps fixed. The budget is an upper bound for reasoning.
Postflight will distinguish a short final, a cutoff, exact JSON, literal
and precedence correctness, and time to completion. Bilingual code needs
isolated execution after source review. Translation uses the existing
reviewer rubric.

The observer is registered behind the screenshot comparison for **44
requests**, grouped into 12 first-pass Jobs. Entry needs **6 GiB available RAM
and 12 GiB available commit**. The running RAM floor is **3 GiB**.
At registration all 22 off/on
renders and six effort-label renders were checked offline. Native attempts
and scores were zero. Plan SHA-256
`38faa966989cd788f625bf215610fea0268b8f8a4bc700c70a4a5dfe665f4949`.
[Indic fixture](../benchmarks/fixtures/indic-v1/README.md) ·
[Earlier coding queue](2026-12-13-qwen35-0p8b-matched-frozen-coding-queue.md) ·
[Screenshot predecessor](2026-12-13-qwen35-0p8b-vision-projector-and-queue.md)
