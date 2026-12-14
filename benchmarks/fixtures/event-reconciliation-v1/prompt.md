Implement `reconcile_events(events)` as a pure Python function. Return only
the source for `candidate.py`. The standard library is allowed. The function
must perform no file, network or console I/O.

`events` is a list of dictionaries. Every record requires these fields:

- `event_id` and `account` are nonempty strings. Preserve case and Unicode
  spelling exactly.
- `revision` is an integer at least zero. Booleans are invalid.
- `cents` is a signed integer. Booleans are invalid.
- `deleted` is a boolean.

Raise `ValueError` for an invalid container, missing field or invalid value.
Validate every record, including obsolete revisions and deleted records.
Ignore extra fields without changing them.

For each event ID, use its highest revision regardless of input order. Two
records with the same event ID and revision are idempotent when all five
defined fields match. Extra fields do not affect that comparison. Raise
`ValueError` for any conflict at the same event ID and revision, even if a
newer revision supersedes both records.

A winning deletion contributes nothing. A newer active revision restores
the event. Attribute each active event to the account in its winning record.
Return a list of dictionaries with exactly `account`, `cents` and
`active_count`. Each row contains the account's total signed cents and
number of active events. Sort rows lexicographically by account using Python
string order. Omit accounts that have no active events and keep active
accounts whose total equals zero. Never mutate the input or nested metadata.
