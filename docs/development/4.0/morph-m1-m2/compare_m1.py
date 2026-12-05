"""Exact note/CC event comparison against an independently compiled 3c1ced0."""
from pathlib import Path
import sys,subprocess,hashlib,json,zipfile,collections
old,current,oldtest,newtest=map(Path,sys.argv[1:5]);out=Path(__file__).parent/'m1';out.mkdir(exist_ok=True)
def run(exe,args):return subprocess.check_output([str(exe),*map(str,args)])
def count(raw):
 c=[0]*9;cc=0
 for row in raw.decode().splitlines():
  r=row.split(',');
  if int(r[2]):cc+=1
  elif int(r[5]):c[int(r[6])]+=1
 return dict(note_ons=c,cc_events=cc)
records=[]
# Exact archived reference files, including its non-foreground baseline controls.
with zipfile.ZipFile('docs/development/4.0/barry-morph-p1/results/RAW.zip') as archive:
 routes={0:'01_Farbstimme_langsam',1:'02_Farbstimme_Umkehr',2:'03_Farbstimme_Spruenge',10:'04_Bass_langsam',11:'05_Bass_Umkehr',12:'06_Bass_Spruenge',20:'07_H10_H26_regulaer',30:'08_Eckdiagonale_Z0',40:'09_Korridor_verlassen',3:'10_Farbe_ohne_Eingriff',13:'11_Bass_ohne_Eingriff'}
 for route,name in routes.items():
  for enabled,label in [(0,'A_V9_Cachefix'),(1,'B_Prototyp')]:
   args=['dump',enabled,route,96,'/dev/stdout'];a=run(oldtest,args);b=run(newtest,args);archived=archive.read(name+'_'+label+'.csv');assert a==archived and a==b,(route,label,'archived MIDI/CC/state mismatch')
   records.append(dict(kind='archived_reference',route=route,enabled=bool(enabled),sha256=hashlib.sha256(b).hexdigest(),equal=True))
cases=[]
# All keys, swing, all four grids and foreground; includes reverse/fast/static/exits.
for key in range(12):
 for route in [0,1,2,10,11,12]:cases.append([1,route,-1,key,512,key%4,.6 if key%2 else 0,23,1])
for profile in range(8):
 for route in [0,11,21,30,40]:cases.append([profile,route,-1,2,1024,0,.4,7,1])
for route in [1,11,22,40]:
 for block in [64,128,256,512,1024,4096]:cases.append([1,route,-1,2,block,0,.6,23,1])
for z in [0,.2,.3,.6,1]:
 for route in [1,11,31,51,61,71,81]:cases.append([1,route,z,2,512,0,0,23,0])
for pattern in [1,2,4,12]:
 for follow in [0,1]:cases.append([1,11,0,2,512,0,.4,23,1,pattern,follow])
for route in [1,11,40]:cases.append([1,route,-1,2,512,0,.4,23,1,0,1,1])
for args in cases:
 a=run(old,args);b=run(current,args);assert a==b,('M1 exact event mismatch',args)
 records.append(dict(kind='actual_generator',args=args,sha256=hashlib.sha256(b).hexdigest(),equal=True,**count(b)))
(out/'REFERENCE_COMPARISON.json').write_text(json.dumps({'reference':'3c1ced0e8a792945cccf853e3fc8cb40e67c6468','archived_cases':22,'additional_cases':len(cases),'all_exact_events_and_cc_equal':True,'records':records},indent=2)+'\n')
print('M1:',22,'archived reference streams including states,',len(cases),'independent actual Generator cases; exact full event/CC equality, twelve keys, profiles, grids, swing, blocks, manual/Follow and transport.')
