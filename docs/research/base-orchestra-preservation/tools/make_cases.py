from pathlib import Path
import json,copy,xml.etree.ElementTree as ET
ROOT=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());OUT=ROOT/'docs/research/base-orchestra-preservation';inputs=OUT/'inputs';inputs.mkdir(exist_ok=True)
old=ROOT/'docs/research/orchestral-intelligence';cases=[]
def add(id,**kw):
 c=dict(id=id,style=0,seed=23,bars=32,z=0,path=2,block=256,sr=48000,bpm=100,field=str(old/'inputs/CUSTOM-Referenz.stromscore-field'));c.update(kw);cases.append(c)
for name in json.loads((old/'measurements/cases.json').read_text()):
 m=json.loads((old/'measurements'/name/'meta.json').read_text());add('reference-'+name,style=m['style'],path=m['path'],z=m['z'],seed=m['seed'],bars=m['bars'],jam=m['jam'],field=str(old/'inputs'/Path(m['command'][7]).name))
for s in range(12):
 for z in [.1,.25,.6,.79,.8,.85,.9,.95]:
  for path in [2,7,9]:
   for seed in [7,23]:add(f'full-unrest-s{s}-z{z}-p{path}-seed{seed}',style=s,z=z,path=path,seed=seed)
 for z in [0,.5,1]:
  for path in [12,13]:add(f'corner-s{s}-z{z}-p{path}',style=s,z=z,path=path)
  for path in [2,9]:add(f'unavailable-s{s}-z{z}-p{path}',style=s,z=z,path=path,extraNoise=1)
 for block,sr in [(64,44100),(64,48000),(127,48000)]:
  for key in [0,11]:add(f'host-s{s}-b{block}-sr{sr}-key{key}',style=s,z=.9,path=9,block=block,sr=sr,bars=16,params={'key':key,'swing':.27},bpm=100 if key==0 else 120)
 for mode in range(3):
  params=[{'dichte':0},{'dichte':.3,'follow1':0,'follow2':0,'follow3':0,'melodie':0},{'dichte':.7,'mute2':1,'melodieMotiv':0,'motiv':0,'legato':0,'stichModus':1}][mode]
  add(f'manual-s{s}-m{mode}',style=s,path=9,z=.95,params=params,drums=mode==2,export=True)
 for num in [3,5,7]:add(f'meter-s{s}-{num}-8',style=s,path=9,z=.85,num=num,den=8,bars=32,sections=[dict(duration=105,hostQ=0,playing=True)])
 for z in [0,1]:
  seqs={
   'continue':[dict(duration=32,hostQ=0),dict(duration=1,hostQ=32,playing=False),dict(duration=32,hostQ=32)],
   'restart':[dict(duration=32,hostQ=12),dict(duration=1,hostQ=44,playing=False),dict(duration=1,hostQ=0,playing=False),dict(duration=32,hostQ=0)],
   'seek-loop':[dict(duration=24,hostQ=0),dict(duration=16,hostQ=48,hold=True),dict(duration=16,hostQ=8,loop=True),dict(duration=16,hostQ=8,loop=True),dict(duration=16,hostQ=24,hold=False)],
   'stopped-change':[dict(duration=16,hostQ=0),dict(duration=1,hostQ=16,playing=False,params={'key':5,'komponist':(s+1)%12},point={'faerbung':.8,'intensitaet':.75}),dict(duration=32,hostQ=16,point={'faerbung':.8,'intensitaet':.75})]}
  for kind,sections in seqs.items():add(f'transport-s{s}-z{z}-{kind}',style=s,z=z,path=8,bars=32,block=64,sections=sections)
 add(f'cc-switch-s{s}',style=s,z=.95,path=9,bars=32,sections=[dict(duration=16,hostQ=0),dict(duration=1,hostQ=16,playing=False,params={'dynamikCc':0}),dict(duration=16,hostQ=16),dict(duration=16,hostQ=32,params={'dynamikCc':1})])
for xy in [0,.02,.05,.08,.1,.12,.15,.2,.25,.3,.35]:
 for z in [0,.5]:
  for seed in [7,23]:add(f'barry-lower-{xy}-z{z}-seed{seed}',style=1,x=xy,y=xy,z=z,seed=seed,bars=32)
# Only extra orchestration intentions differ. The exact same file is accepted
# by both versions; 4.x ignores those unknown attributes, no musical data is removed.
tree=ET.parse(old/'inputs/CUSTOM-Mix5.stromscore-field')
for t in tree.findall('.//INTERPRETATION'):t.set('piano','1');t.set('brass','1')
extra=inputs/'CUSTOM-extra-intentions.stromscore-field';tree.write(extra,encoding='utf-8',xml_declaration=True)
for z in [0,.5,1]:
 for path in [2,7,8,9]:add(f'custom-extra-intentions-z{z}-p{path}',style=10,path=path,z=z,field=str(extra.resolve()))
for c in cases:(inputs/(c['id']+'.json')).write_text(json.dumps(c,indent=2)+'\n')
(OUT/'CASES.json').write_text(json.dumps(cases,indent=2)+'\n');print(len(cases),'new actual processor inputs')
