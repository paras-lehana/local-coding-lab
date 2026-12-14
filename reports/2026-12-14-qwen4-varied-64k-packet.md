# Varied Qwen4 64K history with the same rules and edit

The repeated archive packet used **5,056 distinct lookup rows** at **49,123 input tokens**. Replacing its four background blocks with pinned public source from 13 repository files increased the prompt to **49,510 tokens**, about **0.8%** longer, and raised the lookup working set to **388,349 distinct rows**, nearly **77 times** as many. This pair exposes a lookup-cache workload that was absent from the repeated archive alone. [Verified token vectors and source pins](2026-12-14-qwen4-varied-64k-packet.json) · [Native repeated-background baseline](2026-12-14-hotrod-qwen4-64k-128k-native-ple-complete.md)

The native tokenizer verified cold, exact repeat, one middle-file edit and omission. The three fact-bearing files, question and edit are unchanged. The omission prompt has the original **67-token** vector. With a 1,024-token output reserve and 128-token margin, the varied prompt leaves **14,874 positions** in the 64K slot. Preserving its entire matching prefix after the edit would leave **24,885 tokens** to prefill. Peak tokenizer working set was **122.34 MiB**.

| Lookup metric | Repeated background | Varied source background |
|---|---:|---:|
| Actual input tokens | 49,123 | 49,510 |
| Distinct cold lookup rows | 5,056 | 388,349 |
| Estimated no-cache submissions at 512-token chunks | 39,037 | 610,875 |
| Cold/edit rows that cannot coexist at 32,768 cache rows | 0 | 355,660 |
| Cold/edit rows that cannot coexist at 131,072 cache rows | 0 | 257,357 |
| Cold/edit rows that cannot coexist at 262,144 cache rows | 0 | 132,024 |

The lookup numbers above come from the pinned hash and source-level request geometry. The subsequent native witness verified the uncached estimate and compared the 131,072- and 262,144-row settings. Full-model replies remain pending. Actual evictions and rereads depend on access order, chunking and restored prefixes. Measure exact facts, citations, absence handling, elapsed time, host memory and reader submissions in the same full-model run. [Native varied lookup results](2026-12-14-hotrod-varied-64k-native-ple-witness.md)
