"use strict";

// Invoked by the settlement runner in a fresh restricted Job. Use a
// synchronous throw so the caller knows exactly when failure is visible.
async function checkWorkerPoolSettlement(mapLimit) {
  const checks = [];
  for (const which of ["first", "second", "refill", "success"]) {
    const items = [2, 2, 5, 5];
    const original = items.slice();
    const started = [];
    const target = {first:0, second:1, refill:2, success:-1}[which];
    const failure = new Error("sentinel");
    let release;
    const peer = new Promise(resolve => { release = resolve; });
    let finish;
    const completion = new Promise(resolve => { finish = resolve; });
    let active = 0, peak = 0;
    function worker(value, index) {
      started.push(index);
      if (index === target) throw failure;
      peak = Math.max(peak, ++active);
      // Leave one peer pending when a throw occurs on launch or refill.
      const hold = (which === "second" && index === 0) ||
        (which === "refill" && index === 1);
      return (hold ? peer : Promise.resolve()).then(() => {
        active--;
        return value * 10 + index;
      });
    }
    let outcome = "pending";
    Promise.resolve().then(() => mapLimit(items, 2, worker)).then(
      result => {
        outcome = JSON.stringify(result) === "[20,21,52,53]" ? "ordered" : "other";
        finish();
      },
      reason => { outcome = reason === failure ? "sentinel" : "other"; finish(); }
    );
    let timer;
    await Promise.race([completion, new Promise(resolve => {
      timer = setTimeout(resolve, 250);
    })]);
    clearTimeout(timer);
    const beforeRelease = outcome;
    release();
    // Flush promise handlers that might refill the pool after rejection.
    await new Promise(resolve => setTimeout(resolve, 5));
    const same = items.length === original.length &&
      original.every((item, i) => items[i] === item);
    const expected = target < 0 ? [0, 1, 2, 3] : [0, 1, 2, 3].slice(0, target + 1);
    const passed = same && peak <= 2 &&
      started.join(",") === expected.join(",") &&
      beforeRelease === (target < 0 ? "ordered" : "sentinel");
    checks.push({name: which, passed, started, peak, same, beforeRelease, outcome});
  }
  return checks;
}

module.exports = {checkWorkerPoolSettlement};
