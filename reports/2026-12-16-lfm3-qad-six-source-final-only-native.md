# Disabling tool calls leaves the same QAD lookup as visible text

The final-only replay returned a literal tool-call block asking for
`lookup_region_name` with an empty code. It emitted zero structured
tool requests and no source answer. The raw response failed the
required JSON format, which left the facts and citations unscored.
[Exact native channels and grading evidence](2026-12-16-lfm3-qad-six-source-final-only-native.json)

Both tests used the same six verified source results and 2,440
input tokens. Both generated 274 tokens and byte-identical reasoning.
The usual tool-enabled continuation emitted the lookup as a native
tool request in **57.33 s**. With `tool_choice: none`, the same lookup
appeared as 97 characters of visible markup in **57.64 s**. No tool
was executed. The model ran on CPU under the same profile. The owned Jobs closed with matching monitored event
inventories and fresh weighted admission samples.

The next paired request keeps `tool_choice: none` and adds a native
typed JSON schema for the required answer fields. The schema supplies
field names and types. The original file text remains the source of
the values and citations. The test still measures use of earlier
reads and supplies no new file-discovery credit.
[Tool-enabled continuation](2026-12-16-lfm3-qad-six-source-continuation-native.md)
· [Tables](2026-12-16-experiment-tables-lfm3-qad-six-source-final-only-v1/index.md)
· [Adoption](2026-12-16-lfm3-qad-six-source-final-only-adoption.json)
