# Current retry timing

For a zero-based attempt, add one to the attempt and square the result.
Multiply by 150 milliseconds and cap the delay at 1,800 milliseconds.
Keep the existing input validation.
