from pathlib import Path
import subprocess,os,json,hashlib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/performance-deep-audit-4.1/original-repeats';D.mkdir(exist_ok=True)
e='/workspace/work/build-painter/RealtimeRegressionProbe_artefacts/Release/RealtimeRegressionProbe';env=os.environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
meta={'binary':e,'sha256':hashlib.sha256(Path(e).read_bytes()).hexdigest(),'purpose':'Exact existing callback grid and waveform; serial uninstrumented repeats; no simultaneous local CPU-heavy work.'};(D/'METHOD.json').write_text(json.dumps(meta,indent=2)+'\n')
rows=[]
for s,p,b,sr,bars,z,reps in [(2,5,64,48000,16,0,8),(3,5,64,48000,16,0,8),(7,5,64,44100,8,0,4),(8,0,128,44100,8,0,4)]:
 for repeat in range(reps):
  args=[s,p,b,sr,bars,23,z];out=subprocess.check_output([e,*map(str,args)],env=env,text=True,stderr=subprocess.DEVNULL);r=json.loads(out);r['repeat']=repeat;rows.append(r);(D/'RESULTS.json').write_text(json.dumps(rows,indent=2)+'\n');print(s,repeat,r['cpu']['max'],flush=True)
