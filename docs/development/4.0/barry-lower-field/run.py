"""Limited Barry study; production process(), actual MIDI, no forced catalogue indices."""
from pathlib import Path
import sys,subprocess,csv,io,json,zipfile,hashlib,itertools,concurrent.futures,statistics,gzip
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here.parent/'field-distribution'))
from metrics import metrics
from listening import midi,readback,events
exe=sys.argv[1];exe_hash=hashlib.sha256(Path(exe).read_bytes()).hexdigest();out=here/'results';out.mkdir(exist_ok=True)
def case(v,seed,sc,z=0,x=0,y=0,bars=64,grid=0,style=1,block=7200):return dict(v=v,seed=seed,sc=sc,z=z,x=x,y=y,bars=bars,grid=grid,style=style,block=block)
def name(c):return '-'.join(f'{k}{v:g}' for k,v in c.items())
def raw(c):return subprocess.check_output([exe,'render',str(c['style']),str(c['seed']),str(c['sc']),str(c['grid']),str(c['z']),str(c['bars']),str(c['v']),str(c['x']),str(c['y']),str(c['block']),'16','1'])
balanced='--balanced' in sys.argv
weighted='--weighted' in sys.argv
pool='--pool' in sys.argv
stationary='--stationary' in sys.argv
vs=[11] if stationary else [10] if pool else [9] if weighted else list(range(6,9)) if balanced else list(range(6))
sv=vs if balanced or weighted or pool or stationary else [0,3,4]
label='-stationary' if stationary else '-pool' if pool else '-weighted' if weighted else '-balanced' if balanced else ''
cases=[case(v,seed,sc,z) for v in vs for seed in [0,7,23] for sc in [1,2,3,4] for z in [0,.2]]
cases += [case(v,seed,0,z,x,x,128) for v in sv for seed in [0,7,23] for z in [0,.2] for x in [0,.1,.2,.35]]
cases += [case(v,seed,14,0,x,x,32) for v in vs for seed in [0,7,23] for x in [.05,.1,.15,.2,.3]]
rows=[]
with zipfile.ZipFile(out/('RAW'+label+'.zip'),'w',zipfile.ZIP_DEFLATED) as a:
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  for i,(c,b) in enumerate(zip(cases,pool.map(raw,cases))):
   m=metrics(b);a.writestr(name(c)+'.csv',b);rows.append(dict(**c,**m))
   if i%30==0:print(i+1,'/',len(cases),flush=True)
(out/('renders'+label+'.json.gz')).write_bytes(gzip.compress((json.dumps(rows,ensure_ascii=False,indent=1)+'\n').encode()))
print('Main renders complete',len(rows),flush=True)
for v in ([] if pool or stationary else [9] if weighted else [6] if balanced else [0,1,2,3]):
 data=subprocess.check_output([exe,'grid',str(v)]);(out/f'grid-v{v}.csv.gz').write_bytes(gzip.compress(data));print('Grid',v,flush=True)
# Reference adapter must not change unmodified production output. Exact recompilation
# using the same friend-only fixture but no mutable headers is checked by verify.py.

assert exe_hash==hashlib.sha256(Path(exe).read_bytes()).hexdigest(), "Executable changed during cohort"
(out/("binary"+label+".json")).write_text(json.dumps({"sha256":exe_hash,"source":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()})+"\n")
