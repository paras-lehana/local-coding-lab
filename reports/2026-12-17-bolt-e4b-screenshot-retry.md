# Nemotron 3.5 Bolt E4B Q4 screenshot replay

The same CPU model, projector and two original screenshot requests now
have complete replies. The previous attached-image run exited on the
3.25 GiB available-RAM floor after decoding the image. The retry raised
the entry floor from 6.25 to 7 GiB and retained the original stop floor,
8 GiB commit admission and 2 GiB resident ceiling. The Windows Job
closed with unchanged monitored events.

| Input | Whole request | First visible text | Media tokens | Exact grade |
|---|---:|---:|---:|---|
| Original PNG | 233.64 s | 14.73 s | 253 | Strict JSON, 11/12 diagnostic fields, correct build commit |
| Omitted PNG | 151.58 s | 2.48 s | 0 | Strict JSON, two invented diagnostics and incorrect build commit |

The projector finished 16 image batches. The two rows in the attached
reply had the expected severity, codes and source positions. One message
failed exact comparison. The two requests decoded at 0.781 and 0.785
tokens/s respectively. Available physical RAM and commit stayed above
4.76 and 9.24 GiB in the recorded samples. The CPU path used one 4K f16
K/V slot, no GPU layers, no drafting, and a 600 s limit for each case.

For screenshot copying with an explicit omission requirement, keep the
measured Qwen3.5-0.8B Q6/Q8 typed severity profiles as the reference.
They recovered 12/12 fields and returned exact omission in that fixture.
Those profiles include extra output constraints. To attribute the
difference to the model, repeat both with the very same schema and cue.
Bolt's separate passed audio controls still cover its two short recordings.

[Native evidence and resolved settings](2026-12-17-bolt-e4b-screenshot-retry-native.json) ·
[Previous image and omission run](2026-12-16-bolt-e4b-4k-screenshot.md) ·
[Qwen typed severity profiles](2026-12-16-qwen35-q4-4k-typed-severity.md) ·
[Bolt audio results](2026-12-17-bolt-e4b-4k-audio.md)
