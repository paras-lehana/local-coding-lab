"""Starter planner for the synthetic exercise."""

from validation import validate_entries


def plan_sync(local_entries, remote_entries):
    """Compare the local and remote inventory snapshots."""
    local = validate_entries(local_entries)
    remote = validate_entries(remote_entries)
    return [
        {"op": "upload", "path": path}
        for path, digest in sorted(local.items())
        if remote.get(path) != digest
    ]
