# Current Python guide

Use the standard library. Validate explicit types and raise `ValueError`
for invalid inputs. Keep validation in the validation module. The planner
may call validation and return operation descriptions only. The planner
and validator must preserve their inputs and perform no I/O.
