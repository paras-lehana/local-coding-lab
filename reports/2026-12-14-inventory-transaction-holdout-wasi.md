# Python inventory reservation across rejected calls

[Six additional programs](2026-12-18-archived-invoices-and-stock.md)
passed both modes. The original sixteen remain separate below.

The original requests tested whether one reservation validates every
quantity, aggregates duplicate SKUs and updates stock atomically. This
replay tests what happens on the **next** reservation after a rejected
one. **16** original model implementations made
**576** calls across four sequences.
The replay used the exact Python extracted from each terminal reply.
All sixteen deployments finished both modes. [Original responses and frozen grades](2026-12-13-archived-python-inventory-and-invoice.md)

A stage passes when its return value or error, expected balance and
unchanged request list all match. Each implementation ran twice. One
run carried actual stock forward through the whole sequence. The other
reset stock to the expected opening balance before each stage. The
cases include overbooking after a valid line, validation after an
unknown SKU or insufficient stock, repeated zero quantities and a debit
above the exact integer range of a double.

The two-pass reference passed **18/18** in both modes. Deliberately
debiting one line at a time scored **3/18**
with carried stock and **11/18**
when balances were reset. A correct rejection return can still leave
the wrong balance. For **12** archived implementations,
carrying stock forward reduced the number of passing stages. The
Coder 7B answer returned False on a mixed-SKU overbook, but had already
lowered SKU a from 5 to 2. A subsequent valid request for exactly five
units then failed. With the expected balance reset, that retry passed.

Qwen3 8B Q4 and Phi-4-mini Q6 both held stock unchanged on all eight
rejections, but scored **17/18**. Each checked for a missing SKU before
validating a later Boolean quantity and returned False where the contract
required ValueError. Gemma 3 4B QAT's last group scored **6/18** carried
and **14/18** reset. It changed balances on four rejected requests.

## Results by deployment

| Deployment | Original checks | Carried stock | Reset stock | Rejections preserve stock, carried | Rejections preserve stock, reset | Requests preserved, carried |
|---|---:|---:|---:|---:|---:|---:|
| Dhir 2B Q4 no repack | 5/10 | 2/18 | 5/18 | 8/8 | 8/8 | 18/18 |
| Dhir 2B Q4 stock repack | 6/10 | 3/18 | 6/18 | 8/8 | 8/8 | 18/18 |
| Qwen2.5-Coder 7B Q4 GPU5 | 7/10 | 6/18 | 14/18 | 4/8 | 4/8 | 18/18 |
| Qwen3 1.7B Q6 GPU16K off | 3/10 | 1/18 | 8/18 | 8/8 | 8/8 | 18/18 |
| Qwen3 1.7B Q6 GPU16K cap 512 | 1/10 | 0/18 | 4/18 | 1/8 | 1/8 | 18/18 |
| Qwen3 4B Instruct 2507 Q6 | 8/10 | 10/18 | 15/18 | 5/8 | 5/8 | 18/18 |
| Qwen3.5 0.8B Q8 CPU | 4/10 | 1/18 | 4/18 | 8/8 | 8/8 | 18/18 |
| Qwen3.5 2B Q6 GPU25 | 9/10 | 13/18 | 16/18 | 6/8 | 6/8 | 18/18 |
| Qwen3.5 4B Q6 CPU4K | 9/10 | 13/18 | 16/18 | 6/8 | 6/8 | 18/18 |
| Qwen3.5 4B Q6 GPU33 | 9/10 | 13/18 | 16/18 | 6/8 | 6/8 | 18/18 |
| Qwen2.5-Coder 14B Q4 CPU | 10/10 | 18/18 | 18/18 | 8/8 | 8/8 | 18/18 |
| Qwen4 35B Q4 high, four expert layers on GPU | 10/10 | 18/18 | 18/18 | 8/8 | 8/8 | 18/18 |
| LFM2.5 1.2B Q6 CPU | 6/10 | 3/18 | 6/18 | 8/8 | 8/8 | 18/18 |
| Gemma 3 4B QAT Q4_0 GPU35 | 8/10 | 6/18 | 14/18 | 4/8 | 4/8 | 18/18 |
| Qwen3 8B Q4 GPU37 | 9/10 | 17/18 | 17/18 | 8/8 | 8/8 | 18/18 |
| Phi-4-mini Q6 CPU | 9/10 | 17/18 | 17/18 | 8/8 | 8/8 | 18/18 |

Qwen2.5-Coder 14B Q4 CPU and Qwen4 35B Q4 high, four expert layers on GPU passed every stage in both modes.

The pinned Wasmtime guest ran Python 3.12 with no host mounts, inherited
environment or network. A first candidate group exhausted **1,300,000,000**
fuel units before it emitted grades. The completed smaller groups used **3,900,000,000**
fuel units under the same 128 MiB guest memory cap, eight-second
timeout and host memory thresholds. The largest sampled guest working
set was **296.2 MiB** and the lowest sampled available host RAM
was **3.13 GiB**. All **2,277** earlier seals and their grades
were retained. These are archive replays. They add no native responses
or fresh editor, long-context, timing or seed results.

[Scenario inputs, exact source hashes, cases and guest receipts](2026-12-14-inventory-transaction-holdout-wasi.json) ·
[Matrix adoption](2026-12-14-inventory-transaction-holdout-matrix-adoption.json)
