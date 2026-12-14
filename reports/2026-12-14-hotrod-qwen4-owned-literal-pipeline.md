# HotRod Qwen4 first-reply transport on Windows

A collector now checks the frozen HotRod serve request inside the
existing Windows Job helper. The task uses the same **28 input tokens**,
**2,048-position int8 KV** slot, no draft and a 16-token output cap.
Seven real pipe controls ran with a synthetic child and the installed
Qwen4 tokenizer. They passed in **2.062 s** with **157.22 MiB** peak Job
commit. The exact model has yet to load through this collector.
[Control evidence](2026-12-14-hotrod-qwen4-owned-literal-pipeline.json)

## What the native source changed

The engine emits `INFO` before `READY`. The collector verifies
effective context, KV format, residency, expert slots, verifier width,
lookup drafting and prefill cap before sending any prompt bytes. The
earlier simulated checker refused this first frame. With that frame
removed, it still refused the cold `RESUME 0` frame. The revised
collector also records `PP`, `REUSED 0`, token IDs and `DONE`.
[Startup metadata](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/program/generate.cpp#L14084-L14174)
· [Cold prefill frames](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/program/generate.cpp#L16694)

On the real tokenizer, the raw IDs **44061, 248046** decode to
`READY<|im_end|>`. The collector keeps both IDs and the end marker in
the raw evidence, decodes only ID **44061** for visible grading, and
requires a `stop` terminal with matching counters and a clean exit.
The preserved positive transcript used that exact pair.
[Token emission and EOS handling](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/program/generate.cpp#L19609-L19624)

| Control | Result |
|---|---|
| Expected settings, exact literal and EOS | Pass |
| Wrong effective KV format | No request sent |
| Output cap reached | Collected, without a literal pass |
| Exact visible text followed by exit 17 | Collected, without a literal pass |
| Native error frame | Refused |
| Pipe ends before `DONE` | Refused |
| Token sent after EOS | Refused |

The [collector](../experiments/strata/hotrod_literal.py) runs as a
worker inside the already admitted Windows Job. The parent owns
the wall deadline and process limits. Raw stdout and diagnostic
stderr go to separate files. The regular offline tests exercise
frame validation and preserve the exact request and shutdown bytes.
All **562** offline tests passed, and the PowerShell parser accepted
all three repository scripts.
The silent-child control initially deferred when available RAM dropped.
After two eligible samples, the parent started a child that remained
silent before readiness. The five-second wall deadline stopped the
blocked read and emptied the Job in **5.015 s**. The peak Job commit
was **22.79 MiB**. The first full model Job still follows the existing
native admission sequence.
[Deadline and process cleanup evidence](2026-12-14-hotrod-qwen4-owned-pipe-deadline.json)
