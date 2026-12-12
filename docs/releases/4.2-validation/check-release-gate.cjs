// Exercise the actual publication gate with synthetic CI responses.
const fs=require('fs'),assert=require('assert');
const workflow=fs.readFileSync('.github/workflows/build.yml','utf8');
const source=workflow.split('            const { execFileSync }')[1].split('\n      - name: Release mit ZIP erstellen')[0];
const body=('            const { execFileSync }'+source).split('\n').map(l=>l.startsWith('            ')?l.slice(12):l).join('\n');
const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
const evaluate=new AsyncFunction('require','github','context','core','Date','setTimeout',body);
const names=['sanitizer-build','Processor Release','Processor ASan-UBSan',...Array.from({length:8},(_,i)=>`Sanitizer shard ${i+1} of 8`)];
async function test(label,paths,jobs,exact,conclusion,expected,otherBuildChange=false){
 let tick=0,passed=false,failed=false;
 const run={id:1,head_sha:exact?'current':'prior',event:'push',status:'completed',conclusion,html_url:'validated-run'};
 const github={rest:{actions:{listWorkflowRuns:async()=>({data:{workflow_runs:[run]}}),listJobsForWorkflowRun:()=>{}}},paginate:async()=>jobs.map((name,i)=>typeof name==='string'?{name,id:i,conclusion:'success'}:name)};
 const core={info:s=>{if(s.includes('wiederverwendet')||s.includes('Abnahme bestanden:'))passed=true},setFailed:()=>{failed=true}};
 const req=()=>({execFileSync:(cmd,args)=>{
  if(args[0]==='diff')return paths.join('\n');
  if(args[0]==='show')return 'build unchanged'+(otherBuildChange&&args[1].startsWith('current:')?'changed':'')+'\n      - name: Linux-Abnahme desselben Commits abwarten\n'+args[1]+'\n      - name: Release mit ZIP erstellen\nrelease unchanged';
  return '';
 }});
 await evaluate(req,github,{sha:'current',repo:{owner:'owner',repo:'repo'}},core,{now:()=>tick++<2?0:7200000},fn=>fn());
 assert.equal(passed,expected,label);assert.equal(failed,!expected,label);console.log('PASS',label);
}
(async()=>{
 await test('complete same commit',[],names,true,'success',true);
 await test('documentation-only release', ['docs/releases/4.2.md','docs/PRUEFUNG-4.2.md'],names,false,'success',true);
 for(const path of ['Source/ScoreEngine.h','Tests/RadioPerformanceTests.cpp','CMakeLists.txt','.github/workflows/tests.yml','docs/logo-hell.png'])await test('reject '+path,[path],names,false,'success',false);
 await test('reject missing sanitizer shard',['docs/releases/4.2.md'],names.slice(0,-1),false,'success',false);
 await test('approval gate only bookkeeping',['.github/workflows/build.yml'],names,false,'success',true);
 await test('reject build outside approval gate',['.github/workflows/build.yml'],names,false,'success',false,true);
 const attempts=names.map((name,i)=>({name,id:i,conclusion:'success'}));
 attempts.push({name:'Processor ASan-UBSan',id:100,conclusion:'failure'});
 await test('reject newest failed job',[],attempts,true,'success',false);
 attempts.push({name:'Processor ASan-UBSan',id:101,conclusion:'success'});
 await test('unchanged job retry plus original successes',[],attempts,true,'success',true);
 await test('reject failed current commit',[],names,true,'failure',false);
})().catch(e=>{console.error(e);process.exit(1)});
