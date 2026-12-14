# First Windows HotRod Qwen4 request in the serial queue

Registered the pinned 28-token request behind the existing Qwen4 ordinary
versus NTFS-alias comparison, which itself follows LFM3. The new observer
was verified live by process identity, program, and plan hash. It waits
for the exact predecessor's terminal evidence and an empty inference slot.
The first native request has yet to reach the engine.
[Registration and rehearsal receipt](2026-12-14-hotrod-native-literal-registered.json)

The later admission check found that the Strata-named Python wrapper
was classified as a running engine while its HotRod observer was waiting.
The lab archived its receipt, closed the owned idle observer and relaunched
the same plan from the neutral Python environment. The idle check then
reported zero engines, and all three queue positions retained their order.
The subsequent LFM3 sample had 4.71 GiB available against its 5.25 GiB
floor. [Interpreter handoff and live admission sample](2026-12-14-hotrod-observer-interpreter-handoff.json)

A one-time working-set trim touched only the idle HotRod observer. Its
sampled resident size dropped from **33.54 MiB** to **12 KiB** after two
seconds. Its private commit stayed at **23.45 MiB**, and the same observer
remained live. No processes were terminated.

The Windows Job rehearsed the last step with the production collector,
real tokenizer, frozen request bytes, and a CPU-only stand-in.

| Ready-state control | Result | Owned Job wall time |
|---|---|---:|
| Resource snapshot passes | Exact visible READY and correct EOS. The Job closed. | 1.797 s |
| Available RAM falls to 2.9 GiB after readiness | The collector sent zero request bytes. The Job closed. | 1.704 s |

The collector now allows the launcher to check resources after it verifies
INFO and READY and before it writes the first GEN bytes. The native
pre-send check verifies the engine reports zero expert cache and zero
resident expert arena, and that the engine and host see free VRAM above
the same 1,024 MiB floor. The CPU rehearsals loaded no GPU model.
[Collector](../experiments/strata/hotrod_literal.py)

For this first GPU attempt the admission uses the existing Qwen4 safety
references of **7 GiB available RAM**, **12 GiB available commit** and
**7,000 MiB free VRAM**. The two qualifying samples and a fresh final
check precede the owned startup. During startup and generation, the
guard checks physical RAM, commit, VRAM, temperature and Windows stop
events. The full original history still contains all **25** reviewed stop
records. The deadline is **600 s** and owned process and Job commit have
separate caps of **3 GiB** and **4 GiB**. Actual GPU-fit and performance
remain to be measured.

The first run keeps the existing command, INT8 KV, 2,048 positions,
128-token prefill chunk, depth-64 lookup and 131,072 cached rows. The
launcher clears inherited CUDA and Strata tuning variables and turns off
learned look-ahead, profile learning and CPU prefill share for this
baseline. Compare those mechanisms separately after a completed first
reply. The measured lookup results carry their own CPU-only scope.
[Exact command](2026-12-14-hotrod-native-command-qualification.md)
· [Lookup results](2026-12-14-hotrod-qwen4-ple-io-witness.md#six-file-instruction-prompts)
