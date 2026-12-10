from pathlib import Path
import subprocess,json,os,platform,hashlib,time
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/performance-deep-audit-4.1';O=D/'measurements';O.mkdir(exist_ok=True)
exe='/workspace/work/deep-audit-lab/timing/runner';env=os.environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
field='/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/comparison-inputs/CUSTOM-Mix8.stromscore-field'
cases=[]
def add(id,**cfg):cases.append(dict(id=id,config=dict(style=0,seed=23,bars=16,block=64,sr=48000,path=0,z=0,field=field,**cfg)))
# Avoid double kwargs and preserve a simple manifest.
def add(id,**cfg):
 c=dict(style=0,seed=23,bars=16,block=64,sr=48000,path=0,z=0,field=field);c.update(cfg);cases.append(dict(id=id,config=c))
for s in range(12):
 for b in [64,128]:
  for p in [0,5]:add(f'all-s{s}-b{b}-p{p}',style=s,block=b,path=p)
for s in [2,3,7]:
 for b in [256,512,1024]:add(f'large-s{s}-b{b}',style=s,block=b,path=5,z=1)
for s,sr,z in [(7,44100,0),(2,48000,1),(3,48000,1),(8,44100,0)]:
 for rep in range(4):add(f'repeat-s{s}-{sr}-z{z}-r{rep}',style=s,sr=sr,z=z,path=0 if s==8 else 5,bars=8)
for s in [2,3,7,10]:
 add(f'long-s{s}',style=s,bars=256,path=0,z=.5)
 add(f'instances4-s{s}',style=s,instances=4,bars=16,path=5,z=.5)
add('transport-styles',styleCycle=True,path=5,z=.6,sections=[dict(duration=32,hostQ=0),dict(duration=2,hostQ=32,playing=False),dict(duration=16,hostQ=32),dict(duration=16,hostQ=8),dict(duration=16,hostQ=0),dict(duration=16,hostQ=64)])
(O/'CASES.json').write_text(json.dumps(cases,indent=2)+'\n')
meta={'uname':platform.uname()._asdict(),'binary':exe,'binary_sha256':hashlib.sha256(Path(exe).read_bytes()).hexdigest(),'shared_code_sha256':hashlib.sha256(Path('/workspace/work/build-painter/Stromscore_artefacts/Release/libStromscore_SharedCode.a').read_bytes()).hexdigest(),'serial_jobs':True,'instrumentation':False,'environment':{k:env[k]for k in ['DISPLAY','LD_LIBRARY_PATH']},'cgroup_before':{p:Path(p).read_text()for p in ['/sys/fs/cgroup/cpu.max','/sys/fs/cgroup/cpu.stat']if Path(p).exists()}}
(O/'ENVIRONMENT.json').write_text(json.dumps(meta,indent=2)+'\n')
for n,c in enumerate(cases):
 d=O/c['id'];d.mkdir(exist_ok=True);p=d/'input.json';p.write_text(json.dumps(c['config'],indent=2)+'\n')
 if not(d/'timing.json').exists():
  with(d/'run.log').open('w')as f:subprocess.run([exe,str(p),str(d)],env=env,stdout=f,stderr=f,check=True)
 print(n+1,len(cases),c['id'],flush=True)
meta['cgroup_after']={p:Path(p).read_text()for p in ['/sys/fs/cgroup/cpu.stat']if Path(p).exists()};(O/'ENVIRONMENT.json').write_text(json.dumps(meta,indent=2)+'\n')
