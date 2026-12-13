"use strict";

function deferred() {
  let resolve;
  let reject;
  const promise = new Promise((yes, no) => {
    resolve = yes;
    reject = no;
  });
  return { promise, resolve, reject };
}

function observe(operation) {
  return Promise.resolve().then(operation).then(
    value => ({ state: "fulfilled", value }),
    reason => ({ state: "rejected", reason })
  );
}

async function bounded(promise, deadlineMs, fallback) {
  let timer;
  try {
    return await Promise.race([
      promise,
      new Promise(resolve => { timer = setTimeout(() => resolve(fallback), deadlineMs); }),
    ]);
  } finally {
    clearTimeout(timer);
  }
}

function requireCondition(condition, message) {
  if (!condition) {
    throw new Error(message);
  }
}

async function checkWorkerPoolSettlement(mapLimit, { deadlineMs = 250 } = {}) {
  const checks = [];

  async function check(name, run) {
    try {
      await run();
      checks.push({ name, passed: true });
    } catch (error) {
      checks.push({ name, passed: false, reason: error.message });
    }
  }

  await check("reject-before-unresolved-peer-finishes", async () => {
    const peer = deferred();
    const workerFailure = deferred();
    const bothStarted = deferred();
    const started = [];
    const reason = new Error("first worker failure");
    const outcome = observe(() => mapLimit([0, 1, 2], 2, (value, index) => {
      started.push(index);
      if (started.length === 2) bothStarted.resolve(true);
      return index === 0 ? peer.promise : index === 1 ? workerFailure.promise : value;
    }));
    try {
      requireCondition(await bounded(bothStarted.promise, deadlineMs, false),
        "the first two workers did not start together");
      workerFailure.reject(reason);
      const result = await bounded(outcome, deadlineMs, { state: "pending" });
      requireCondition(result.state === "rejected" && result.reason === reason,
        "the first rejection did not reach the caller while a peer was pending");
      peer.resolve(0);
      await new Promise(resolve => setTimeout(resolve, 0));
      requireCondition(started.join(",") === "0,1", "work started after the observed rejection");
    } finally {
      peer.resolve(0);
      await bounded(outcome, deadlineMs, { state: "pending" });
    }
  });

  await check("wait-for-replacement-worker", async () => {
    const replacement = deferred();
    const replacementStarted = deferred();
    const outcome = observe(() => mapLimit([0, 1], 1, (value, index) => {
      if (index === 0) return value;
      replacementStarted.resolve(true);
      return replacement.promise;
    }));
    try {
      requireCondition(await bounded(replacementStarted.promise, deadlineMs, false),
        "the replacement worker did not start");
      const beforeRelease = await bounded(outcome, deadlineMs, { state: "pending" });
      requireCondition(beforeRelease.state === "pending",
        "the pool settled while its replacement worker was pending");
      replacement.resolve(1);
      const result = await bounded(outcome, deadlineMs, { state: "pending" });
      requireCondition(result.state === "fulfilled" && Array.isArray(result.value)
        && result.value.length === 2 && result.value[0] === 0 && result.value[1] === 1,
        "the pool did not return both results in input order");
    } finally {
      replacement.resolve(1);
      await bounded(outcome, deadlineMs, { state: "pending" });
    }
  });

  await check("preserve-null-rejection-and-stop", async () => {
    const started = [];
    const outcome = await bounded(observe(() => mapLimit([0, 1], 1, (value, index) => {
      started.push(index);
      if (index === 0) throw null;
      return value;
    })), deadlineMs, { state: "pending" });
    requireCondition(outcome.state === "rejected" && outcome.reason === null,
      "the pool did not preserve the first rejection reason");
    requireCondition(started.join(",") === "0", "work started after the observed rejection");
  });

  return checks;
}

module.exports = { checkWorkerPoolSettlement };
