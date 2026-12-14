# Sync planner contract, revision 2

`plan_sync(local_entries, remote_entries)` returns operation descriptions
and performs no I/O. `validate_entries(entries)` validates one inventory and
returns a new dictionary mapping each path to its digest.

Each inventory is a list of dictionaries with required `path`, `digest`
and `size` keys. Extra metadata is allowed, ignored and preserved. A digest
is a nonempty string. A size is a nonnegative integer, excluding booleans.
Invalid input, including any duplicate path within either inventory, raises
`ValueError`. Validate both entire inventories before computing operations.

A path is a nonempty relative POSIX string with slash-separated nonempty
components. Reject `.` and `..` components, colons, backslashes, and control
characters U+0000–U+001F and U+007F–U+009F. Leading, trailing and repeated
slashes are invalid. Keep case, whitespace and Unicode spelling exact.

- A path present only locally produces `upload`.
- A path present only remotely is preserved and produces no operation.
- A path present on both sides with different digests produces `replace`.
- Equal digests produce no operation, even when valid sizes differ.

Return a list of dictionaries containing exactly `op` and `path`, ordered by
`replace`, then `upload`, with lexical path order within each operation.
Outputs and repeated calls are independent. Never mutate inputs or reachable
metadata. This revision no longer produces `delete` operations.
