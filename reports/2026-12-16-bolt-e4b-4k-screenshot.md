# Bolt E4B screenshot decoding on Windows CPU

Bolt E4B decoded the frozen screenshot into **253 image tokens in
16 completed batches**. Available RAM reached **3.196 GiB** while
the reply was generating. The **3.25 GiB** running guard closed the
Job before a complete answer. The successful image decode establishes
delivery of the screenshot. Its OCR and code-diagnostic grade remains open.

| Case | Image tokens | Terminal | Result |
|---|---:|---|---|
| Image omitted | 0 | Natural stop in 154.79 s | Valid JSON invented two diagnostic rows and a build commit |
| Screenshot supplied | 253 | Available RAM stop | No complete answer |

The independently bounded profile used one 4,096-token CPU slot,
the pinned Q4_K_M weights and BF16 projector, mmap, and 2 GiB process
and Job commit limits. The original screenshot and omitted-image
packets retained their 1,024-output-token and 600-second request limits.
At entry Windows had **6.729 GiB** available RAM and **8.660 GiB**
available commit. Peak measured process commit was about **1.785 GiB**
and minimum system available commit was **6.333 GiB**. The checked
Windows event inventory was unchanged and the native Job closed empty.
The API reported both vision and audio capability. Audio recognition
still needs the spoken-configuration control.

The collector's legacy image marker did not recognize the batched
encoder. The separate native log review matched each decode start to
its success record and found one completed image chunk. The attempted
paging counter sample met the scope after closure and produced no
usable interval.
[Verified native evidence and exact requests](2026-12-16-bolt-e4b-4k-screenshot-native.json)
[Pinned projector transfer and original 8K disposition](2026-12-12-bolt-e4b-projector-transfer-and-media-outcome.json)

Use **7.0 GiB available RAM** for a fresh Bolt retry with the image
first and the same running stop. This accounts for the observed
entry-to-stop change and gives a margin above 3.25 GiB. Keep the audio
fixture separate. The smaller Qwen3.5 Q6 projector trial uses the same
screenshot and omission prompts so its image delivery can be checked
on this host while Bolt waits for headroom.
[Ledger adoption](2026-12-16-bolt-e4b-4k-screenshot-adoption.json)
[All configurations](2026-12-16-experiment-tables-bolt-e4b-4k-screenshot-v1/index.md)
