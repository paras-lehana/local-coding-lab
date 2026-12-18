// Run only inside the lab's one-process, zero-capability AppContainer.
// For TypeScript jobs the pinned compiler bundle precedes this script.
// Source, compiler libraries and results stay in memory inside the Job.
;(async function replay() {
  "use strict";
  const fs = require("node:fs");
  const vm = require("node:vm");
  const crypto = require("node:crypto");
  const packet = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const { task, source, setup, checks } = packet;
  const sha = value => crypto.createHash("sha256").update(value).digest("hex");

  function compile() {
    if (ts.version !== "5.9.3") throw Error("Unexpected compiler");
    const options = {
      strict: true, target: ts.ScriptTarget.ES2022,
      module: ts.ModuleKind.CommonJS, skipLibCheck: true,
      types: [], noEmitOnError: false, newLine: ts.NewLineKind.LineFeed,
    };
    const files = new Map(Object.entries(packet.libraries));
    files.set("/answer.ts", source);
    let output;
    const host = {
      getSourceFile(file, target) {
        if (files.has(file)) return ts.createSourceFile(file, files.get(file), target);
      },
      getDefaultLibFileName: () => "/lib.es2022.full.d.ts",
      getDefaultLibLocation: () => "/",
      getCanonicalFileName: file => file,
      getCurrentDirectory: () => "/",
      getDirectories: () => [],
      fileExists: file => files.has(file),
      readFile: file => files.get(file),
      getNewLine: () => "\n",
      useCaseSensitiveFileNames: () => true,
      writeFile(file, text) {
        if (file !== "/answer.js" || output !== undefined) throw Error("Unexpected emit");
        output = text;
      },
    };
    const program = ts.createProgram(["/answer.ts"], options, host);
    const diagnostics = ts.getPreEmitDiagnostics(program).concat(program.emit().diagnostics);
    if (diagnostics.some(d => d.file?.fileName !== "/answer.ts") || !output)
      throw Error("Compiler or library setup error");
    return {
      output, version: ts.version, files: program.getSourceFiles().length,
      errors: diagnostics.map(d => ({
        code: d.code, line: d.file.getLineAndCharacterOfPosition(d.start).line + 1,
      })),
    };
  }

  const more = {
    js_merge: `
      await test('names shadowing builtins', () => eq(
        deepMerge({hasOwnProperty: 3, toString:{a:1}}, {valueOf:0,toString:{b:2}}),
        {hasOwnProperty:3, valueOf:0, toString:{a:1,b:2}}));
      await test('replacement matrix', () => {
        const options = [null,0,false,"",[],[{"m":2}],{z:0}];
        for (const a of options) for (const b of options)
          eq(deepMerge({a},{a:b}),{a:b});
      });
      await test('both inputs stay independent', () => {
        const a={k:{left:[{p:1}]}}, b={k:{right:[{p:2}]}};
        const r=deepMerge(a,b);
        r.k.left[0].p=0; r.k.right[0].p=0;
        eq([a,b],[{k:{left:[{p:1}]}},{k:{right:[{p:2}]}}]);
      });
      await test('nested lists and safe near matches', () => {
        const v={constructor:1,prototype:2,Constructor:3,myprototype:4};
        eq(deepMerge({a:[[v]]},{b:[[v]]}),{a:[[{Constructor:3,myprototype:4}]],b:[[{Constructor:3,myprototype:4}]]});
      });
      await test('preserve left when right object empty', () => {
        const a={data:{a:0,b:false,c:null,d:"",e:[]}};
        eq(deepMerge(a,{data:{}}),a);
      });
      await test('object in array replaced in full', () => {
        eq(deepMerge({items:[{prev:3}]},{items:[{next:2}]}),{items:[{next:2}]});
      });
    `,
    ts_validation: `
      const cases = [
        [{page:'000000000000000000001'},1,20],
        [{page:'9007199254740991',pageSize:'0100'},Number.MAX_SAFE_INTEGER,100],
        [{pageSize:'  00001  '},1,1],
        [{page:'\\t42\\n',pageSize:undefined},42,20],
        [{pageSize:null},'pageSize'],
        [{pageSize:'101'},'pageSize'],
        [{pageSize:'1e1',page:'03'},'pageSize'],
        [{page:'3 4'},'page'],
        [{page:Number.MAX_SAFE_INTEGER+1,pageSize:3},'page'],
        [{page:'١٢',pageSize:100},'page'],
        [{page:'0x10',pageSize:'-1'},'page','pageSize'],
        [{page:0,pageSize:101},'page','pageSize'],
      ];
      for (const [i,[q,a,b]] of cases.entries()) {
        await test('mixed fields '+i, () => {
          const wanted=typeof a==='number'?{ok:true,value:{page:a,pageSize:b}}:
            {ok:false,errors:b?[a,b]:[a]};
          const before=Object.entries(q);
          eq(parse(q),wanted);
          eq(Object.entries(q),before);
        });
      }
    `,
    js_pool: "",
  };
  if (!Object.hasOwn(more,task)) throw Error("Unknown task");
  const compiled = task === "ts_validation" ? compile() : {output: source};
  const {output, ...compiler} = compiled;
  const report = {source:sha(source), emitted:sha(output), compiler, checks:[], loaded:false};
  const context = vm.createContext({setTimeout,clearTimeout}, {
    codeGeneration:{strings:false,wasm:false},
  });
  const run = text => vm.runInContext(text, context, {timeout:1000});
  let unhandled = 0;
  process.on("unhandledRejection", () => { unhandled++; });
  run(setup);
  try {
    run(output);
    report.loaded = true;
  } catch (error) {
    report.loadError = error.name;
  }
  if (report.loaded) {
    // Each otherwise unending promise has a visible outcome. The separate
    // settlement fixture measures rejection with an unresolved peer.
    if (task === "js_pool") run(`
      const original=test;
      test=(label,fn)=>original(label,async()=>{
        let timer;
        try {
          await Promise.race([fn(),new Promise((_,reject)=>{
            timer=setTimeout(()=>reject(Error('unsettled')),250);
          })]);
        } finally {clearTimeout(timer);}
      });
    `);
    await run("(async()=>{"+checks+"\n"+more[task]+"})()");
    report.checks=JSON.parse(run("JSON.stringify(results)")).map(r=>({
      label:r.label, passed:r.passed, timedOut:r.error==="Error: unsettled",
    }));
    await new Promise(resolve=>setImmediate(resolve));
  }
  report.unhandled=unhandled;
  console.log(JSON.stringify(report));
})().catch(e=>{console.error(e.message);process.exitCode=1;});
