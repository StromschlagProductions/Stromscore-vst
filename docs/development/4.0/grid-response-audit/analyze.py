"""Causal paired observations of real V9 output: same clock/seed, input vs no input."""
from pathlib import Path
import subprocess,sys,csv,io,json,zipfile,collections,math,hashlib
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here.parent/'field-distribution'))
from listening import events,midi,readback
work=Path(sys.argv[1]);reference=Path(sys.argv[2]) if len(sys.argv)>2 else Path('/tmp/stromscore-barry-dev-A/probe');out=here/'results';out.mkdir(exist_ok=True)
styles=['Neutral','Barry','Herrmann','Williams','Morricone','Dark Synth','Goldsmith','80s Pop-Rock']
fields=['sample','x','y','z','id','slot','root','type','mask','origin','first','chord_begin','chord_end','pad','bass','arp','arp_period','cached_rhythm','fresh_rhythm','plan_key','layer_group']
def parse(raw):
 ss=[];gs=[];ps=[]
 for r in csv.reader(io.StringIO(raw.decode())):
  if r[0]=='S':ss.append({k:float(v) if k in ['x','y','z'] else int(v) for k,v in zip(fields,r[1:22])}|{'on':list(map(int,r[22:]))})
  elif r[0]=='G':gs.append(dict(tick=int(r[1]),x=float(r[2]),y=float(r[3]),z=float(r[4]),id=int(r[5]),slot=int(r[6]),fit=float(r[7]),retention=float(r[8]),movement=int(r[9]),decision=r[10],chosen=int(r[11])))
  elif r[0]=='P':ps.append(dict(tick=int(r[1]),previous=int(r[2]),chosen=int(r[3])))
 return ss,gs,ps
def first_event_difference(a,b,kind):
 aa=collections.defaultdict(list);bb=collections.defaultdict(list)
 for dest,es in [(aa,a),(bb,b)]:
  for at,k,ch,n,v,o in es:
   if k==kind:dest[at].append((ch,n,v,o))
 for at in sorted(aa.keys()|bb.keys()):
  if sorted(aa[at])!=sorted(bb[at]):return at/28800
 return None
def first_pitch_difference(a,b,parts,pc=False):
 groups=[]
 for es in [a,b]:
  d=collections.defaultdict(list)
  for t,k,ch,n,v,o in es:
   if not k and o in parts:d[t].append((ch,n,v,o))
  groups.append(d)
 active=[{},{}]
 for at in sorted(groups[0].keys()|groups[1].keys()):
  for side in [0,1]:
   for ch,n,v,o in groups[side][at]:
    if v:active[side][ch,n]=o
    else:active[side].pop((ch,n),None)
  masks=[set(n%12 if pc else n for ch,n in x) for x in active]
  if masks[0]!=masks[1] and at<256*28800:return at/28800
 return None
def ledger(es):
 active={};ons=[0]*9
 for at,k,ch,n,v,o in es:
  if k:continue
  pair=ch,n
  if v:assert pair not in active,(at,pair);active[pair]=o;ons[o]+=1
  else:assert pair in active,(at,pair);active.pop(pair)
 assert not active
 return ons
def summary(raw,base):
 ss,g,p=parse(raw);es=events(raw);be=events(base);bs,_,_=parse(base)
 timeline=[];prev=None
 for s in ss:
  key=tuple(s[k] for k in ['id','slot','root','type','pad','bass','cached_rhythm','fresh_rhythm'])
  if key!=prev:timeline.append({k:s[k] for k in ['sample','x','y','id','slot','root','type','origin','first','pad','bass','cached_rhythm','fresh_rhythm']}|{'quarter_upper_bound':s['sample']/28800});prev=key
 def first_state(keys):
  for a,b in zip(ss,bs):
   if any(a[k]!=b[k] for k in keys):return a['sample']/28800
  return None
 gate=collections.Counter(x['decision'] for x in g if 8*960<=x['tick']<32*960)
 return dict(note_ons=ledger(es),baseline_note_ons=ledger(be),first_note_event_delta_q=first_event_difference(es,be,0),first_cc_delta_q=first_event_difference(es,be,1),first_carrier_pitch_delta_q=first_pitch_difference(es,be,[0,1]),first_carrier_pitchclass_delta_q=first_pitch_difference(es,be,[0,1],True),first_bass_pitch_delta_q=first_pitch_difference(es,be,[2,3]),first_material_delta_q_upper_bound=first_state(['id']),first_harmony_delta_q_upper_bound=first_state(['root','type']),first_pattern_delta_q_upper_bound=first_state(['pad','bass']),gates_q8_to32=dict(gate),gates_all=dict(collections.Counter(x['decision'] for x in g)),same_id_reselections=sum(x['chosen']==x['id'] for x in g if x['decision']=='select'),rhythm_cache_mismatch_states=sum(x['cached_rhythm']!=x['fresh_rhythm'] for x in ss),on_masks=sorted({''.join(map(str,s['on'])) for s in ss}),phrases=p,timeline=timeline,moving_gate_fit_min=min((x['fit'] for x in g if x['movement']),default=None))
cache={};checks=[]
def run(style,seed,sc,bars=32,grid=0,block=3600):
 key=(style,seed,sc,bars,grid,block)
 if key not in cache:
  args=[str(style),str(seed),str(sc),str(bars),str(grid),'0',str(block)]
  raw=subprocess.check_output([str(work/'probe'),*args]);plain=subprocess.check_output([str(work/'plain'),*args]);assert events(raw)==events(plain),('instrumentation changed MIDI',key)
  checks.append({'case':key,'instrumentation_neutral':True,'ledger_balanced':True});ledger(events(raw));cache[key]=raw
 return cache[key]
results=[]
with zipfile.ZipFile(out/'RAW.zip','w',zipfile.ZIP_DEFLATED) as archive,zipfile.ZipFile(out/'CAUSAL_MIDI_PAIRS.zip','w',zipfile.ZIP_DEFLATED) as mid:
 for style in range(8):
  seeds=[0,7,23] if style==1 else [23]
  for seed in seeds:
   base=run(style,seed,0)
   for sc in [0,1,2,3,4,5,6,7,9,10]:
    raw=run(style,seed,sc);name=f'style{style}-seed{seed}-sc{sc}-32bars-grid0';archive.writestr(name+'.csv',raw)
    results.append(dict(style=style,name=styles[style],seed=seed,scenario=sc,bars=32,grid=0,**summary(raw,base)))
 # Exact former slow route plus a confined 0..20 route, same duration, with static controls.
 for seed in [0,7,23]:
  base=run(1,seed,0,64)
  for sc in [0,11,12]:
   raw=run(1,seed,sc,64);name=f'style1-seed{seed}-sc{sc}-64bars-grid0';archive.writestr(name+'.csv',raw)
   results.append(dict(style=1,name=styles[1],seed=seed,scenario=sc,bars=64,grid=0,**summary(raw,base)))
 for grid in [1,2,3]:
  base=run(1,23,0,32,grid)
  for sc in [0,4,3]:
   raw=run(1,23,sc,32,grid);archive.writestr(f'style1-seed23-sc{sc}-32bars-grid{grid}.csv',raw)
   results.append(dict(style=1,name=styles[1],seed=23,scenario=sc,bars=32,grid=grid,**summary(raw,base)))
 # Few musical A/B pairs: same timeline, changes only by user trajectory.
 mid.writestr('BITTE_LESEN.txt',(here/'MIDI_README.txt').read_text())
 for sc,bars in [(5,32),(3,32),(11,64),(12,64)]:
  for label,scenario in [('A_no_input',0),('B_input',sc)]:
   raw=run(1,23,scenario,bars);encoded=midi(raw);decoded,_=readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,ch,n,v,o) for t,k,ch,n,v,o in events(raw))
   mid.writestr(f'seed23-sc{sc}-{label}.mid',encoded)
 # Partition neutrality using same fixed 1/8-quarter parameter updates.
 for style in range(8):
  a=events(run(style,23,2,32,0));b=events(run(style,23,2,32,0,512));assert len(a)==len(b)
  assert all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(a,b)),style
 # Exact old uninstrumented V9 probe replay, original 64-bar diagonal sc3 is new sc12.
 old=subprocess.check_output([str(reference),'render','1','23','3','0','0','64','0','0','0','3600','16','1','-1','0'])
 assert events(old)==events(run(1,23,12,64))
 archive.writestr('provenance.json',(work/'provenance.json').read_bytes())
 (out/'CATALOG_V9.csv').write_bytes(subprocess.check_output([str(reference),'catalog','0']))
 grids=[]
 with zipfile.ZipFile(out/'GRIDS.zip','w',zipfile.ZIP_DEFLATED) as gridzip:
  for style in range(8):
   raw=subprocess.check_output([str(work/'probe'),'grid',str(style)]);gridzip.writestr(f'style{style}.csv',raw)
   rows=list(csv.reader(io.StringIO(raw.decode())));orig=None;poolset=set();winner=collections.Counter();counts=[]
   for r in rows:
    options=[v.split(':') for v in r[5:]];win=int(options[0][-1]);winner[win]+=1;poolset.add(tuple(sorted(int(v[0]) for v in options)));counts.append(int(r[4]))
   grids.append(dict(style=style,name=styles[style],points=len(rows),candidate_min=min(counts),candidate_max=max(counts),unique_candidate_sets=len(poolset),seed23_cold_choices=dict(winner),diagonal=[r for r in rows if r[1]==r[2] and int(r[1]) in [0,2,5,8,10,12,15,18,20]]))
 record={'provenance':json.loads((work/'provenance.json').read_text()),'settings':{'key':'D','bpm':100,'meter':'4/4','sample_rate':48000,'density':1,'z':0,'auto_follow':True,'cc_range':[60,127],'inertia':True,'scene':False,'scene_limit':False,'drive':False,'motifs':True,'melody':True,'grid_default':'next beat','input_every_quarters':.125},'results':results,'grids':grids,'checks':checks,'partition_styles_passed':8,'original_v9_replay_exact':True,'musical_decision':'V9 preferred; V11 deferred, not present in tested source'}
 (out/'RESULTS.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
 flatkeys=['first_carrier_pitchclass_delta_q','first_bass_pitch_delta_q','first_note_event_delta_q','first_cc_delta_q','first_pattern_delta_q_upper_bound','moving_gate_fit_min','rhythm_cache_mismatch_states']
 with (out/'SUMMARY.csv').open('w') as f:
  writer=csv.writer(f);writer.writerow(['style','seed','scenario','bars','grid',*flatkeys])
  for r in results:writer.writerow([r[x] for x in ['style','seed','scenario','bars','grid',*flatkeys]])
print('Pairs/results:',len(results),'neutrality checks:',len(checks),'partition styles:8, original V9 replay exact')
