# TTL cache precision and expiry boundaries

**Qwen4 35B Q4 high/512 passed 3/5** supplemental cases. Its exact
implementation converts the TTL to a float. The conversion rounded
the expiry one tick early in two cases with valid integer input.
The other **14 deployments passed 5/5**. They produced 12 distinct
passing implementations. Every deployment had previously passed the
34 frozen checks. [Exact guest results](2026-12-14-ttl-clock-boundaries.json)

| Supplemental case | Qwen4 Q4 high/512 | Other 14 deployments |
|---|---|---|
| Fractional clock and inclusive expiry | Pass | Pass |
| One-tick lifetime at clock reading 10¹⁸ | Early expiration | Pass |
| Lifetime above 2⁵³, with an exact expiry after the clock crosses zero | Early expiration | Pass |
| Purge an expired entry that was most recently used | Pass | Pass |
| Replace at capacity without evicting the live peer | Pass | Pass |

The integer cases use monotonic Python integers and exact addition.
The fractional case uses values that are exactly representable in binary
and tests that a read does not extend the deadline. The authored reference
passed all five checks. Controls that convert the clock or lifetime to
float each failed the two integer checks. The separate control that
only checks the least recent entry for expiry failed the most-recent
expiry case.

The 15 terminal requests contain 13 distinct selected sources. Each
source ran in a separate mount-free WASI guest. Deployments with identical
source bytes share a guest verdict. Both original requests and their
configuration rows remain distinct. This replay generated no model
responses and preserved all earlier scores.
[Original 34-check archive](2026-12-13-archived-ttl-cache.md) · [Exact matrix adoption](2026-12-14-ttl-clock-boundaries-adoption.json)
