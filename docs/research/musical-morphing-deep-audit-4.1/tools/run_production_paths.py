from pathlib import Path
import subprocess,json,os,gzip,shutil,hashlib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-morphing-deep-audit-4.1';O=D/'recordings';O.mkdir(exist_ok=True)
env=os.environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
fieldroot='/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/comparison-inputs/'
profile={'neutral':0,'johnBarry':1,'bernardHerrmann':2,'johnWilliams':3,'ennioMorricone':4,'johnCarpenter':5,'jerryGoldsmith':6,'popRock80s':7,'howardShore':8,'xmas':9,'americana':11}
cases=[]
def add(id,**cfg):
 c=dict(style=0,seed=23,bars=32,block=128,sr=48000,bpm=100,path=0,z=0,capture=True,field=fieldroot+'CUSTOM-Mix8.stromscore-field');c.update(cfg);cases.append(dict(id=id,config=c))
paths={'horizontal':[[0,.2],[1,.2],[0,.2]],'vertical':[[.2,0],[.2,1],[.2,0]],'diagonal':[[0,0],[1,1],[0,0]],'reverse_fast':[[.2,.3],[.8,.7],[.3,.3],[.7,.8],[0,0]],'jumps':[[0,0],[.9,.9],[.1,.8],[.8,.1],[0,0]],'unrest':[[.5,.7,0],[.5,.7,1],[.5,.7,0]]}
for s in range(12):
 for name,points in paths.items():add(f's{s}-{name}',style=s,points=points,pointPeriod=32 if len(points)==3 else 16,step=name=='jumps',z=.5 if name=='reverse_fast' else 0)
relations=json.loads((D/'evidence/RELATIONS.json').read_text())
for r in relations:
 a=r['source']['xyz'][:2];b=r['target']['xyz'][:2]
 add('relation-'+r['id'],style=profile[r['profile']],bars=12,points=[a,a,b,b,a,a,b],pointPeriod=8,relation=r['corridor'])
for name in ['CUSTOM-Referenz','CUSTOM-Mix5','CUSTOM-Mix8']:
 for jam in [False,True]:add(name+('-jam'if jam else '-field'),style=10,field=fieldroot+name+'.stromscore-field',jam=jam,path=5,z=.5,bars=64)
# Preserve both accepted colour/bass relationships at actual automatic coordinates.
for s in [1,2,3,6,8,9,11]:add(f's{s}-static',style=s,bars=64,x=.5,y=.7,z=.5)
(D/'CASES.json').write_text(json.dumps(cases,indent=2)+'\n')
selected=set(__import__('sys').argv[1:]);results=[]
for n,c in enumerate(cases):
 if selected and c['id']not in selected:continue
 d=O/c['id'];d.mkdir(exist_ok=True);p=d/'input.json';p.write_text(json.dumps(c['config'],indent=2)+'\n')
 for variant in ['timing','diagnostic']:
  target=d/variant;target.mkdir(exist_ok=True)
  if not(target/'timing.json').exists():
   with(target/'run.log').open('w')as f:subprocess.run(['/workspace/work/deep-audit-lab/'+variant+'/runner',str(p),str(target)],env=env,stdout=f,stderr=f,check=True)
  for name in ['events.csv','states.jsonl','counts.jsonl']:
   src=target/name
   if src.exists():
    with src.open('rb')as a,gzip.open(str(src)+'.gz','wb',compresslevel=6)as b:shutil.copyfileobj(a,b)
    src.unlink()
 a=json.loads((d/'timing/timing.json').read_text());b=json.loads((d/'diagnostic/timing.json').read_text());assert a['hash']==b['hash'],(c['id'],a['hash'],b['hash'])
 # Read actual ordered event bytes as well as the hash; diagnostics cannot alter music.
 with gzip.open(d/'timing/events.csv.gz','rb')as f:aevents=f.read()
 with gzip.open(d/'diagnostic/events.csv.gz','rb')as f:bevents=f.read()
 assert aevents==bevents,c['id']
 results.append(dict(id=c['id'],midi_cc_identical=True,hash=a['hash'],sha256=hashlib.sha256(aevents).hexdigest()))
 (D/'PARITY.json').write_text(json.dumps(results,indent=2)+'\n');print(n+1,len(cases),c['id'],'exact',flush=True)
