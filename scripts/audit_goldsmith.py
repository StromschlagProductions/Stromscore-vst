"""Automatic production atlas and actual-engine MIDI examples (no forced sources).
Usage: python scripts/audit_goldsmith.py DIAGNOSTIC_PROBE [REFERENCE_PROBE]
"""
from pathlib import Path
import collections,hashlib,itertools,json,subprocess,sys,struct,zipfile
ROOT=Path(__file__).resolve().parents[1];F=ROOT/'docs/research/jerry-goldsmith';probe=Path(sys.argv[1]).resolve();reference=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else None
inv=json.loads((F/'TECHNICAL_INVENTORY.json').read_text(encoding='utf-8'));manifest=json.loads((ROOT/'data/goldsmith/vocabulary.json').read_text(encoding='utf-8'));runtime={v:r['id']for r in inv['records']for v in r['runtime']}
roles=['LF','KF','LB','KB','AR','TU','ST','GS','HM']
def args(xyz,variation=3,path=13,bars=64,block=512,key=2,routing=0,voices=3,variety=.5,manual=0,follow=1):return [6,path,voices,block,bars,0,variation,manual,follow,0,4,4,0,0,0,key,0,100,0,0,*xyz,routing,variety,0,-1,127,follow,1]
def vlq(n):
 b=[n&127];n>>=7
 while n:b.insert(0,128+(n&127));n>>=7
 return bytes(b)
def write_midi(path,rows):
 data=bytearray(b"\x00\xff\x51\x03\x09\x27\xc0\x00\xff\x58\x04\x04\x02\x18\x08");previous=0
 for sample,out,ch,n,v,kind in rows:
  assert kind in (0,1)
  tick=round(sample/30);status=0xB0 if kind else 0x90 if v else 0x80
  data+=vlq(tick-previous)+bytes([status|(ch-1),n,v]);previous=tick
 data+=b'\x00\xff\x2f\x00';path.write_bytes(b'MThd'+struct.pack('>IHHH',6,0,1,960)+b'MTrk'+struct.pack('>I',len(data))+data)
def run(a,binary=probe,stamp_notes=False):
 result=subprocess.run([str(binary),*map(str,a)],capture_output=True,text=True,check=True)
 rows=[tuple(map(int,line.split(',')))for line in result.stdout.splitlines()];ons=[r for r in rows if not r[5]and r[4]]
 active={};intervals=collections.defaultdict(list);counts=collections.Counter();sources=collections.Counter();admitted=collections.Counter();sounding_harmonies=collections.Counter();harm=[];physical=[];motif_matches={};stamped={}
 for sample,out,ch,n,v,kind in rows:
  if kind:continue
  k=(ch,n)
  if v:
   assert k not in active,(a,'duplicate',k,sample);active[k]=(sample,out);counts[roles[out]]+=1
  else:
   assert k in active,(a,'unowned off',k,sample);begin,owner=active.pop(k);assert sample>begin;intervals[roles[owner]].append((begin,sample))
 assert not active,(a,active)
 for line in result.stderr.splitlines():
  p=line.split(',')
  if p[0]=='C':
   physical.append((int(p[1]),int(p[4]),int(p[5]),int(p[3])));stamped[int(p[1]),int(p[4]),int(p[5])]=int(p[2])
   if int(p[4])in (0,1):sounding_harmonies[p[2]]+=1
  if p[0]=='J':
   source=p[3]if p[3].startswith('JG-')else runtime.get(int(p[3]),'')
   if source:admitted[source]+=1
  if p[0]=='M'and int(p[14])and int(p[3])in runtime:
   motif_matches[int(p[1]),int(p[2]),int(p[12])]=int(p[3]);admitted[runtime[int(p[3])]]+=1
  if p[0]=='H':harm.append([int(p[1]),int(p[2])])
 for sample,output,note,source in physical:
  source=source or motif_matches.get((sample,output,note),0)
  if source in runtime:sources[runtime[source]]+=1
 total=a[4]*115200;gates={};longest={};silence={}
 for role in roles:
  spans=[]
  for begin,end in sorted(intervals[role]):
   if spans and begin<=spans[-1][1]:spans[-1][1]=max(end,spans[-1][1])
   else:spans.append([begin,end])
  gates[role]=round(sum(e-b for b,e in spans)/total,5);longest[role]=round(max((e-b for b,e in spans),default=0)/28800,4)
  edges=[[0,0],*spans,[total,total]];silence[role]=round(max(edges[i+1][0]-edges[i][1]for i in range(len(edges)-1))/28800,4)
 analysis=dict(args=list(a),note_ons=dict(counts),gate_fraction=gates,longest_active_quarters=longest,longest_silence_quarters=silence,sources=dict(sources),admitted=dict(admitted),sounding_harmonies=dict(sounding_harmonies),harmonic_choices=harm,sha256=hashlib.sha256(result.stdout.encode()).hexdigest())
 if stamp_notes:analysis['_contexts']=stamped
 return analysis,rows
cases=[];played=collections.Counter()
# Five samples on each axis includes all faces, edges and corners. Four independent
# variation/variety contracts exercise selection without an imposed catalog index.
if '--examples-only'in sys.argv:
 cases=json.loads((F/'P1_PRODUCTION.json').read_text(encoding='utf-8'))['cases']
 for row in cases:played.update(row['sources'])
else:
 for i,xyz in enumerate(itertools.product([0,.25,.5,.75,1],repeat=3)):
  for variation,variety in [(1,0),(3,.5),(9,1),(17,.5)]:
   row,unused=run(args(xyz,variation=variation,variety=variety));cases.append(row);played.update(row['sources'])
  if i%25==0:print('XYZ positions',i,'cases',len(cases),flush=True)
 for path in (11,12):
  for variation in (1,9):
   for routing in (0,5,6):
    row,unused=run(args((.4,.7,.6),path=path,variation=variation,routing=routing,bars=128));cases.append(row);played.update(row['sources'])
# A/B examples are neutral vs Goldsmith on identical input trajectories. They are
# shared engine output, never the canonical reference-study arrangement scripts.
folder=F/'P1_MIDI';folder.mkdir(exist_ok=True)
examples=[('Dunkle_Ruhe',(0,0,0),13),('Science_Fiction_Bedrohung',(.15,.45,.8),13),('Lyrische_Melancholie',(.7,.25,.2),13),('Halbton_Superposition',(.2,.6,.65),13),('Asymmetrische_Bewegung',(.2,.85,.9),13),('Additive_Felder',(.5,.2,.3),13),('Konstante_Entwicklung',(.5,.6,.5),13),('XYZ_Fahrt',(.5,.7,.6),11)]
example_rows=[]
for name,xyz,path in examples:
 a=args(xyz,path=path,bars=128)
 if name in ('Halbton_Superposition','Additive_Felder'):
  eligible=[r for r in cases if (r['sources'].get('JG-Q-022',0)>0 if name=='Halbton_Superposition'else r['sounding_harmonies'].get('90047',0)>0)]
  if eligible:a=max(eligible,key=lambda r:r['sources'].get('JG-Q-022',0)if name=='Halbton_Superposition'else r['sounding_harmonies'].get('90047',0))['args'].copy();a[4]=128
 if name in ('Halbton_Superposition','Additive_Felder'):a[2]=0
 if name=='Additive_Felder':a[18]=(1<<2)|(1<<3) # isolate the actual additive harmony, same mute state for A/B
 row,notes=run(a,stamp_notes=True);contexts=row.pop('_contexts');write_midi(folder/(name+'_Goldsmith.mid'),notes)
 with (folder/(name+'_Goldsmith.csv')).open('w')as out:
  out.write('tick_on,tick_off,duration_ticks,role,channel,midi_note,velocity,harmony_at_onset\n');active={};completed=[]
  for sample,output,ch,note,velocity,kind in notes:
   if kind:continue
   if velocity:active[ch,note]=(sample,output,velocity)
   else:
    start,owner,vel=active.pop((ch,note));harmony=contexts.get((start,owner,note),0)
    completed.append((round(start/30),round(sample/30),round((sample-start)/30),roles[owner],ch,note,vel,harmony))
  for event in sorted(completed):out.write(','.join(map(str,event))+'\n')
 example_rows.append(dict(name=name,analysis=row,first_events=notes[:100]));played.update(row['sources'])
 if reference:
  a[0]=0;neutral,notes=run(a,reference);write_midi(folder/(name+'_Neutral.mid'),notes)
(F/'P1_PRODUCTION.json').write_text(json.dumps(dict(reference='e6e9ca3',cases=cases,actually_played=dict(played),examples=example_rows),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Registration, source validation and normal-context admission are distinct evidence.
admission=collections.Counter();harmonic_choices=collections.Counter();sounded=collections.Counter()
for r in cases:
 admission.update(r['admitted']);sounded.update(r['sounding_harmonies'])
 for at,harmony in r['harmonic_choices']:harmonic_choices[str(harmony)]+=1
production_ids=[]
for r in inv['records']:
 harmonic=r['category']=='harmony';keys=[str(i)for i in r['runtime']]
 production_ids.append(dict(id=r['id'],category=r['category'],status=r['status'],registered=bool(keys),
  data_contract_validated=bool(keys),normal_context_admissions=sum(harmonic_choices[k]for k in keys)if harmonic else admission[r['id']],
  physical_note_ons=sum(sounded[k]for k in keys)if harmonic else sum(case['sources'].get(r['id'],0)for case in cases),
  interpretation='Harmony count is LF/KF physical note-ons; figure count uses physical source stamps or matched performed melodic plans. No inferred playback from selection alone.'))
(F/'P1_PRODUCTION_IDS.json').write_text(json.dumps(dict(reference='e6e9ca3',normal_cases=len(cases),records=production_ids),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (F/'P1_XYZ_COVERAGE.csv').open('w',encoding='utf-8')as f:
 f.write('x,y,z,variation,variety,harmonic_selections,'+','.join(roles)+'\n')
 for r in cases:
  a=r['args'];f.write(','.join(map(str,[*a[20:23],a[6],a[24],len(r['harmonic_choices']),*[r['note_ons'].get(role,0)for role in roles]]))+'\n')
with zipfile.ZipFile(F/'P1_MIDI_LISTENING.zip','w',zipfile.ZIP_DEFLATED)as z:
 for file in sorted(folder.iterdir()):z.write(file,file.name)
print('Automatic cases',len(cases),'actually played figure IDs',len(played),'note-ons',sum(sum(r['note_ons'].values())for r in cases),flush=True)
