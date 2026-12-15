# Sarvam-1 preserved the edited filename in its input tokens

All four Sarvam-1 IQ4_XS cache setups received the exact Hindi filename
at 7,642 input tokens. Each returned an altered spelling. The cold
and repeated requests contained `logs/आज.txt` and returned
`: logs/today.txt`. The middle edit changed the input to
`logs/कल.txt` and the reply became `: logs/kal.txt`.
These 12 exact-path attempts failed in both precisions and cache placements.
[Exact archive checks](2026-12-16-sarvam1-raw-path-audit.json)

The edit changed a single vocabulary ID, **46345 to 11253**, at
zero-based position **3,824** before BOS. The two vocabulary pieces
are exactly `आज` and `कल`. All four servers
reported **3,825 cached** and **3,817 fresh** tokens on the edited
request. The changed token was in the fresh portion. The exact repeat
cached **7,641** tokens. The archived processed prompt echoes likewise
contained the supplied Unicode path. Reusing the prefix did not skip
the changed token in these runs.
[Original cache and timing measurements](2026-12-07-sarvam1-iq4xs-occupied-cache-and-demos.json)

| Request treatment | Exact path replies | What was observed |
|---|---:|---|
| Short original Hindi and English prefixes at 2K, 4K and 8K configured context | 0/6 | A translated filename with a changed relative path or an instruction delimiter. |
| Short Hindi and English worked examples | 2/2 | The example used the other filename. Both replies copied the target's exact path. |
| 7,642-token cold, repeat and changed-path turns | 0/12 | The changed reply tracked the edited value while altering its spelling. |
| No-source 12-token controls | Outside exact-path score | Three natural stops with `"log.txt"`. The GPU Q8 arm reached its cap after emitting `: logs/2019-01-01T00:00:00Z`. |

The audit verified **24** original request and response SHA-256 pairs,
native token counts, timing fields, stop reasons and decoded path
occurrences. It read the 68,096 vocabulary entries and BOS metadata
from a **4 MiB** range of the exact prior GGUF revision. The range
includes the start of tensor data. The audit parsed the metadata and
loaded no weights. The short example arms changed wording as well as
showing a demonstration. The archived result leaves the example's
independent effect and any long-input benefit open.
[Pinned GGUF conversion](https://huggingface.co/bartowski/sarvam-1-GGUF/tree/3bcf10bf1d019a55a8824cb648eb1b990a05ed41)
[Publisher's raw-completion scope](https://huggingface.co/sarvamai/sarvam-1#sarvam-1)

The next matched Sarvam-1 path trial keeps one final-query wording and
samples it with and without a worked example at short and occupied
lengths. Use both Hindi filenames as targets and swap which is used
in the example. A name-match check should compare the literal output
code points. Start with the archived GPU Q8 profile after the exact
IQ4_XS artifact is restored and the run has a fresh admission review.
The weighted queue and the distinct Sarvam-30B tokenizer comparison
retain their existing scopes.
