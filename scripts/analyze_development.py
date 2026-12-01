"""Auftrag06A: actual continuous MIDI/material evidence, conservative10% reference.
No engine selection overrides or forced catalog entries. Offline worker waits
are explicitly outside callbacks. Run performance separately on an idle host.
"""
from pathlib import Path
import argparse,subprocess,json,hashlib,collections,struct,zipfile
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--output',required=True);p.add_argument('--short-only',action='store_true');a=p.parse_args()
out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
names=['Neutral','Barry','Herrmann','Williams','Morricone','DarkSynth','Goldsmith','PopRock80s']
def vlq(n):
 b=[n&127];n>>=7
 while n:b.insert(0,(n&127)|128);n>>=7
 return bytes(b)
def midi(path,rows):
 streams=[[(0,b'\xff\x51\x03'+(600000).to_bytes(3,'big')),(0,b'\xff\x58\x04\x04\x02\x18\x08')]]
 for ch in range(1,17):
  track=[(round(r[0]/30),bytes([(0xb0 if r[5]else 0x90 if r[4]else 0x80)+ch-1,r[3],r[4]]))for r in rows if r[2]==ch]
  if track:streams.append(track)
 data=b'MThd'+struct.pack('>IHHH',6,1,len(streams),960)
 for stream in streams:
  stream.sort(key=lambda e:e[0]);track=b'';previous=0
  for tick,event in stream:track+=vlq(tick-previous)+event;previous=tick
  track+=b'\x00\xff\x2f\x00';data+=b'MTrk'+struct.pack('>I',len(track))+track
 path.write_bytes(data)
def analyze(raw,err,bars):
 rows=[tuple(map(int,l.split(b',')))for l in raw.splitlines()];trace=[json.loads(l)for l in err.splitlines()];perf=trace.pop();assert perf['performance']
 heard=[set()for _ in range(9)];stock=[set()for _ in range(9)];unknown=[set()for _ in range(9)];last=[0]*9;harmonies=[];counts=collections.Counter();held={};notes=[]
 for r in rows:
  if r[5]:continue
  key=r[2:4]
  if r[4]:assert key not in held;held[key]=r;counts[r[1]]+=1
  else:
   assert key in held;start=held.pop(key);notes.append([start[1],start[3],round(start[0]/30),round((r[0]-start[0])/30)])
 assert not held
 for f in trace:
  if not harmonies or harmonies[-1][1]!=f['content']:harmonies.append([f['bar'],f['content'],f['harmony']])
  for role,item in enumerate(f['sources']):
   kind,identity,content,count,hk,hi,hc=item
   if count>last[role]:
    # A physical harmonic-anchor attack can be resolved from this same
    # coherent frame. Do not assign a later harmony to an older attack.
    if not int(hc)and hk==13 and hi==f['harmony']:hc=f['content']
    if int(hc):heard[role].add((hk,hc))
    elif hk in (1,2,3):stock[role].add((hk,hi))
    else:unknown[role].add((hk,hi))
   last[role]=count
 # Real performed interval/onset/duration figures. These describe what played;
 # they do not prove a style judgment or equate every adaptation with a source.
 cells=[set()for _ in range(9)]
 for role in range(9):
  for bar in range(0,bars,2):
   ns=sorted((n for n in notes if n[0]==role and bar*3840<=n[2]<(bar+2)*3840),key=lambda n:(n[2],n[1]))
   if ns:cells[role].add(tuple((n[2]-bar*3840,n[1]-ns[0][1],n[3])for n in ns))
 durations=[b[0]-f[0]for f,b in zip(harmonies,harmonies[1:])]+([bars-harmonies[-1][0]]if harmonies else [])
 summary={'midi_sha256':hashlib.sha256(raw).hexdigest(),'notes':dict(counts),'heard_contents':[sorted(x)for x in heard],'heard_stock_families':[sorted(x)for x in stock],'unresolved':[sorted(x)for x in unknown],
  'performed_two_bar_figures':[len(x)for x in cells],'harmonic_plan_segments':harmonies,'harmonic_plan_duration_bars':durations,'performance':perf}
 return summary,rows
results=[];expert=[];diag=[]
with zipfile.ZipFile(out/'RAW_RENDERINGS.zip','w',zipfile.ZIP_DEFLATED)as archive:
 def run(style,path,bars,auto,label,variation=1,variety=.1,commands=0,restricted=0,save_midi=False):
  binary=a.after if auto else a.before
  args=[binary,str(style),str(path),str(bars),str(auto), '480',str(variation),str(variety),str(commands),str(restricted)]
  r=subprocess.run(args,capture_output=True,check=True);summary,rows=analyze(r.stdout,r.stderr,bars)
  name=f'{style}_{names[style]}_P{path}_{bars}bar_{label}_V{variation}_A{variety:g}'
  archive.writestr(name+'.csv',r.stdout);archive.writestr(name+'.jsonl',r.stderr)
  if save_midi:midi(out/(name+'.mid'),rows)
  return {'style':style,'path':path,'bars':bars,'automatic':bool(auto),'variation':variation,'variety':variety,'commands':commands,'label':label,'name':name,**summary}
 for style in range(8):
  for path in range(8):
   old=run(style,path,8,0,'A_short');new=run(style,path,8,1,'B_short');results.extend([old,new])
   # Same engine in explicit expert mode must preserve the baseline. BACK is
   # separately corrected, so this check intentionally has no button commands.
   r=subprocess.run([a.after,str(style),str(path),'8','0','480','1','.1','0','0'],capture_output=True,check=True)
   assert hashlib.sha256(r.stdout).hexdigest()==old['midi_sha256'],(style,path,'diagnostic regression')
   diag.append({'style':style,'path':path,'events_equal':True})
  if not a.short_only:
   for path in [0,1,2,5,6,7]:
    for auto in [0,1]:results.append(run(style,path,128,auto,'B_auto'if auto else'A_reference',save_midi=True))
   for variation in range(1,17):expert.append(run(style,1,16,0,'expert',variation=variation))
   for auto in [0,1]:results.append(run(style,1,64,auto,'buttons_new'if auto else'buttons_old',commands=1,save_midi=True))
   for auto in [0,1]:results.append(run(style,5,32,auto,'pool50_new'if auto else'pool50_old',variety=.5))
  print('completed style',style,flush=True)
(out/'SUMMARY.json').write_text(json.dumps({'reference':'aa93e9c /359f73c','reference_variety':.1,'key':'D','bpm':100,'meter':'4/4','control_samples':480,'notes_timebase':960,'cases':results,'expert_cases':expert,'diagnostic_regression':diag},indent=2)+'\n')
with zipfile.ZipFile(out/'DEVELOPMENT_AB_MIDI.zip','w',zipfile.ZIP_DEFLATED)as z:
 for file in sorted(out.glob('*.mid')):z.write(file,file.name)
print('complete',len(results),'renders,',len(expert),'expert renders,',len(diag),'exact diagnostic regressions')
