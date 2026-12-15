# Bonsai 2.5 27B: CPU weight loading and context checkpoints

The **5.994 GB PTQ1_0** checkpoint answered the exact greeting on the
Windows CPU with **initial mmap prefetch disabled** and
**`--ctx-checkpoints 0`**. Readiness took **14.04 s**. The request took
**17.19 s**, with first visible text at **14.76 s** and decode at
**0.41 tok/s**. The 19-token prompt ran at **1.29 tok/s**. This qualifies
the local CPU setup for short requests. Coding, MTP and multi-turn
context quality remain open. [Exact settings and evidence](2026-12-15-bonsai-prism-weighted-loader-controls.json)

| Loader and server checkpoints | Observed result | Initial → lowest free RAM | Initial → lowest available commit |
|---|---|---:|---:|
| Shipped loader, default checkpoints | Physical RAM stop during initial mmap. No generation request. | 5.58 → 1.57 GiB | 9.42 → 5.36 GiB |
| No-prefetch loader, default checkpoints | Server ready in 13.95 s. A 149.626 MiB slot checkpoint was logged during prefill. The commit guard closed the request before an answer. | 5.95 → 3.01 GiB | 9.26 → 7.98 GiB |
| No-prefetch loader, checkpoints zero | Exact `READY` with normal finish. No slot checkpoint was logged. | 6.09 → 3.12 GiB | 9.31 → 8.03 GiB |

All three tests used one 4,096-token slot, CPU f16 KV, six CPU threads,
mmap, microbatch 128, and drafting and thinking off. The 2.75 GiB
working-set cap, 2.50 GiB physical RAM stop and 8 GiB available commit
stop were retained. The compact scheduler patch was present in
`ggml-base.dll` with its opt-in off. Each owned Windows Job closed, and
each before/after event capture matched.

## What changed

1. **Loader.** The shipped loader entered tensor mapping just before
   system memory fell by roughly 4 GiB, with its own working set below
   111 MiB. The separate build logged that it disabled initial prefetch,
   mapped 5,705.56 MiB of weights and reached readiness. Mapping and
   normal page faults remain active. Windows cache state and admission
   memory differed between runs. The comparison did not observe the
   original Windows prefetch call directly.
   [Pinned loader](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/src/llama-model-loader.cpp)
   [Pinned Windows mapping code](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/src/llama-mmap.cpp)
2. **Slot checkpoints.** `--cache-ram 0` already disabled the separate
   prompt cache in all arms. `--ctx-checkpoints 0` disabled snapshots
   held for rollback and prompt reuse. The active f16 KV cache remained
   configured. The successful arm's observed private memory peaked at
   **1.097 GiB**, versus **1.253 GiB** in the run that logged a snapshot.
   Different host headroom and a single completed reply limit the causal
   and multi-turn conclusions. The successful arm cleared the commit
   floor by only about **32 MiB** at its lowest recorded point.
   [Pinned server implementation](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/tools/server/server-context.cpp)
3. **Binary qualification.** The first bounded build hit an MSVC heap
   error compiling `unicode-data.cpp`. The serial retry used a
   **640 MiB process / 720 MiB Job** build cap and succeeded. The rebuilt
   DLL matched all **296 named exports and ordinals** and all **192
   distinct named imports** used by the three verified server
   dependents. The isolated CPU-only closure passed the same help check
   with only `llama.dll` replaced. [Patch and scope](../experiments/llama-mmap-prefetch/README.md#prism-b12303-port-for-bonsai-25)

## Next measurements

Run a small source-grounded coding request on the qualified plain CPU
control and compare the exact same request with the pinned external MTP
head loaded with proposals blocked, then with one and three proposals.
Record first visible output, prefill and decode, drafted and accepted
tokens, memory, and the frozen behavior check. Re-enable one checkpoint
on a separately admitted multi-turn run to measure retained state and
the cost of parsing a changed file again.
[Draft controls](2026-12-14-bonsai-complete-mtp-draft-and-controls.md)
