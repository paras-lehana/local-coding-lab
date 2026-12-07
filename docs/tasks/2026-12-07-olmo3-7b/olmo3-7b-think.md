# Olmo 3 7B Think · first CPU results

The verified IQ4_XS weight made Olmo 3 7B Think the campaign's **35th response-observed trained identity**. The two short requests streamed actual model text. They reached a 96-token cap at the useful residency setting without a complete answer. The shipped template also omitted an OpenAI `read_file` schema. Those are the first issues to resolve before comparing coding quality. [Matched run evidence](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json) · [Trial plan](../../model-research/2026-12-07/olmo3-7b-think-plan.md)

## Working-set comparison

Both jobs used the same `b11838-noprefetch-cpu-v1` runtime, two CPU threads, no GPU layers, one 2,048-token slot and RAM f16 K/V. They supplied the same prompts, temperature 0, seed 73, disabled prompt reuse, a 96-token output cap and 55 s per-request deadline with cleanup allowance. Only the process working-set ceiling changed. Both Jobs closed and the complete reviewed Windows event interval was unchanged. [Exact receipt and matched request hashes](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

| Measure | 3 GiB ceiling | 5.5 GiB ceiling |
|---|---:|---:|
| Peak process residency | 3.00 GiB | 4.58 GiB |
| Minimum host RAM available | 7.86 GiB | 7.64 GiB |
| Peak observed process page fault count | 47.32 million | 1.21 million |
| First `content` event on `READY` | 15.375 s | 7.734 s |
| Greeting ending | Deadline after partial stream | 96-token output cap in 30.734 s · 4.13 tok/s |
| Hindi path ending | Deadline after partial stream | 96-token output cap in 37.969 s · 4.03 tok/s |

Both larger-residency streams used the normal `content` field for deliberation and reached the output cap before closing the thought. Neither delivered the requested literal as its final answer. The higher ceiling helps residency and timing on this PC. The Windows counter includes soft faults, so these numbers cannot measure disk reads directly. [Latency, SSE and memory evidence](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

## Model and KV details

IQ4_XS is **4,001,192,896 bytes** from quantizer revision `d5a1bf052bdb80f09cd79eee4d2037c3f8ced190` with SHA256 `8837762404945879ef3e7379d1f7a8bfc5c6935b581e8f8e31dbd9ac587dcaef`. The GGUF uses the `olmo2` loader for the Olmo 3 graph and embeds the byte-exact Ai2 template. It retains the configured **65,536-token** limit and pattern of **24 sliding and eight global attention layers**. Native logs show **3,812.44 MiB** mapped model buffers, **256 MiB** global and **768 MiB** sliding KV in RAM for the tested 2K slot. The observed reservation is **1 GiB** at 2K. The longer configured capacity, high-occupancy retention and physical cache-page growth still require measurement. [Model source](https://huggingface.co/allenai/Olmo-3-7B-Think) · [Verified local allocations](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

The first Windows process inventory check exceeded its prelaunch timeout and started no server. The retry passed a fresh inventory and produced actual streams. The initial template probe rendered identical prompts with and without `read_file`. No actual file call was sent through that template. The next arms evaluate native reasoning parsing and budget support, then a publisher-format alternative if the native probe gives no tool schema. [CPU setup and tool-format evidence](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

## Checklist

| Area | State |
|---|---|
| Provenance | **Verified.** Exact IQ4_XS bytes, source geometry and embedded template. |
| Short requests | **Observed.** Both reached a deadline or cap depending on residency. No passing literal result yet. |
| Real instructions and file tools | **Template probe failed standard schema delivery.** Matched native and alternative tool workflows still open. |
| Executable code | **Open.** Frozen TTL/LRU and independent code tasks are next after the reasoning check. |
| Context and cache | **Partial.** Observed native 2K size, global/SWA split and memory with the short prompts. Larger occupied contexts, cache quant and physical page measurement remain open. |
| Quantization and tuning | **Partial.** Matched 3 to 5.5 GiB CPU working-set pair, same weights and prompt. Parser budget, higher quant, more threads and CUDA remain open. |
| Advertised strengths | **Partial.** Thinking template delivered deliberation. Reasoning quality, code and exact Hindi final remain open. This checkpoint processes text. |
| Normal VS Code | **Open.** Still needs frozen attachments and saved code. |
| Decision and reproduction | **Keep for matched follow-up.** This is a new actual-response identity. Quality ranking remains unscored. [Exact artifact and run plan](../../model-research/2026-12-07/olmo3-7b-think-plan.md) |
