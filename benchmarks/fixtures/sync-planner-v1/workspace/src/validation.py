"""Starter inventory validation for the synthetic planner exercise."""


def validate_entries(entries):
    """Map inventory paths to digests."""
    index = {}
    for entry in entries:
        path = entry["path"].replace("\\", "/").lower()
        int(entry["size"])
        index[path] = entry["digest"]
    return index
