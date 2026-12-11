"use strict";

const board = document.querySelector("#board");
const progress = document.querySelector("#progress");
const brush = board.getContext("2d");
const columns = 4;
const rows = 3;
const size = 96;
const start = [0, 1];
const goal = [3, 1];
const walls = new Set(["1,1", "2,0"]);
const directions = {
  ArrowUp: [0, -1],
  ArrowDown: [0, 1],
  ArrowLeft: [-1, 0],
  KeyD: [1, 0],
};

let x = start[0];
let y = start[1];
let steps = 0;
let finished = false;

function render() {
  brush.fillStyle = "#fff";
  brush.fillRect(0, 0, board.width, board.height);
  brush.fillStyle = "#dce5ef";
  for (let col = 0; col < columns; col++) {
    for (let row = 0; row < rows; row++) {
      brush.fillRect(col * size + 4, row * size + 4, size - 8, size - 8);
    }
  }
  brush.fillStyle = "#174c70";
  for (const wall of walls) {
    const [col, row] = wall.split(",").map(Number);
    brush.fillRect(col * size + 4, row * size + 4, size - 8, size - 8);
  }
  brush.strokeStyle = "#28513f";
  brush.lineWidth = 5;
  brush.strokeRect(goal[0] * size + 13, goal[1] * size + 13, size - 26, size - 26);
  brush.fillStyle = "#a84012";
  brush.beginPath();
  brush.arc(x * size + size / 2, y * size + size / 2, size / 4, 0, Math.PI * 2);
  brush.fill();

  const state = finished ? "Goal reached." : "Playing.";
  progress.textContent = [
    state, "Column " + (x + 1) + ", row " + (y + 1) + ".", "Steps " + steps + ".",
  ].join(" ");
}

function reset() {
  [x, y] = start;
  steps = 0;
  finished = false;
  render();
}

function keyDown(event) {
  if (event.code === "KeyR") {
    event.preventDefault();
    reset();
    return;
  }
  const direction = directions[event.code];
  if (!direction) return;

  event.preventDefault();
  if (finished) return;

  const nextX = x + direction[0];
  const nextY = y + direction[1];
  if (nextX < 0 || nextY < 0 || nextX >= columns || nextY >= rows) return;
  x = nextX;
  y = nextY;
  steps++;
  finished = x === goal[0] && y === goal[1];
  render();
}

document.addEventListener("keydown", keyDown);
document.querySelector("#reset").addEventListener("click", reset);
render();
