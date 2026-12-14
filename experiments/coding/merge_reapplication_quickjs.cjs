"use strict";

const { readFileSync } = require("node:fs");
const { join } = require("node:path");

function evaluate(ctx, source, name, copy = false) {
  const result = ctx.evalCode(source, name, {type: "global"});
  if (result.error) {
    let error;
    try {
      error = ctx.dump(result.error);
    } finally {
      result.error.dispose();
    }
    const failure = new Error(error.message);
    failure.guestName = error.name;
    throw failure;
  }
  try {
    return copy ? ctx.dump(result.value) : undefined;
  } finally {
    if (result.value.alive) result.value.dispose();
  }
}

function conduct(engine, fixture, setup, selected, candidate) {
  const runtime = engine.newRuntime();
  runtime.setMemoryLimit(32 * 1024 * 1024);
  runtime.setMaxStackSize(512 * 1024);
  const ctx = runtime.newContext();
  try {
    const capabilities = JSON.parse(evaluate(ctx, `JSON.stringify({
      process: typeof process, require: typeof require, fetch: typeof fetch,
      WebAssembly: typeof WebAssembly, read: typeof read,
      requireViaConstructor: Function('return typeof require')()
    })`, "capabilities.js", true));
    if (Object.values(capabilities).some(value => value !== "undefined")) {
      throw Error("Unexpected guest capability");
    }
    const end = performance.now() + 800;
    runtime.setInterruptHandler(() => performance.now() >= end);
    evaluate(ctx, setup, "frozen-setup.js");
    evaluate(ctx, candidate, "candidate.js");
    evaluate(ctx, fixture, "trusted-cases.js");
    try {
      evaluate(ctx, `
        let __labExecuted = false;
        checkMergeReapplication((label, check) => {
          if (label === ${JSON.stringify(selected)}) {
            __labExecuted = true;
            check();
          }
        }, eq, deepMerge);
        if (!__labExecuted) throw Error("Missing trusted check");
      `, "single-check.js");
      return {status: "pass"};
    } catch (error) {
      if (error.message === "interrupted") return {status: "guest-interrupted"};
      return {status: "failure", errorType: error.guestName || "Error"};
    }
  } finally {
    ctx.dispose();
    runtime.dispose();
  }
}

async function main() {
  const [input, installed] = process.argv.slice(2);
  const {fixture, setup, arms, labels} = JSON.parse(readFileSync(input, "utf8"));
  const {newQuickJSWASMModuleFromVariant} = require(join(installed, "quickjs-emscripten-core"));
  const variant = require(join(installed, "@jitl", "quickjs-wasmfile-release-sync")).default;
  const engine = await newQuickJSWASMModuleFromVariant(variant);
  for (const [name, candidate] of Object.entries(arms)) {
    for (const label of labels) {
      let outcome;
      try {
        outcome = conduct(engine, fixture, setup, label, candidate);
      } catch (error) {
        outcome = {status: "guest-error", errorType: error.guestName || "Error"};
      }
      console.log(JSON.stringify({name, label, ...outcome}));
    }
  }
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
