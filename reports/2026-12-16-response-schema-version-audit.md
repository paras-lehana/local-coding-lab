# Response schema compatibility across two llama.cpp builds

**The flat wrapper reaches the full schema on b13016.** The earlier
Lantern, LFM3 and Qwen3 reports used b13016, so their structured-output
observations stand. The three flat-wrapper context requests on b11838
reached generic JSON mode. Their nested-wrapper follow-up exercised the
required citation keys. [Exact request, stream, source and Job hashes](2026-12-16-response-schema-version-audit.json)

| Pinned build | Request wrapper | Resolved constraint | Verified archived replies |
|---|---|---|---:|
| b13016 | `response_format.schema` | Full submitted schema | 12 |
| b11838 | `response_format.schema` | Generic object | 3 |
| b11838 | `response_format.json_schema.schema` | Full submitted schema | 3 |

b11838 reads the nested wrapper for `type: json_schema` and uses a
generic object when that wrapper is missing. b13016 checks the nested key
first and falls back to the flat key. The earlier Lantern note had applied
b11838's behavior to the wrong build. Use the nested form for new requests
shared across the two builds.
[b11838 parser](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/tools/server/server-common.cpp#L1379-L1398) · [b13016 parser](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/server-common.cpp#L1618-L1645)

The audit reassembled 18 terminal streams from nine model and request
groups. Each source group was tied to its exact native command or archived
launcher binding and clean Job closure. The 12 b13016 replies cover the
four Lantern Q4 and Q8 responses, six LFM3 Q4/Q6/QAD source responses and
two compact Qwen3 typed source responses. This check launched zero new
model requests. The later b11838 Lantern follow-up compared plain and
nested responses on its own CPU profile. It reproduced all five archived
b13016 answers byte for byte. [Native cross-runtime result](2026-12-16-qwen3-q8-lantern-nested-schema-native.md)
