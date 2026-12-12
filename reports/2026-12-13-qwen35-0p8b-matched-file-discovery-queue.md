# Qwen3.5-0.8B Q6 and Q8 file-discovery comparison

The original Q8 file trial claimed six reads after issuing zero tool calls.
This comparison asks whether that failure repeats on the current CPU-only
runtime, whether changing weight precision affects it, and whether a model
can follow the linked instructions when its opening prompt names only
`AGENTS.md`. [Original measured file result](2026-12-04-qwen35-0p8b-q8-cpu0-file.json)

| Presentation | Opening render | Render with an authored root return |
|---|---:|---:|
| Original question plus all six available paths | 2,778 bytes | 3,729 bytes |
| Same question with the available-path list removed | 2,621 bytes | 3,572 bytes |

The **157-byte reduction** is a measurement of the offline rendered prompt.
The Q6 and Q8 render hashes agree in each same-presentation pair. Both use
the verified shared embedded template with thinking off. The standard
collector recreated the original six-path request after normalizing the
model alias. The root-only request changes just that path list. All four
requests use the same question, read-only tool definition and exact six
available source bodies. The authored continuation contains the exact
line-numbered root return. Actual retrieval and answer quality remain open.

Four scripted loopback cases verified **28 HTTP requests** and **24 exact
file returns** carried into requests with terminal response events. The
script returned one planned file call per turn and an authored final.
The control establishes transport behavior, with zero model requests and
zero model grades. Offline control receipt SHA-256
`dc8ae47e07943a7dddd1c338d1e10fd8e4bd418c30a0e081daf52a4d72ea8c27`.

## Native sequence and scoring

1. Wait for the registered matched coding observer to close. Preserve its
   exact receipt and investigate any incident or ownership stop before
   proceeding. [Coding queue](2026-12-13-qwen35-0p8b-matched-frozen-coding-queue.md)
2. Recheck 6 GiB available RAM, 12 GiB available commit and the existing
   disk floor. Run the original six-path Q6 and Q8 arms, then their root-only
   counterparts, in four fresh owned Jobs. All retain the same one-slot 16K
   CPU q8 KV profile, 2 GiB working-set ceiling, thinking off, seed 73,
   temperature zero, 2,048 output tokens per turn, and the original
   600-second whole-workflow deadline. Keep the existing 3 GiB running RAM
   floor and reviewed Windows event checks.
3. Confirm the opening payload and every source body actually carried into
   a follow-up. Score route order, facts, exact citations, absence handling,
   JSON format and claimed-read honesty separately. A timeout preserves
   successful tool-return observations and leaves final-answer grades open.
   Any later changed-file or VS Code run gets its own scope.

At registration the observer was live and waiting, with zero native attempts.
The plan acknowledgement SHA-256 is
`7440031f8414e740ec27855da99696de35d03a1f9850e552e963581147198f02`.
[Per-model checklist](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md)
