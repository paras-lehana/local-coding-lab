# LFM3 package comparison · resumed serial handoff

The earlier LFM3 observer closed before loading a model. Its 586
samples peaked at **5.17 GiB available**, below the **5.25 GiB**
load floor. The new observer is live behind the existing Qwen4
cache comparison and the compact Qwen3.5 4K scope. The compact
scope has since closed with an explicit capacity deferral. The
Qwen4 cache observer is still waiting for its upstream owner.

The experiment preserves the original sequence:

1. QAD awake prefix-cache comparison with eight native requests.
2. The four file-tool presentations on QAD Q4_0.
3. The same four presentations on Q4_K_M.
4. The same four presentations on Q6_K.

The package and fixture digests, **1.25 GiB resident ceiling**,
**5.25 GiB available RAM**, **12 GiB available commit**, and
**3 GiB running RAM stop** carry forward. Six handoff controls
verified process identity and refusal of inconsistent closure
records. Four existing authored input controls retain their
original request hashes. The new observer had sent zero model
requests at registration.

[Live observer and immutable inputs](2026-12-13-lfm3-after-current-qwen4-cache-registration.json)
· [Earlier admission closeout](2026-12-13-lfm3-package-window-and-compact-handoff.json)
· [Compact 4K closeout](2026-12-13-qwen35-q4-ws075-occupied4k-capacity-closeout.json)
