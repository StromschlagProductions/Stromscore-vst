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
# Supplement raw catalogue routes with the effective profile-view anchors (V9 etc.).
for raw,r in zip(relations,json.loads((D/'evidence/EFFECTIVE_RELATIONS.json').read_text())):
 if raw['source']['xyz']!=r['source']['xyz']or raw['target']['xyz']!=r['target']['xyz']:
  a=r['source']['xyz'][:2];b=r['target']['xyz'][:2]
  add('effective-'+r['id'],style=profile[r['profile']],bars=16,points=[a,a,b,b,a,a,b,b,a],pointPeriod=8,relation=r['corridor'],effective_profile_anchors=True)
for name in ['CUSTOM-Referenz','CUSTOM-Mix5','CUSTOM-Mix8']:
 for jam in [False,True]:add(name+('-jam'if jam else '-field'),style=10,field=fieldroot+name+'.stromscore-field',jam=jam,path=5,z=.5,bars=64)
# Saved-field routes follow the actual individually positioned points.
import xml.etree.ElementTree as ET
for name in ['CUSTOM-Referenz','CUSTOM-Mix5','CUSTOM-Mix8']:
 root=ET.parse(fieldroot+name+'.stromscore-field').getroot();points=[[float(p.attrib['x']),float(p.attrib['y'])]for p in root.find('FIELD').findall('POINT')]
 for jam in [False,True]:add(name+('-nodes-jam'if jam else '-nodes-field'),style=10,field=fieldroot+name+'.stromscore-field',jam=jam,points=points+list(reversed(points)),pointPeriod=8,bars=len(points)*4,z=0)
# Preserve both accepted colour/bass relationships at actual automatic coordinates.
for s in [1,2,3,6,8,9,11]:add(f's{s}-static',style=s,bars=64,x=.5,y=.7,z=.5)
for num,den in [(3,4),(3,8),(5,8),(7,8)]:add(f'barry-meter-{num}-{den}',style=1,num=num,den=den,bars=16,points=[[.08,.03],[.24,.1],[.2,.6],[.08,.03]],pointPeriod=16)
for name,params in [('manual',dict(padPattern=1,bassPattern=1,arpFigure=1)),('follow-off',dict(follow1=0,follow2=0,follow3=0)),('melody-off',dict(melodie=0))]:add('barry-'+name,style=1,bars=16,points=[[.08,.03],[.24,.1],[.2,.6],[.08,.03]],pointPeriod=16,params=params)
add('barry-harmony-lock',style=1,bars=16,points=[[.08,.03],[.24,.1],[.2,.6],[.08,.03]],pointPeriod=16,sections=[dict(duration=16,hostQ=0),dict(duration=32,hostQ=16,params=dict(harmonyLock=1)),dict(duration=16,hostQ=48,params=dict(harmonyLock=0))])
for prepared in [False,True]:add('CUSTOM-colour-'+('prepared'if prepared else'unprepared'),style=10,field=fieldroot+'CUSTOM-Referenz.stromscore-field'if prepared else str(D/'inputs/CUSTOM-colour-unprepared.stromscore-field'),bars=32,points=[[.1,.1],[.9,.1],[.1,.1]],pointPeriod=32,z=0)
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
