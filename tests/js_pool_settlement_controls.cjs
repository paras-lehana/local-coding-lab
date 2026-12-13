"use strict";

const assert = require("node:assert/strict");
const { checkWorkerPoolSettlement } = require("../benchmarks/checks/js-pool-settlement-v1.cjs");

function control({ waitForAllOnFailure = false, detachRefill = false, ignoreNull = false } = {}) {
  return async function mapLimit(items, limit, fn) {
    const results = new Array(items.length);
    let next = 0;
    let failed = false;
    async function worker() {
      while (!failed && next < items.length) {
        const index = next++;
        try {
          results[index] = await fn(items[index], index);
        } catch (error) {
          if (ignoreNull && error === null) continue;
          failed = true;
          throw error;
        }
        if (detachRefill && limit === 1 && next < items.length) {
          worker().catch(() => {});
          return;
        }
      }
    }
    const workers = Array.from({ length: Math.min(items.length, limit) }, worker);
    try {
      await Promise.all(workers);
    } catch (error) {
      if (waitForAllOnFailure) await Promise.allSettled(workers);
      throw error;
    }
    return results;
  };
}

(async () => {
  const arms = [
    ["strict-wait-and-fail-fast", {}, [true, true, true]],
    ["wait-for-all-peers-on-error", { waitForAllOnFailure: true }, [false, true, true]],
    ["detached-refill", { detachRefill: true }, [true, false, true]],
    ["discard-null-rejection", { ignoreNull: true }, [true, true, false]],
  ];
  const results = [];
  for (const [name, settings, expected] of arms) {
    const checks = await checkWorkerPoolSettlement(control(settings));
    assert.deepEqual(checks.map(check => check.passed), expected);
    results.push({ name, expected, checks });
  }
  console.log(JSON.stringify({ runtime: process.version, arms: results }, null, 2));
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
