"""Experimental within-harmony arrangement trials; paired against no input per mode."""
from pathlib import Path
import sys,subprocess,csv,io,json,zipfile,collections,bisect
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here.parent/'field-distribution'));from listening import events,midi,readback
exe=Path(sys.argv[1]);out=here/'results';out.mkdir(exist_ok=True)
def invoke(mode,sc,seed=23,bars=32,grid=0,block=3600,key=2,protect=0,style=1):return subprocess.check_output([str(exe),*map(str,[style,seed,sc,bars,grid,0,block,mode,key,protect])])
def states(raw):return [r for r in csv.reader(io.StringIO(raw.decode())) if r[0]=='S']
def marks(raw):return [r for r in csv.reader(io.StringIO(raw.decode())) if r[0]=='X']
def layers(raw):return [r for r in csv.reader(io.StringIO(raw.decode())) if r[0]=='L']
def validate(raw):
 live={};ns=[];ons=[0]*9;ss=states(raw);ats=[int(r[1]) for r in ss]
 for at,k,ch,n,v,o in events(raw):
  if k:continue
  pair=ch,n
  if v:
   assert pair not in live,(at,pair);live[pair]=(at,n,o,v);ons[o]+=1
   if o==0:
    index=min(bisect.bisect_right(ats,at),len(ss)-1);assert (1<<(n%12))&int(ss[index][9]),('non-chord pad attack',at,n,ss[index])
  else:
   start,note,role,velocity=live.pop(pair);ns.append((start,at,note,role,velocity))
 assert not live
 return ns,ons

def first_carrier_diff(a,b,outputs):
 groups=[]
 for raw in [a,b]:
  group=collections.defaultdict(list)
  for at,k,ch,n,v,o in events(raw):
   if not k and o in outputs:group[at].append((ch,n,v,o))
  groups.append(group)
 live=[{},{}]
 for t in sorted(groups[0].keys()|groups[1].keys()):
  for side in [0,1]:
   for ch,n,v,o in groups[side][t]:
    if v:live[side][ch,n]=o
    else:live[side].pop((ch,n),None)
  if set(live[0])!=set(live[1]):return t/28800
 return None

def first_attack_difference(a,b,output):
 aa=collections.Counter((t,ch,n) for t,k,ch,n,v,o in events(a) if k==0 and v>0 and o==output)
 bb=collections.Counter((t,ch,n) for t,k,ch,n,v,o in events(b) if k==0 and v>0 and o==output)
 aa.subtract(bb);times=[v[0] for v,count in aa.items() if count];return None if not times else min(times)/28800

def harmonic_line(raw):return [(r[1],*r[5:9],r[10],r[11]) for r in states(raw)]
def note_snapshot(raw,q):
 live={}
 for at,k,ch,n,v,o in events(raw):
  if at>round(q*28800):break
  if k:continue
  if v:live[ch,n]=o
  else:live.pop((ch,n),None)
 return {name:sorted(n for (ch,n),o in live.items() if o==output) for output,name in [(0,'LF'),(2,'LB'),(3,'KB')]}
rows=[];checks=[];raws={}
with zipfile.ZipFile(out/'EXPERIMENT_RAW.zip','w',zipfile.ZIP_DEFLATED) as z:
 for seed in [0,7,23]:
  for mode in [0,1,2]:
   for sc in [0,1,4,5,6,7,8,11,13]:
    bars=64 if sc==11 else 32;key=(mode,sc,seed);raw=invoke(mode,sc,seed,bars);ns,ons=validate(raw);raws[key]=raw
    z.writestr(f'mode{mode}-seed{seed}-sc{sc}.csv',raw)
    base=raws[(mode,0,seed)] if bars==32 else invoke(mode,0,seed,bars)
    prod=raws[(0,sc,seed)]
    assert harmonic_line(prod)==harmonic_line(raw),('harmonic trajectory changed',key)
    first=first_carrier_diff(raw,base,[0]);bass=first_carrier_diff(raw,base,[2,3]);xs=marks(raw)
    rows.append(dict(mode=mode,seed=seed,scenario=sc,bars=bars,first_pad_pitch_difference_vs_no_input_q=first,first_bass_pitch_difference_vs_no_input_q=bass,ons=ons,first_pad_attack_difference_q=first_attack_difference(raw,base,0),first_bass_attack_difference_q=first_attack_difference(raw,base,2),same_harmonic_timeline_as_cache_fixed=True,commits=[{'quarter':int(r[1])/960,'x':float(r[2]),'y':float(r[3]),'progress':float(r[4]),'stage':int(r[5]),'id':int(r[6])} for r in xs],snapshots={str(q):note_snapshot(raw,q) for q in [0,8,9,10,16,24]},ledger_balanced=True))
 # Existing non-Barry profiles and explicit manual/Hold/density overrides remain outside the experiment.
 for mode in [1,2]:
  for style in [0,2,3,4,5,6,7]:
   a,b=invoke(0,4,style=style),invoke(mode,4,style=style);assert events(a)==events(b);checks.append({'mode':mode,'other_style':style,'identical':True})
  for protect in [1,2,3,5]:
   a,b=invoke(0,13,protect=protect),invoke(mode,13,protect=protect);assert events(a)==events(b);checks.append({'mode':mode,'protect':protect,'identical':True})
  for key in range(12):
   raw=invoke(mode,13,key=key,protect=4);validate(raw);checks.append({'mode':mode,'key':key,'limited_register':True,'ledger_and_chord_pitches':True})
  # Offbeat input is quantized by the existing metric grid, not a local debounce clock.
  for grid,expected in [(0,9),(1,12),(2,16),(3,16)]:
   a=invoke(mode,13,grid=grid);b=invoke(mode,13,grid=grid,block=512)
   aa,bb=events(a),events(b);assert len(aa)==len(bb) and all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(aa,bb))
   commits=marks(a);assert int(commits[0][1])/960==expected;validate(a);checks.append({'mode':mode,'grid':grid,'commit_q':expected,'block_partition_equivalence':True})
 # Save real Goldsmith layer selections and E streams as the reusable-path example.
 gold={}
 for sc in [0,4]:
  raw=invoke(0,sc,style=6);validate(raw);gold[str(sc)]=layers(raw);z.writestr(f'goldsmith-sc{sc}.csv',raw)
 gold_changes={}
 for key,rs in gold.items():
  last=None;diff=[]
  for r in rs:
   if r[2:]!=last:diff.append({'quarter_upper_bound':int(r[1])/28800,'id':int(r[2]),'group':int(r[3]),'layers':list(map(int,r[4:13])),'sequences':list(map(int,r[13:]))});last=r[2:]
  gold_changes[key]=diff
 with zipfile.ZipFile(out/'WITHIN_WENDUNG_MIDI.zip','w',zipfile.ZIP_DEFLATED) as dest:
  for mode in [0,1,2]:
   for sc in [0,5,13,11]:
    raw=raws[mode,sc,23];data=midi(raw);decoded,_=readback(data);assert sorted(decoded)==sorted((round(t/30),k,ch,n,v,o) for t,k,ch,n,v,o in events(raw));dest.writestr(f'E{mode}-seed23-sc{sc}.mid',data)
  dest.writestr('BITTE_LESEN.txt',(here/'MIDI_README.txt').read_text())
record={'runtime_basis':json.loads((exe.parent/'provenance.json').read_text()),'experimental_only':True,'cases':rows,'checks':checks,'goldsmith_layer_changes':gold_changes,'warning':'Two-anchor normalized weighting and three voicing states are editorial feasibility assumptions, not a finished production grammar. E2 bass may start on a later natural half-note onset.'}
(out/'EXPERIMENT_RESULTS.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print('Experimental paired cases',len(rows),'additional controls',len(checks),'same harmony timelines; note ledgers/pitch masks/12-key range/partitions passed')
for r in rows:
 if r['seed']==23 and r['scenario'] in [5,13,6,7]:print('mode',r['mode'],'sc',r['scenario'],'pad',r['first_pad_pitch_difference_vs_no_input_q'],'bass',r['first_bass_pitch_difference_vs_no_input_q'],'ons',r['ons'][:4])
