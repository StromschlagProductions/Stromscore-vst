from pathlib import Path
import subprocess,json,os,math
root=Path('/workspace/work/stromscore-final/docs/production/3.0/performance');exe='/workspace/work/stromscore-full-build/RealtimeProcessorProbe_artefacts/Release/RealtimeProcessorProbe';lib='/workspace/work/stromscore-3-rc/sample_callback.so'
cases=json.loads((root/'PEAK_CASES.json').read_text());env=dict(os.environ,LD_LIBRARY_PATH='/workspace/work/juce-sysroot/usr/lib/x86_64-linux-gnu',DISPLAY=':99',XDG_CACHE_HOME='/workspace/work/stromscore-3-rc/cache')
for instrumented in (False,True):
 name='SAMPLED_RECHECK.jsonl'if instrumented else'PEAK_RECHECK.jsonl'
 with(root/name).open('w')as out:
  for ci,case in enumerate(cases):
   for repeat in range(5):
    e=env.copy();sample_path=root/f'stacks-{ci}-{repeat}.csv'
    if instrumented:e.update(LD_PRELOAD=lib,STROMSCORE_CALLBACK_SAMPLE=str(sample_path))
    result=subprocess.run([exe,*map(str,case['args'])],check=True,capture_output=True,text=True,env=e)
    row=json.loads(result.stdout);assert row['digest']==case['reference_digest'],('Musical regression',instrumented,ci,repeat)
    row.update(case=ci,repetition=repeat,instrumented=instrumented,original_max_cpu_us=case['original_max_cpu_us'])
    if instrumented:
     lines=sample_path.read_text().splitlines();calls=int(lines[0].split('clock_calls=')[1].split()[0]);expected=4*math.ceil(row['bars']*4*row['sample_rate']*.6/row['block']);row['sample_clock_calls']=calls;row['expected_clock_calls']=expected;assert calls==expected,('Cannot safely map stacks to callbacks',calls,expected)
     peak_block=row['peak_cpu_sample']//row['block'];matching=[l for l in lines[1:]if int(l.split(',')[0])==4*peak_block+2]
     row['peak_callback_stack_samples']=len(matching)
     row['peak_callback_offsets']=[l.split(',')[2:]for l in matching]
    out.write(json.dumps(row,separators=(',',':'))+'\n');out.flush()
   print('Completed',name,'case',ci,flush=True)
