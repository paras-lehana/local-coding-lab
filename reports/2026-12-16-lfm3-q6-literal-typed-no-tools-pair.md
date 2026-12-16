# LFM3 Q6 typed and untyped final replies after six file results

Typed output let LFM3 Q6 complete a JSON reply in **67.74 seconds**.
It scored **3/9 facts** and **1/8 exact grounded citations**. All six
files appeared in the read inventory, and the list failed the
required sort order. The model used default settings in place of
the supplied host and local overrides. It recovered the service, the
cache-deletion rule and the absent API key.

| Response format | Input tokens | Output tokens | First visible text | Wall time | Outcome |
|---|---:|---:|---:|---:|---|
| Typed JSON | 2,077 | 422 | 42.11 s | 67.74 s | Natural finish, valid JSON |
| Unconstrained | 2,077 | 2,048 | 39.49 s | 221.16 s | Output limit, no complete answer |

Both requests had future tool calls disabled and preserved the six
archived source returns as literal Unicode. Their native renders
matched each other and the earlier automatic-tools literal render.
Both used one 8K CPU slot, zero prefix reuse, a 128-token native
reasoning limit and a 2,048-token output ceiling. The paired requests
differed only in `response_format`. The runtime confirmed activation,
exhaustion and forced termination of each reasoning budget.

The typed object had the exact requested field names and JSON types.
The original grading rubric also required correct values, exact
source paths and a sorted inventory. Its typed structure alone
did not supply any of those values. The untyped visible text and
reasoning matched the earlier literal-Unicode replay byte for byte
and remain ungraded.
[Native requests and grade](2026-12-16-lfm3-q6-literal-typed-no-tools-pair-native.json)
[Independent stream checks](2026-12-16-lfm3-q6-literal-typed-no-tools-pair-stream-audit.json)
[Inventory and prior-reply audit](2026-12-16-lfm3-q6-typed-inventory-order-audit.json)

An initial request with both automatic tools and the schema was
rejected at template rendering with HTTP 400. The server never
received a generation request in that scope. Disabling future tool
calls is compatible with a final reply after successful reads.
For a live agent, run tool calls first and apply the schema to the
final request. Verify source attribution and precedence separately.
[HTTP 400 and owned Job closure](2026-12-16-lfm3-q6-typed-with-tools-render-rejection.json)
[Pinned runtime request parser](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/server-common.cpp#L1717-L1727)
[Ledger adoption](2026-12-16-lfm3-q6-literal-typed-no-tools-pair-adoption.json)
[Configurations](2026-12-16-experiment-tables-lfm3-q6-literal-typed-no-tools-pair-v1/index.md)
