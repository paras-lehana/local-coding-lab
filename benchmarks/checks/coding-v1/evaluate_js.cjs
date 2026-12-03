// Copy of E:/llm/benchmarks/2026-10-12/evaluate-js.cjs; only change: TSC env selects the compiler
// (Linux TypeScript 5.9.3 tsc.js inside bubblewrap, via coding_suite.py grade-inner).
const fs=require('fs'), vm=require('vm'), cp=require('child_process'), path=require('path');
const [task,responseFile]=process.argv.slice(2);
const response=JSON.parse(fs.readFileSync(responseFile,'utf8'));
let source=response.choices[0].message.content||'';
const fenced=source.match(/```(?:javascript|js|typescript|ts)?\s*\n([\s\S]*?)```/i);
if(fenced) source=fenced[1];
const out=[];
const check=(label,passed,error)=>out.push({label,passed,...(error?{error}: {})});
(async()=>{
 try {
  if(/\b(require|process|eval|Function|WebAssembly|fetch)\s*\(/.test(source) || /\b(import|require)\s*\(/.test(source)) throw Error('Pure code task attempted an external or dynamic capability');
  if(task==='ts_validation') {
   const candidate=path.join(path.dirname(responseFile),path.basename(responseFile)+'.ts');
   fs.writeFileSync(candidate,source);
   const outDir=path.join(path.dirname(responseFile),'compiled');
   const tsc=process.env.TSC||path.join(path.dirname(require.resolve('typescript/package.json')),'bin','tsc');
   const compiled=cp.spawnSync(process.execPath,[tsc,candidate,'--strict','--target','ES2022','--module','commonjs','--skipLibCheck','--outDir',outDir,'--noEmitOnError','false'],{encoding:'utf8',timeout:15000,windowsHide:true});
   check('TypeScript strict compilation',compiled.status===0,((compiled.stdout||'')+(compiled.stderr||'')).slice(0,700));
   source=fs.readFileSync(path.join(outDir,path.basename(candidate,'.ts')+'.js'),'utf8');
  }
  const context=vm.createContext({setTimeout,clearTimeout},{codeGeneration:{strings:false,wasm:false}});
  vm.runInContext('var exports={}; var module={exports}; var results=[]; function canon(x){if(Array.isArray(x))return x.map(canon);if(x && typeof x==="object")return Object.fromEntries(Object.keys(x).sort().map(k=>[k,canon(x[k])]));return x} function eq(a,b){if(JSON.stringify(canon(a))!==JSON.stringify(canon(b)))throw Error("Expected "+JSON.stringify(b)+", got "+JSON.stringify(a));} async function test(label,fn){try{await fn();results.push({label,passed:true})}catch(e){results.push({label,passed:false,error:String(e).slice(0,500)})}}',context,{timeout:2000});
  vm.runInContext(source,context,{timeout:2000});
  let tests='';
  if(task==='ts_validation') tests=`
   var parse=typeof parsePagination==='function'?parsePagination:exports.parsePagination;
   const good=[ [{},{page:1,pageSize:20}], [{page:'0002',pageSize:' 100 '},{page:2,pageSize:100}], [{page:Number.MAX_SAFE_INTEGER,pageSize:1},{page:Number.MAX_SAFE_INTEGER,pageSize:1}], [{page:undefined,pageSize:undefined},{page:1,pageSize:20}]];
   for(let i=0;i<good.length;i++) await test('valid '+i,()=>eq(parse(good[i][0]),{ok:true,value:good[i][1]}));
   const bad=[null,true,false,[],{},NaN,Infinity,-1,0,1.5,'',' ','+2','-2','1e2','1.0','0','9007199254740992','１２'];
   for(let i=0;i<bad.length;i++) await test('reject '+i,()=>eq(parse({page:bad[i],pageSize:bad[i]}),{ok:false,errors:['page','pageSize']}));
   await test('size bound',()=>eq(parse({pageSize:101}),{ok:false,errors:['pageSize']}));
   await test('immutable',()=>{const q={page:'2',pageSize:'3'};parse(q);eq(q,{page:'2',pageSize:'3'})});
  `;
  if(task==='js_merge') tests=`
   await test('objects arrays null',()=>eq(deepMerge({a:{x:1,y:2},b:[1,2],c:4},{a:{y:9},b:[3],c:null}),{a:{x:1,y:9},b:[3],c:null}));
   await test('left-only branches deeply cloned',()=>{const a={x:{y:[{z:1}]}};const b={};const r=deepMerge(a,b);r.x.y[0].z=8;eq(a,{x:{y:[{z:1}]}})});
   await test('replacement arrays deeply cloned',()=>{const a={x:1},b={x:[{z:[1]}]};const r=deepMerge(a,b);r.x[0].z.push(2);eq(b,{x:[{z:[1]}]})});
   await test('unsafe keys at all depths',()=>{const a=JSON.parse('{"left":{"constructor":{"x":1},"safe":2},"__proto__":{"polluted":true}}');const b=JSON.parse('{"items":[{"prototype":7,"constructor":8,"__proto__":{"polluted":true},"ok":3}],"constructor":9}');const r=deepMerge(a,b);eq(JSON.parse(JSON.stringify(r)),{left:{safe:2},items:[{ok:3}]});if(({}).polluted)throw Error('prototype polluted')});
   await test('clone and filter left arrays',()=>eq(deepMerge({a:[JSON.parse('{"prototype":2,"ok":4}')]},{}),{a:[{ok:4}]}));
   await test('replace object with primitive',()=>eq(deepMerge({a:{b:1}},{a:false}),{a:false}));
   await test('replace primitive with object',()=>eq(deepMerge({a:1},{a:{b:2}}),{a:{b:2}}));
   await test('inputs unchanged',()=>{const a={a:{x:1},b:[2]},b={a:{y:3}};const before=JSON.stringify([a,b]);deepMerge(a,b);eq(JSON.stringify([a,b]),before)});
  `;
  if(task==='js_pool') tests=`
   const sleep=ms=>new Promise(r=>setTimeout(r,ms));
   await test('empty',async()=>eq(await mapLimit([],2,x=>x),[]));
   for(const limit of [0,-1,1.5,NaN,Infinity]) await test('invalid '+limit,async()=>{let caught=false;try{await mapLimit([1],limit,x=>x)}catch(e){caught=e instanceof RangeError}if(!caught)throw Error('expected RangeError')});
   await test('order and bounded parallelism',async()=>{let active=0,peak=0;const seen=[];const input=[7,1,5,2,8,3];const answer=await mapLimit(input,3,async(v,i)=>{active++;peak=Math.max(peak,active);seen.push(i);await sleep(v);active--;return v*10+i});eq(answer,[70,11,52,23,84,35]);eq(input,[7,1,5,2,8,3]);if(peak>3||peak<2)throw Error('peak '+peak);eq(seen.slice().sort(),[0,1,2,3,4,5])});
   await test('synchronous results',async()=>eq(await mapLimit([2,3,4],2,(x,i)=>x+i),[2,4,6]));
   await test('sync throw preserved',async()=>{const err=new Error('sentinel');let got;try{await mapLimit([1,2],2,()=>{throw err})}catch(e){got=e}if(got!==err)throw Error('wrong rejection')});
   await test('no task starts after observed failure',async()=>{const starts=[];const err=new Error('first');let got;try{await mapLimit([0,1,2,3,4],2,async(x)=>{starts.push(x);await sleep(x===0?2:10);throw x===0?err:new Error('later')})}catch(e){got=e}await sleep(30);if(got!==err)throw Error('wrong first failure');eq(starts,[0,1])});
  `;
  let unhandled=[];process.on('unhandledRejection',e=>unhandled.push(String(e)));
  await vm.runInContext('(async()=>{'+tests+'})()',context,{timeout:3000});
  out.push(...JSON.parse(vm.runInContext('JSON.stringify(results)',context,{timeout:1000})));
  if(task==='js_pool') check('no unhandled rejections',unhandled.length===0,unhandled.join('; '));
 }catch(e){check('compile/load',false,String(e).slice(0,600))}
 console.log(JSON.stringify({passed:out.filter(r=>r.passed).length,total:out.length,checks:out}));
})().catch(e=>{console.log(JSON.stringify({passed:0,total:1,checks:[{label:'worker',passed:false,error:String(e)}]}));process.exitCode=1});
