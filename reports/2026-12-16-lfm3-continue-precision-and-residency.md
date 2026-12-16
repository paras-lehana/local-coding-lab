# LFM3 four-file precision and resident-memory comparison

LFM3 Q6_K gave the strongest completed compact answer on the four
frozen Continue attachments, **5/6 review items**, but took **456.64 s**
under a 1.25 GiB resident limit. Stock Q4_K_M completed in **54.57 s**
and scored **3/6**. QAD Q4_0 scored **4/6** in **55.74 s**. The three
completed answers exceeded the 250-word requirement.

| Weights | Resident cap | First visible | Whole request | Native decode | Review |
|---|---:|---:|---:|---:|---|
| Q4_K_M | 1.25 GiB | 13.68 s | 54.57 s | 15.07 tok/s | 3/6 |
| QAD Q4_0 | 1.25 GiB | 17.19 s | 55.74 s | 16.02 tok/s | 4/6 |
| Q6_K | 1.25 GiB | 80.97 s | 456.64 s | 1.69 tok/s | 5/6 |
| Q6_K | 1.50 GiB | 25.81 s | Host RAM stop | 6.53 tok/s at the last logged progress point | Open |

All four requests carried the four hash-verified sources into the
same 507-token render, with one 4K CPU slot, a 128-token native
reasoning budget and a 1,024-token output allowance. The Q6 pair
used the same request and native command. Both guards retained a
1.25 GiB Job and process private-commit ceiling. The 1.50 GiB
arm used the earlier reviewed 1.50 GiB entry requirements for
available physical RAM and commit.

Q6 at 1.25 GiB explained the falsy-value guard, the dropped unknown
keys, shared nested data and both Python rule paths. It listed all
four attachments. Its suggested tests incorrectly treated an
empty dictionary argument as a non-dictionary value. Stock Q4
misread the falsy guard, proposed an incorrect dictionary merge
test, and left out the Claude router while listing an unattached
superseded rule as a source. QAD's separate 4/6 score retains its
own failures. [QAD reasoning comparison](2026-12-16-lfm3-qad-continue-read-only-reasoning.md)

At the smaller cap, three samples found a median of **528,437 model
page faults/s** and zero host page reads/s. At the larger cap, the
median fell to **4 model page faults/s**. Host page reads rose to
88–217/s across those larger-cap samples. The owned process reported
zero read bytes/s in all six samples. The data support a soft-fault
explanation for the smaller-cap slowdown during the sampled windows.
The source of the host reads at the larger cap remains unverified.
[Windows working-set and page fault definitions](https://learn.microsoft.com/en-us/windows/desktop/Memory/working-set)

The larger run sent the same first 724 visible characters as the
complete smaller-cap reply. It emitted 294 tokens at the last
logged progress point and had no terminal answer. Available RAM
fell from **5.812 GiB** at admission to **3.144 GiB**, crossing the
3.25 GiB guard. The original Job closed cleanly and the Windows
event snapshot was unchanged. The 1.25 GiB run finished with
**4.617 GiB** minimum available RAM. Peak private Job commit was
about 0.205 GiB in both cases. The next 1.50 GiB admission requires
6.5 GiB available RAM to cover the observed drop plus margin.
The measured retry peaked at 5.588 GiB and sent no requests.
[Retry admission](2026-12-16-lfm3-q6-ws15-guarded-headroom-admission.json)

The original Q6 registration transcribed an incorrect SHA-256.
Full file verification rejected it before launch. The measured
run uses the same previously verified artifact and reads its pin
from the earlier native model report.

[Q6 full native response](2026-12-16-lfm3-q6-continue-read-only-thinking128-native.json)
· [Paired ownership, stream and memory audit](2026-12-16-lfm3-q6-continue-working-set-audit.json)
· [Q6 ledger adoption](2026-12-16-lfm3-q6-continue-working-set-adoption.json)
· [Stock Q4 native response](2026-12-16-lfm3-q4-continue-read-only-thinking128-native.json)
· [Stock Q4 quality review](2026-12-16-lfm3-q4-continue-read-only-thinking128-audit.json)
· [Q4 ledger adoption](2026-12-16-lfm3-q4-continue-read-only-thinking128-adoption.json)
· [All configurations](2026-12-16-experiment-tables-lfm3-q4-continue-read-only-thinking128-v1/index.md)
