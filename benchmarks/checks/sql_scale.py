"""Paired SQLite workloads for the reporting and booking contracts.

Only the synthetic data constructors run on the host. Execute model SQL
in the restricted guest with an independent memory and fuel limit.
"""
from __future__ import annotations

import sqlite3
import sys

REPORT = "sql_report"
ISLANDS = "sql_islands"
STEPS = 100
LIMIT = 2_000_000
SIZES = (8, 32)
COLUMNS = {
    REPORT: ["customer_id", "paid_order_count", "net_cents",
             "latest_paid_order_id"],
    ISLANDS: ["resource", "start", "end"],
}
SCHEMA = {
    REPORT: """
        CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT);
        CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INTEGER,
                            status TEXT, created_at TEXT);
        CREATE TABLE order_items(order_id INTEGER, quantity INTEGER,
                                 unit_cents INTEGER);
        CREATE TABLE refunds(order_id INTEGER, cents INTEGER);
    """,
    ISLANDS: """
        CREATE TABLE bookings(resource TEXT, start INTEGER, end INTEGER);
    """,
}
INDEXES = {
    REPORT: """
        CREATE INDEX by_item ON order_items(order_id);
        CREATE INDEX by_refund ON refunds(order_id);
        CREATE INDEX by_customer ON orders(
            customer_id, status, created_at DESC, id DESC
        );
    """,
    ISLANDS: """
        CREATE INDEX by_resource ON bookings(resource, start, end);
    """,
}


def customers(size: int) -> dict:
    """Mix no orders, unpaid orders, tied times, empty orders and refunds."""
    tables = {k: [] for k in ("customers", "orders", "order_items",
                              "refunds")}
    expected = []
    for cid in range(1, size + 1):
        tables["customers"].append([cid, f"Shop {cid}"])
        base = cid * 10
        if cid % 8:
            tables["orders"].append([base + 9, cid, "pending", "2026-03-10"])
        if cid % 4 == 0:
            expected.append([cid, 0, 0, None])
            continue
        # The greater ID wins a tie but loses to a later timestamp.
        second = "2026-03-02" if cid % 2 else "2026-03-01"
        tables["orders"].extend([[base + 1, cid, "paid", "2026-03-02"],
                                 [base + 3, cid, "paid", second]])
        tables["order_items"].extend(
            [[base + 1, 2, cid], [base + 1, 2, cid], [base + 1, 1, 5]]
        )
        tables["refunds"].extend(
            [[base + 1, 3], [base + 1, 3], [base + 3, 12]]
        )
        latest = base + (3 if cid % 2 else 1)
        expected.append([cid, 2, 4 * cid - 13, latest])
    for rows in tables.values():
        rows.reverse()
    return {"tables": tables, "expected": expected}


def bookings(size: int) -> dict:
    """Include nested intervals, duplicates, touching ends and real gaps."""
    rows, expected = [], []
    for i in range(size):
        name = f"room-{i:03d}"
        a = i * 11 - 100
        for lo, hi in ((0, 20), (0, 20), (4, 7), (11, 13), (20, 25),
                       (26, 31), (31, 31), (50, 34)):
            rows.append([name, a + lo, a + hi])
        expected.extend([[name, a, a + 25], [name, a + 26, a + 31]])
    return {"tables": {"bookings": rows[::-1]}, "expected": expected}


def workload(task: str, size: int) -> dict:
    """Build one dataset for both index settings."""
    if size not in SIZES or task not in COLUMNS:
        raise ValueError("unknown case")
    return customers(size) if task == REPORT else bookings(size)


def measure(task: str, query: str, case: dict, indexed: bool) -> dict:
    """Count progress callbacks during statement preparation and reading."""
    if sys.platform != "wasi":
        raise RuntimeError("SQL execution requires the isolated guest")
    steps = 0

    def progress() -> int:
        """Stop at the instruction ceiling independently of the guest."""
        nonlocal steps
        steps += STEPS
        return int(steps >= LIMIT)

    allowed = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ,
               sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}

    def allow(action: int, *unused: object) -> int:
        """Restrict the candidate to the same read actions as the suite."""
        return sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY

    db = sqlite3.connect(":memory:")
    try:
        db.executescript(SCHEMA[task])
        for table, rows in case["tables"].items():
            marks = ",".join("?" for _ in rows[0])
            db.executemany(f"INSERT INTO {table} VALUES ({marks})", rows)
        if indexed:
            db.executescript(INDEXES[task])
        db.set_authorizer(allow)
        db.set_progress_handler(progress, STEPS)
        try:
            cur = db.execute(query)
            names = [x[0] for x in cur.description]
            actual = cur.fetchmany(len(case["expected"]) + 1)
            rows_ok = [list(row) for row in actual] == case["expected"]
            return dict(executed=True, values=rows_ok, ticks=steps,
                        names=names == COLUMNS[task], error=None)
        except sqlite3.Error as exc:
            return dict(executed=False, values=False, ticks=steps,
                        names=False, error=str(exc)[:120])
    finally:
        db.close()


def compare(task: str, query: str) -> dict:
    """Run with and without indexes against the same rows in fresh DBs."""
    return {
        f"{size}-{mode}": measure(task, query, workload(task, size), flag)
        for size in SIZES
        for mode, flag in (("plain", False), ("indexed", True))
    }
