# Current retry timing

For a zero-based attempt, start at 100 milliseconds and double for each
additional attempt. Cap the result at 2,000 milliseconds.
