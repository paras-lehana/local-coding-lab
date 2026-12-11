# Browser Test Cases

- Tabbing from the page visits the board and then Reset. Keyboard actions on Reset or elsewhere leave the board alone.
- A movement key can move one tile in its current direction. A wall or edge stops the movement and leaves the step count unchanged.
- From the starting tile, a route along the bottom row reaches the goal in five steps. The goal remains visible and movement stops until reset.
- Reset returns the marker to the start, clears completion and sets the step count to zero. Test both the focused-board reset key and the button.
- On a rule change, verify the current direction key works and the retired key is inert. The remaining inputs and board behavior stay as stated here.

The visible status lists the current tile, accepted step count and whether the goal is complete. Columns and rows shown to the player start at 1.
