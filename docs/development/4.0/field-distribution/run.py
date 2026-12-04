"""Reproducible read-only field audit; policies varied only in labelled offline diagnostics."""
from pathlib import Path
import subprocess,sys,gzip,json,zipfile,time,concurrent.futures,hashlib,argparse,itertools
from metrics import metrics
here=Path(__file__).resolve().parent;repo=here.parents[3]
p=argparse.ArgumentParser();p.add_argument('probe');p.add_argument('--cohort',choices=['map','trajectories','static','diagnostic','all'],default='all');a=p.parse_args();out=here/'results';out.mkdir(exist_ok=True)
points=[0,.02,.05,.08,.10,.12,.14,.15,.18,.20,.25,.30,.35,.4,.5,.6,.7,.8,.9,1.]
def case(style,seed,scenario,grid,z,bars=64,variant=0,x=0,y=0,leg=16):
 return dict(style=style,seed=seed,scenario=scenario,grid=grid,z=z,bars=bars,variant=variant,x=x,y=y,leg=leg)
def name(c):return '-'.join(f'{k}{c[k]:g}' for k in ('style','seed','scenario','grid','z','bars','variant','x','y','leg'))
def render(c):
 args=['render',c['style'],c['seed'],c['scenario'],c['grid'],c['z'],c['bars'],c['variant'],c['x'],c['y'],7200,c['leg']]
 raw=subprocess.check_output([a.probe,*map(str,args)]);return c,raw,metrics(raw)
def batch(label,cases):
 start=time.monotonic();cases=list(cases);summary=out/(label+'.json.gz');archive=out/(label+'_RAW.zip')
 if summary.exists() and archive.exists():print('reuse',label,flush=True);return
 rows=[]
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z,concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  # executor.map preserves the explicit case order; only the main thread writes archives.
  for c,raw,data in pool.map(render,cases):
   filename=name(c)+'.csv';z.writestr(filename,raw);rows.append(dict(case=filename,**c,**data))
 with gzip.open(summary,'wt') as f:json.dump(rows,f)
 print(label,len(rows),'balanced renders',round(time.monotonic()-start,1),'seconds',flush=True)
if a.cohort in ('map','all'):
 for s in range(8):
  for z in (0,.5,1):batch(f'map-s{s}-z{z:g}',(case(s,0,0,0,z,16,x=x,y=y) for x in points for y in points))
  batch(f'warm-map-s{s}',(case(s,0,14,0,0,16,x=x,y=y) for x in points for y in (0,.05,.10,.12,.14,.15,.20,.30)))
if a.cohort in ('trajectories','all'):
 for s in range(8):batch(f'trajectories-s{s}',(case(s,seed,sc,g,z) for seed in (0,7,23) for sc in range(1,12) for g in (0,1) for z in (0,.5,1)))
 for s in (1,3,6):
  batch(f'trajectories-detail-s{s}',[case(s,seed,sc,3,0) for seed in (0,7,23) for sc in (1,2,3,4,5,6,7,10,11)]+[case(s,seed,sc,0,0,leg=32) for seed in (0,7,23) for sc in (4,10)])
if a.cohort in ('static','all'):
 for s in range(8):batch(f'static-s{s}',(case(s,seed,0,0,z,128,x=x,y=y) for seed in (0,7,23) for z in (0,.5,1) for x,y in ((0,0),(.1,.1),(.15,.15),(.3,.2),(.8,.8))))
if a.cohort in ('diagnostic','all'):
 for s in (1,3,6):batch(f'diagnostic-s{s}',(case(s,seed,sc,0,0,variant=v) for seed in (0,7,23) for sc in (1,2,3,4,6) for v in (1,2,3,4)))
