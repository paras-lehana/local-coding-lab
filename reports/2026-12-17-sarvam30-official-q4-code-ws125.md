# Sarvam 30B official Q4 on a smaller CPU working set

**Keep this configuration out of the editor shortlist.** It reached
the full 20-minute coding deadline and repeated both filename errors.
The original 2 GiB working-set run stopped on low RAM before visible
code. The 1.25 GiB retry received exactly the same coding payload,
166-token render and server command. The starting desktop load varied.
The new attempt demonstrates feasibility for the measured interval,
with no evidence yet for correct completed code.

| Case | First visible text | Total | Result |
|---|---:|---:|---|
| Implement TTL/LRU cache | 76.78 s | 1,200 s limit | 2,956 visible characters. A code block was still open. No complete source or behavior score. |
| Copy the exact Hindi path | 73.44 s | 81.27 s | Returned `logs/today.txt` in place of `logs/आज.txt` |
| Preserve characters explicitly | 77.38 s | 126.58 s | Translated the path and repeated the instruction |

The server logged 772 generated tokens and 0.66 tokens per second when
the coding task was cancelled. The stream has no finish marker. The
parser's line-one error applies only to that unfinished reply.
There was no complete visible Python fence to
send to the isolated 34-check suite. The diagnostic grade is unset.
Both filename answers finished normally. Both contained wrong paths.

## Comparison with the community Indic IQ2_M

The earlier IQ2_M answer used 3,072 tokens in 972.52 s and exhausted its
output cap. It included a complete fenced implementation that can be
inspected separately. Neither arm delivered a qualifying raw-code
answer. The community pack also translated the filename on both matched
messages in 18.67 and 31.66 s. The test changed artifact lineage and
residency along with weight precision. Those timings cannot isolate the
effect of adding weight bits.

## Memory and next test

The official package contains six pinned GGUF shards. Each 4K CPU run
reserved 76 MiB of F16 attention KV. The retry kept native thinking
enabled with a 32-token budget. Across 1,025 samples the process reached
1.25 GiB resident and about 0.249 GiB private. The host retained at least
5.94 GiB available RAM and 11.17 GiB available commit. The native process
exited and the monitored Windows event history was unchanged.

The two literal variants have now been tested. The next useful comparison
is a required read of a synthetic file with the competing English filename
present, followed by a separate constrained final turn. A correct tool
call must preserve the exact path before any answer can count. Keep a
longer coding run in a separate cohort and compare the resulting saved
source against the original suite.

[Verified native evidence](2026-12-17-sarvam30-official-q4-code-ws125-native.json) ·
[Earlier RAM stop](2026-12-17-sarvam30-official-q4-coding-ram-stop.json) ·
[Community evidence](2026-12-12-sarvam30-compact-coding-and-hindi-verified.json) ·
[Disk sample](2026-12-17-available-ram-and-passive-sarvam-traffic.md) ·
[Ledger proof](2026-12-17-sarvam30-official-q4-code-ws125-adoption.json)
