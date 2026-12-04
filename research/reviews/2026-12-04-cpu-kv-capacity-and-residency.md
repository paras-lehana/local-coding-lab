# CPU KV: capacity, retained tokens and physical RAM

The new [Instruct2507 CPU16K measurement](../../reports/2026-12-04-qwen3-instruct2507-q6-cpu16k-qualification.json)
confirms1224MiB q8_0 KV allocation,1017cached tokens on a repeated1018-token
prompt,415cached tokens after a middle edit, and UNKNOWN when history is omitted.
These establish allocation and logical reuse; per-KV physical residency is null.

| Quantity | What we know | What it does not establish |
|---|---|---|
| Configured16K capacity |Native1224MiB,612each K/V,36layers |Successful retrieval across16K or persistent chat history |
| Logical retained/cached tokens |Repeat1017,edited415,omission0 |Physical bytes currently resident in RAM |
| Whole-process working set |Sampled peak4.5GiB, existing hard cap |How much belongs to KV rather than weights/runtime/workspaces |
| Process private commit |Sampled peak1.748875GiB |Physical RAM residency, uniquely owned pages or SSD reads |
| Exact KV-resident pages |Not measured |Cannot derive by subtracting RSS or searching for a similarly sized allocation |

For this pinned source, the KV constructor allocates buffers for the configured
capacity and clears them before serving. The CPU backend performs a full-buffer
clear. Logical token growth therefore need not increase the allocation or the
working set. Windows can later trim or reclaim pages, so initial clearing also
does not prove continued residency. Source: [KV construction](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-kv-cache.cpp),
[CPU backend](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/ggml/src/ggml-backend.cpp).

The q8_0 block includes scale overhead:34bytes per32values. Here the formula is
`36 *16384 *8 *128 *2(K,V) *34/32 =1283457024bytes`, or1224MiB. f16 would be
2304MiB. These are this model's dense geometry, not universal per-token costs.
Hybrid/recurrent/sliding-window models need their own allocation formulas.

An exact additional residency experiment would need a separately named runtime
that logs the owned CPU KV allocation's base address and exact byte size. A
bounded observer could then query only that proven range using Windows page
metadata. The stock runtime currently exposes size/backend, not the required
address provenance. No instrumentation build or memory probe has run.

[QueryWorkingSetEx](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-queryworkingsetex)
can report valid pages for specific virtual addresses, but invalid pages can
still be transition pages in RAM. Such an observer would measure valid-page
intersection bytes over a timed sweep, not all physical KV bytes. See Microsoft's
[working-set explanation](https://learn.microsoft.com/en-us/windows/win32/memory/working-set).
Do not read/touch the data, manipulate working sets or infer invalid means SSD.

For instruction-heavy coding, the practical result is narrower: the client must
actually send/read the files and relevant history, the full rendered request and
reserved output must fit the real slot, and changed/absent facts need explicit
tests. A KV allocation neither discovers unread instructions nor preserves a
chat across unload by itself. Correct source discovery and executable code
remain separate model-quality measurements.
