# Sarvam-M and Param2 literal response timing

Sarvam-M IQ2_XS with thinking off gives the stronger raw literal result
in this small comparison. Thinking on exposed pre-answer text in the
visible content field. The verified answer began **253.17 s** after
the first visible text for the greeting and **391.23 s** after it for
the Hindi path. Param2 Q2_K produced a single exact reply, the Hindi
literal with the explicit system message and publisher sampling.

## Four profiles

All rows use the archived 4K CPU f16 configuration, seed 73 and a
512-token output allowance. Each arm includes a greeting and Hindi
path with thinking off and on. The four arms preserve the same user
message bytes for each case. Param2's extra system and sampling arms
have their own input rendering and generation settings.

| Profile | Raw exact | Native stops | Verified final start, English off/on | Verified final start, Hindi off/on |
|---|---:|---:|---|---|
| Sarvam-M IQ2_XS | 2/4 | 4/4 | 5.84 s / 263.88 s | 10.47 s / 403.17 s |
| Param2 Q2_K, user only | 0/4 | 1/4 | No exact final | No exact final |
| Param2 Q2_K, explicit system and greedy | 0/4 | 3/4 | No exact final | No exact final |
| Param2 Q2_K, explicit system and publisher sampler | 1/4 | 2/4 | No exact final | No exact final / 20.20 s |

The two thinking-on Sarvam-M timings use the publisher's documented
suffix split and are a **4/4** diagnostic when combined with the two
thinking-off successes. Both Sarvam-M on replies reached a native stop
and contained one visible closing think tag and no separate reasoning
field. On the Hindi-on case, visible content first appeared at
**11.94 s** and the full request took **417.30 s**. The Param2 sampled
Hindi-on reply used a separate reasoning field. Its first exact final
character appeared at **20.20 s** and the request stopped at **20.69 s**.
The other three sampled cases failed the exact-output contract.

## Evidence and follow-up

Reconstructed the visible and separate reasoning fields from **16**
saved native event streams. Request and response hashes, finish
reasons, usage and timing matched their original reports. Seven authored
controls cover split markers, the marker and final arriving together,
duplicate markers, output limits, an existing separate reasoning field,
incorrect suffixes and opt-in. Final-start timing is assigned only
after the completed literal passes its registered output condition.
The original raw ranks and result values are preserved.

Use Sarvam-M thinking off as the candidate for exact short multilingual
identifiers. Keep the Param2 sampled result for a held-out comparison
with more Hindi paths and seeds before preferring it. Both models still
need real-file and executable coding trials. Current archive work added
**16** diagnostic attempts with zero new model requests.

[Per-case hashes and timings](2026-12-14-sarvam-m-param2-literal-stream-replay.json)
· [Matrix adoption receipt](2026-12-14-sarvam-m-param2-literal-stream-replay-adoption.json)
· [Sarvam-M original report](2026-12-10-sarvam-m-iq2-cpu4k-first.json)
· [Param2 original sampler report](2026-12-10-param2-q2-explicit-system-sampler.json)
