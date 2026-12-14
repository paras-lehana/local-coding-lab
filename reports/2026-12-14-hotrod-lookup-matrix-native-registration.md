# Matched HotRod lookup modes queued for weighted generation

The installed HotRod parser accepted three profiles with CUDA hidden.
All three use the installed Qwen4 Q4_K_M files, one 2K INT8 slot,
mapped experts, the same 28-token request and a 16-token reply cap.
The direct arm keeps 131,072 reader-cache rows at depth 64. The
mapped arms change lookup placement, with one additional arm that
disables the prefetched mapping hint.

| Arm | Changed launch option |
|---|---|
| Direct | `--ple-io direct` |
| Mapped with prefetch | `--ple-io mmap` |
| Mapped demand reads | `--ple-io mmap --no-ple-prefetch` |

Before the runner sends the literal, it checks the native readiness,
the pinned 160,003,584-row table identity and route-specific startup
diagnostics. Direct requires its expected SSD keepalive line. Mapped
requires the common table readiness line and no direct-only diagnostics.
The mapped variants bind the prefetch choice through the checked
argument vector. The pinned command disables automatic fallback and
the startup speed probe for all three arms.

Three authored transcripts passed the request and returned the exact
synthetic `READY` body. Four controls withheld the request for a wrong
lookup mode, missing direct proof, missing table readiness or fallback.
The installed parser ran separately in short hardware-disabled Windows
Jobs. These checks prepare the comparison. The first weighted arm
still needs admission and a native reply.

The live observer follows the verified Bolt and LFM3 work. Each arm
requires two qualifying memory samples before handoff and checks again
immediately before engine spawn. The existing **7 GiB RAM**, **12 GiB
available commit**, **7,000 MiB free VRAM** and **12.5 GiB disk reserve**
remain in force. The earlier prelaunch observer was superseded before
any native child started. A clean but incorrect reply remains a scored
outcome, so the subsequent arms can still run.

The user message is `Reply with exactly READY.` The frozen native
serve request is the following line with one LF at the end.

```text
GEN 16 248045,8678,198,24342,286,4879,369,716,310,974,13,248046,198,248045,846,198,20206,440,6681,82385,13,248046,198,248045,74455,198,248068,248069
```

The matching process arguments use `--gpu 0 --serve --max-context 2048 --kv
int8 --kv-resident 0 --ple-row-cache 131072 --ple-inflight 64
--mmap-experts --resident-budget-gib off --expert-cache 0 --prefill
128 --short-read 0 --prompt-cache 0 --spec 2 --suffix-draft 0
--greedy`. Pass the reviewed pack and first GGUF shard with
`--pack` and `--native`. Apply the lookup flag from the table, set
`STRATA_PLE_PROBE=0` and `STRATA_PLE_AUTO_MMAP=0`, and check the
startup evidence before sending the request.

[Exact parser controls and live registration](2026-12-14-hotrod-lookup-matrix-native-registration.json) ·
[Measured unweighted lookup](2026-12-14-hotrod-qwen4-mapped-lookup.md) ·
[Startup evidence check](../experiments/strata/hotrod_ple_mode.py)
