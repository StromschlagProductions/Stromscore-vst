// Existing real APVTS/processor host; no product modification or simulated MIDI.
import fs from 'node:fs/promises';import os from 'node:os';import path from 'node:path';
import {spawn} from 'node:child_process';
import {StromscoreClient,listInstances} from '../../../../tools/live/stromscore-client.mjs';
const binary=process.argv[2],output=process.argv[3];
const root=await fs.mkdtemp(path.join(os.tmpdir(),'stromscore-response-audit-'));
const child=spawn(binary,['--live-host',root],{stdio:['ignore','pipe','pipe'],env:process.env});
let diagnostics='',exited=false,exitCode=null;child.stdout.on('data',x=>diagnostics+=x);child.stderr.on('data',x=>diagnostics+=x);child.on('exit',code=>{exited=true;exitCode=code;});
const sleep=n=>new Promise(r=>setTimeout(r,n));
async function wait(f){for(let i=0;i<500;i++){if(exited)throw new Error(diagnostics);const x=await f();if(x)return x;await sleep(20);}throw new Error('Processor timeout');}
let client;const records=[];const start=performance.now();
const snap=label=>{const s=client.state;if(s)records.push({ms:performance.now()-start,label,parameters:s.parameters,performed:s.performed,roles:s.roles,transport:s.transport,alternative:s.alternative});};
async function set(values,label){const ack=await client.command({op:'set',values});if(ack.status!=='accepted')throw new Error(JSON.stringify(ack));snap(label+' accepted');}
async function observe(ms,label){for(let i=0;i<ms;i+=50){await sleep(50);snap(label);}}
try{
 const descriptor=await wait(async()=>(await listInstances(path.join(root,'first')))[0]);
 client=new StromscoreClient(descriptor.file);await client.connect();await wait(()=>client.state?.performed.observed);
 if(process.argv[4]==='alternative'){
  for(const style of [1,3]){
   await set({style,x:.45,y:.75,z:.65,density:1,harmonyLock:false},'alternative baseline');await observe(1000,'baseline');
   const ack=await client.command({op:'alternative'});if(ack.status!=='accepted')throw new Error(JSON.stringify(ack));
   await observe(1800,'after alternative');
   await set({x:.49,y:.78,z:.67},'small move after alternative');await observe(800,'small move');
   await set({x:.1,y:.3,z:.15},'large move after alternative');await observe(1000,'large move');
  }
 }else{
 for(const style of [1,3]){
  await set({style,x:.85,y:.3,z:.15,density:1,harmonyLock:false},'style '+style+' warm');await observe(1600,'warm');
  await set({x:.12,y:.92,z:.9},'threat request');await observe(1600,'threat');
  for(let n=0;n<40;n++){
   const phase=n/10,i=Math.floor(phase),f=phase-i,points=[[.1,.25,.2],[.1,.9,.8],[.9,.9,.8],[.9,.25,.2],[.1,.25,.2]];
   const p=points[i].map((x,j)=>x+(points[i+1][j]-x)*f);
   await set({x:p[0],y:p[1],z:p[2]},'continuous request');await observe(80,'continuous');
  }
 }
 await set({style:8,x:.1,y:.2,z:.3,density:1,harmonyLock:false},'CUSTOM');await observe(1000,'CUSTOM');
 await set({x:.9,y:.8},'CUSTOM opposite');await observe(1000,'CUSTOM opposite');
 }
 await fs.writeFile(output,JSON.stringify({host:'existing ProcessorTests --live-host, two actual instances, first controlled',source:'2d03a89',accelerated_timer:true,midi_event_trace:false,records},null,2)+'\n');
}finally{
 if(client)client.disconnect();await fs.writeFile(path.join(root,'stop'),'true');await wait(()=>exited).catch(()=>{});
 if(!exited)child.kill();
 if(exitCode!==0)throw new Error('Actual processor host failed '+exitCode+' '+diagnostics);
}
