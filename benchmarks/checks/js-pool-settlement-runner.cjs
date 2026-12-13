"use strict";

const fs = require("node:fs");
const vm = require("node:vm");

async function main() {
  if (process.platform !== "linux" || process.cwd() !== "/work") {
    throw new Error("Requires the Linux grading namespace");
  }

  const fixture = fs.readFileSync("/work/js-pool-settlement-v1.cjs", "utf8");
  const candidate = fs.readFileSync("/work/candidate.js", "utf8");
  const context = vm.createContext({ setTimeout, clearTimeout }, {
    codeGeneration: { strings: false, wasm: false },
  });
  const diagnostic = new vm.Script(
    "(() => { const module = {exports: {}};\n" + fixture + "\nreturn module.exports.checkWorkerPoolSettlement; })()",
    { filename: "js-pool-settlement-v1.cjs" }
  ).runInContext(context, { timeout: 1000 });

  let unhandledRejection = false;
  process.on("unhandledRejection", () => { unhandledRejection = true; });
  const implementation = new vm.Script(candidate + "\n;mapLimit;", {
    filename: "candidate.js",
  }).runInContext(context, { timeout: 1000 });
  const checks = await diagnostic(implementation);
  await new Promise(resolve => setImmediate(resolve));
  console.log(JSON.stringify({ checks, unhandled_rejection: unhandledRejection }));
}

main().catch(error => {
  console.error(error.name + ": " + error.message);
  process.exitCode = 1;
});
