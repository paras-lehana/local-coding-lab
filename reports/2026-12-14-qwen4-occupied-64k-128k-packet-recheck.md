# Qwen4 64K and 128K occupied prompt checks

The pinned Qwen4 template and native CPU tokenizer reproduced the eight
frozen cold, repeated, edited and omitted-source inputs. The full
64K-slot prompt has **49,123 tokens**. The full 128K-slot prompt has
**98,332 tokens**. Both leave room for a 1,024-token reply and a separate
128-token margin. The first offline attempt stopped at the renderer
because its input lacked the explicit empty tool list and thinking
setting. Supplying those fields reproduced every original render hash.
[Exact request and token-vector hashes](2026-12-14-qwen4-occupied-64k-128k-packet-recheck.json)
· [Original calibration](2026-12-08-qwen4-35b-q4-16k-to-128k-vocabulary-only.json)

| Configured slot | Full prompt | Exact prefix before middle edit | Fresh tokens even with full prefix reuse | Spare after reply and margin |
|---|---:|---:|---:|---:|
| 65,536 | 49,123 | 24,470 | 24,653 | 15,261 |
| 131,072 | 98,332 | 49,076 | 49,256 | 31,588 |

Cold and repeat have identical token vectors in both slots. The edit
changes four IDs and preserves every byte outside the regional value.
The omitted-source control has the same 67-token vector in both slots.
These prefix lengths give upper bounds on reuse. Actual reuse and the
correct changed-rule answer require a weighted native run.

The larger packet crosses the general short-context runner's 65,536-ID
limit. The [occupied packet verifier](../scripts/verify_occupied_context_packet.py)
uses the exact input length and explicit one-slot capacity. It checks
the rendered SHA-256, every integer ID via the vector hash, and output
headroom. The regression tests accept 98,332 IDs in the planned 128K
slot and reject a smaller slot, multiple slots, a missing reserve or
changed bytes. This offline pass used the frozen slot sizes. The live
pass must use the server's observed `/props`, `/apply-template` and
`/tokenize` data before sending any generation request.

The tokenizer peaked at **123.23 MiB** working set with zero weight
tensors. There were zero generation requests. KV placement and
residency were unmeasured. Extrapolating the measured 16K CPU q8_0
allocation gives about **913 MiB** at 64K and **1,763 MiB** at 128K,
including the original 63.09 MiB recurrent arena. The projection leaves
out weights, workspace and Windows page-cache behavior.
[Measured 16K allocation](2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)

Resume after the exact 12K checkpoint comparison and the 24,570-token
32K control. Keep the 1,200 s scorecard distinct from any longer
diagnostic. Measure cold prefill, restored prefix bytes, the edited
rule and exact omission response with the slot's actual memory
counters before advancing to the next rung.
