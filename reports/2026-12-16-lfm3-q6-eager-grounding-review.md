# LFM3 1.7B Q6 reads all six files and exhausts its final output budget

LFM3 read all six frozen instruction, policy and host files in order.
Each exact body reached a subsequent native request. The seventh turn
used all 1,024 output tokens in 716.77 seconds and returned zero visible
answer characters. The complete workflow ran for 1,153.39 seconds
within its 1,200-second limit. Facts, citations and saved-code behavior
remain unscored for this configuration.

| Observation | Measured |
|---|---:|
| Required files delivered | 6/6 |
| Native requests | 7 |
| Initial rendered input | 524 tokens |
| Final rendered input | 2,117 tokens |
| Reused input on the final turn | 1,926 tokens |
| Final visible answer | 0 characters |
| Final termination | Output limit |
| Minimum available system RAM | 4.20 GiB |
| Minimum available commit | 8.03 GiB |
| Peak sampled server working set | 1.00 GiB |
| Peak sampled server private memory | 0.254 GiB |
| CPU F16 attention K/V | 101 MiB |
| CPU recurrent state | 0.61 MiB |

The 8K CPU slot used the stock Q6_K file, four CPU threads, a 1 GiB
working-set cap and the native template's default reasoning. Three eager
tool schemas were present in the opening. There was no GPU offload. The
5,000-second Windows Job envelope preserved the reviewed ownership and the
1,200-second workflow deadline. The owned process exited and the monitored
Windows event history matched before and after the test.

This test shows that the model could follow the file router and receive
exact returns. It never delivered an answer to grade. The separate 128-token
typed replay already produced a final but scored 3/9 facts and 1/8 citations.
For another LFM3 comparison, keep the original live read sequence and
bound the final turn's reasoning separately. Compare exact facts and
citations against the same Qwen4 fixture before using LFM3 for a saved edit.

[Native stream hashes, tool receipts and measurements](2026-12-16-lfm3-q6-eager-grounding-review.json) · [Earlier typed replay](2026-12-16-lfm3-q6-literal-typed-no-tools-pair.md)
