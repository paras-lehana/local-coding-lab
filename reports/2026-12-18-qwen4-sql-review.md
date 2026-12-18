# A correct Qwen4 query needed a performance review

Qwen4-35B-A3B Q4_K_M high got the right report for every test
customer. Its query used **97,700 SQLite virtual machine steps** on
the 32-customer database without secondary indexes. I changed how
it gets the latest order. The most effective rewrite used **10,200
steps** on the same data, about **90% less measured work**. All
four versions satisfied the original twenty cases, five edge cases
and four scale checks.

[Original ranking](2026-12-18-sqlite-scale.md) ·
[Four guest results](2026-12-18-qwen4-sql-review.json) ·
[Workload](../benchmarks/checks/sql_scale.py) ·
[Verifier](../scripts/verify_sql_scale.py)

## What changed

The generated query already totaled line items and refunds
independently. That avoided double counting. It ranked paid orders
by descending timestamp and order ID, then ran a correlated lookup
for the rank-one order for each customer. I kept the same input,
amount calculations and ordering contract in each review variant.

| Query | 8 customers | 8 indexed | 32 customers | 32 indexed |
|---|---:|---:|---:|---:|
| Original scalar lookup | 7,900 | 7,300 | 97,700 | 86,800 |
| Explicitly materialize the ranking CTE | 3,200 | 3,100 | 14,700 | 14,300 |
| Join the rank-one order for each customer | 3,200 | 3,100 | 12,800 | 12,300 |
| Aggregate ranked orders directly | 2,600 | 2,500 | **10,200** | **9,700** |

Materializing the ranking alone reduced much of the observed work.
The last variant carries the order's net cents through the ranking,
then computes all three report fields from the same joined rows.
The following is an illustrative final aggregation. It assumes
`ranked` already contains one row per paid order, with the latest
order assigned `rn = 1`.

```sql
SELECT c.id AS customer_id,
       COUNT(r.order_id) AS paid_order_count,
       COALESCE(SUM(r.net_cents), 0) AS net_cents,
       MAX(CASE WHEN r.rn = 1 THEN r.order_id END) AS latest_paid_order_id
FROM customers AS c
LEFT JOIN ranked AS r ON r.customer_id = c.id
GROUP BY c.id
ORDER BY c.id;
```

Keep the left join so a customer with no paid orders survives.
Count a non-null order identifier so that customer gets zero.
The aggregate over the one matching rank returns the latest order
ID. In the absence of any matching order it stays NULL.

## What the result supports

All four independent guest executions used SQLite 3.42.0. The
control repeated the original packet byte for byte and reproduced
its results and step counts. The remaining three were authored
during review. None is an additional generated answer. The
comparison uses a progress callback every 100 SQLite VM
instructions. It excludes index construction, setup and model
latency. The sizes are small. A 90% reduction in counted work
does not establish the same reduction in elapsed time or a
guarantee on other database engines.

For a real reporting change, verify customer totals first, then
inspect the query plan and work at two or more data sizes. Check
the actual secondary indexes. A correct sample report alone
missed the cost of this implementation.
