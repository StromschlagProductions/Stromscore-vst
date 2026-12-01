"""Continuous fixed-XYZ A/B MIDI, actual material trace and reproducible summary."""
from pathlib import Path
import argparse,subprocess,json,hashlib,collections,struct,zipfile
p=argparse.ArgumentParser();p.add_argument('--probe',required=True);p.add_argument('--output',required=True);a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
names=['Neutral','Barry','Herrmann','Williams','Morricone','DarkSynth','Goldsmith','PopRock80s']
positions=[(.2,.4,.3),(.45,.75,.65),(.8,.9,.9)]
def vlq(n):
 b=[n&127];n>>=7
 while n:b.insert(0,(n&127)|128);n>>=7
 return bytes(b)
def midi(path,rows,trace):
 streams=[[(0,b'\xff\x51\x03'+(600000).to_bytes(3,'big')),(0,b'\xff\x58\x04\x04\x02\x18\x08')]]
 previous=None
 for frame in trace:
  if frame['command']or frame['status']!=previous:
   text=f"{frame['bar']:.3f}: command={frame['command']} status={frame['status']} harmony={frame['harmony']}".encode();streams[0].append((round(frame['sample']/30),b'\xff\x06'+vlq(len(text))+text))
  previous=frame['status']
 for channel in range(1,17):
  track=[]
  for sample,role,ch,note,vel,kind in rows:
   if ch==channel:track.append((round(sample/30),bytes([(0xb0 if kind else 0x90 if vel else 0x80)+ch-1,note,vel])))
  if track:streams.append(track)
 data=b'MThd'+struct.pack('>IHHH',6,1,len(streams),960)
 for stream in streams:
  stream.sort(key=lambda e:e[0]);track=b'';previous=0
  for tick,event in stream:track+=vlq(tick-previous)+event;previous=tick
  track+=b'\x00\xff\x2f\x00';data+=b'MTrk'+struct.pack('>I',len(track))+track
 path.write_bytes(data)
def vocabulary(trace):
 roles=[set()for _ in range(9)];stock=[set()for _ in range(9)];unresolved=[set()for _ in range(9)];last=[0]*9;harmonies=set()
 for frame in trace:
  # Harmonic identities describe authored content, not merely catalog names.
  harmonies.add(frame['content'])
  for role,item in enumerate(frame['sources']):
   kind,identity,content,count,heard_kind,heard,heard_content=item
   if count>last[role]and heard_kind:
    if int(heard_content):roles[role].add((heard_kind,heard_content))
    elif heard_kind in(1,2,3):stock[role].add((heard_kind,heard))
    else:unresolved[role].add((heard_kind,heard))
   last[role]=count
 return {'selected_harmonic_contents':sorted(harmonies),'realized_role_contents':[sorted(items)for items in roles],'realized_stock_families':[sorted(items)for items in stock],'unresolved_realized_sources':[sorted(items)for items in unresolved]}
results=[]
for style,name in enumerate(names):
 for pos,xyz in enumerate(positions):
  runs=[]
  for actions,label in [(0,'A_unveraendert'),(1,'B_Alternative_Zurueck')]:
   run=subprocess.run([a.probe,str(style),str(pos),str(actions)],capture_output=True,check=True)
   rows=[tuple(map(int,line.split(b',')))for line in run.stdout.splitlines()];trace=[json.loads(line)for line in run.stderr.splitlines()]
   held=set()
   for row in rows:
    if row[5]:continue
    key=row[2:4]
    if row[4]:assert key not in held,(style,pos,row);held.add(key)
    else:assert key in held,(style,pos,row);held.remove(key)
   assert not held
   base=f'{style}_{name}_XYZ{pos}_{label}'
   (out/(base+'.jsonl')).write_bytes(run.stderr)
   midi(out/(base+'.mid'),rows,trace)
   ons=collections.Counter(r[1]for r in rows if r[5]==0 and r[4])
   decisions=[f for f,previous in zip(trace,[None]+trace[:-1])if f['status']==3 and(previous is None or previous['status']!=3)]
   runs.append({'kind':label,'midi_sha256':hashlib.sha256(run.stdout).hexdigest(),'note_ons':dict(ons),'adoptions':decisions,'file':base+'.mid','vocabulary':vocabulary(trace)})
  # Commands don't change the prefix. All accepted differences have additionally
  # passed content + actual-render checks inside AlternativeSearch.
  results.append({'style':style,'name':name,'xyz':xyz,'bars':64,'runs':runs,'changed':runs[0]['midi_sha256']!=runs[1]['midi_sha256']})
  print('A/B',style,pos,'adoptions',len(runs[1]['adoptions']),flush=True)
# All 16 expert settings at the middle reference point. This is a material
# survey, not a proof of exhaustive XYZ/library reachability.
survey=[]
for style,name in enumerate(names):
 for variation in range(1,17):
  run=subprocess.run([a.probe,str(style),'1','0',str(variation)],capture_output=True,check=True)
  trace=[json.loads(line)for line in run.stderr.splitlines()]
  survey.append({'style':style,'variation':variation,**vocabulary(trace)})
 print('expert material survey',style,flush=True)
(out/'EXPERT_MATERIAL_SURVEY.json').write_text(json.dumps({'xyz':positions[1],'bars_per_setting':64,'scope':'realized material snapshots at bar boundaries; no exhaustive event identity claim','cases':survey},indent=2)+'\n')
(out/'SUMMARY.json').write_text(json.dumps({'reference':'fa3da47','product_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'source_tree':subprocess.check_output(['git','rev-parse','HEAD:Source'],text=True).strip(),'readiness':'offline host explicitly waits outside callbacks for worker completion','key':'D','bpm':100,'meter':'4/4','ppq':960,'sample_rate':48000,'block':480,'variation':3,'variety':.6,'melody':True,'command_bars':{'Alternative':[8,16,40],'Zurueck':[24,48]},'cases':results},indent=2)+'\n')
with zipfile.ZipFile(out/'ALTERNATIVE_AB_MIDI.zip','w',zipfile.ZIP_DEFLATED)as z:
 for path in sorted(out.glob('*.mid')):z.write(path,path.name)
print('complete',sum(r['changed']for r in results),'of',len(results),'changed')
