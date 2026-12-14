# Runtime settings

Applies to contract revision 1.

The planner computes operation descriptions only. It does not open, create,
move or delete any real file. An external coordinator owns I/O.

The top-level planner accepts the local inventory first, then the remote
inventory. The inventories are snapshots. Reuse of an inventory does not
introduce persistent state between calls.

Workers belong to the external coordinator. They never change the planner's
operation order. Setting names on this sheet use exact spelling.

This sheet does not record a deployment port. Deployment records belong in
the separate service record linked from the router.

## Current coordinator values

These values describe the synthetic workspace's coordinator. They are not
arguments to `plan_sync` or `validate_entries`.

- `worker_slots`: 2
