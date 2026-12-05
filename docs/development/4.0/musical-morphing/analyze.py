"""Validate and export controlled musical corridors, with causal no-input pairs."""
from pathlib import Path
import subprocess,sys,csv,io,json,zipfile,collections,bisect,hashlib
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here.parent/'field-distribution'));from listening import events,midi,readback
exe=Path(sys.argv[1]);out=here/'results';out.mkdir(exist_ok=True)
def run(mode,pair,route,bars=32,block=3600,key=2,grid=0):return subprocess.check_output([str(exe),*map(str,[mode,pair,route,bars,block,key,grid])])
def split(raw):
 r=list(csv.reader(io.StringIO(raw.decode())));return ([x for x in r if x[0]=='S'],[x for x in r if x[0]=='M'],[x for x in r if x[0]=='I'])
def verify(raw,key):
 es=events(raw);ss,ms,ins=split(raw);times=[int(s[1]) for s in ss];active={};notes=[];snap=[];at=0;ons=[0]*9
 def apply(e):
  t,k,ch,n,v,o=e
  if k:return
  if v:
   assert (ch,n) not in active,(t,ch,n);active[ch,n]=(t,o,v);ons[o]+=1
   if o in [0,4]:
    s=ss[min(bisect.bisect_right(times,t),len(ss)-1)];assert (1<<(n%12))&int(s[9]),('nonchord pad/arp',e,s)
  else:
   begin,out,velocity=active.pop((ch,n));notes.append((begin,t,n,out,velocity))
 for s in ss:
  limit=int(s[1])-1
  while at<len(es) and es[at][0]<=limit:apply(es[at]);at+=1
  bass=[n for (ch,n),(begin,o,v) in active.items() if o==2]
  assert len(bass)<=1,('bass overlap',s,bass)
  for n in bass:assert n%12==(key+int(s[7]))%12,('wrong bass class',s,bass)
  pad=[n for (ch,n),(begin,o,v) in active.items() if o==0];assert len(pad)<=6
  snap.append({'quarter_upper_bound':int(s[1])/28800,'t':float(s[5]),'slot':int(s[6]),'root':int(s[7]),'type':int(s[8]),'pad':sorted(pad),'bass':bass,'origin':int(s[10]),'scene':int(s[11]),'bass_phase':int(s[12]),'bass_cell':int(s[13]),'on':list(map(int,s[14:]))})
 while at<len(es):apply(es[at]);at+=1
 assert not active
 assert not (ons[7] or ons[8]),'foreground intentionally disabled in these accompaniment studies'
 end=int(ss[-1][1])
 def gap(outputs):
  intervals=sorted((a,b) for a,b,n,o,v in notes if o in outputs);last=0;largest=0
  for a,b in intervals:largest=max(largest,a-last);last=max(last,b)
  return max(largest,end-last)/28800
 assert gap([0])==0,('unplanned pad silence',gap([0]))
 assert gap([2])<=.250001,('unplanned bass silence',gap([2]))
 changes=[];previous=None
 for state in snap:
  signature=(state['slot'],state['root'],state['type'],tuple(state['pad']),tuple(state['bass']),state['bass_cell'],tuple(state['on']),state['origin'])
  if signature!=previous:changes.append(state);previous=signature
 return dict(note_ons=ons,pad_max_silence_q=gap([0]),bass_max_silence_q=gap([2]),ledger_balanced=True,shared_chord_mask=True,bass_root_and_single_owner=True,decisions=[dict(tick=int(x[1]),quarter=int(x[1])/960,t=float(x[2]),slots=int(x[3]),slot=int(x[4]),root=int(x[5]),type=int(x[6]),bass_cell=int(x[7]),harmony_changed=int(x[8]),bass_changed=int(x[9]),bass_origin=int(x[10]),bass_entered=int(x[11])) for x in ms],snapshots=changes)
def first_attack_delta(a,b,output):
 x=collections.Counter((t,ch,n) for t,k,ch,n,v,o in events(a) if k==0 and v and o==output);x.subtract((t,ch,n) for t,k,ch,n,v,o in events(b) if k==0 and v and o==output)
 times=[v[0] for v,count in x.items() if count];return None if not times else min(times)/28800
raws={};results=[];controls=[]
with zipfile.ZipFile(out/'RAW.zip','w',zipfile.ZIP_DEFLATED) as z:
 for mode in [1,2]:
  for pair in [1,2,3]:
   base=run(mode,pair,0)
   for route in [0,1,2,3,4,5]:
    raw=base if route==0 else run(mode,pair,route);name=f'mode{mode}-pair{pair}-route{route}.csv';z.writestr(name,raw);raws[mode,pair,route]=raw
    metrics=verify(raw,2);results.append({'mode':mode,'pair':pair,'route':route,'first_pad_attack_delta_vs_no_input_q':first_attack_delta(raw,base,0),'first_bass_attack_delta_vs_no_input_q':first_attack_delta(raw,base,2),**metrics})
    if route==3:assert [x for x in events(raw) if x[0]<9*28800]==[x for x in events(base) if x[0]<9*28800]
 for mode in [1,2]:
  for pair in [1,2,3]:
   for key in range(12):verify(run(mode,pair,3,key=key),key)
   controls.append({'mode':mode,'pair':pair,'twelve_keys_passed':True})
   for route in [2,3,4]:
    a=events(raws[mode,pair,route]);braw=run(mode,pair,route,block=512);b=events(braw);verify(braw,2)
    assert len(a)==len(b) and all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(a,b));controls.append({'mode':mode,'pair':pair,'route':route,'partition_equivalence':True})
 for grid,expected in [(0,9),(1,12),(2,16),(3,16)]:
  for pair in [1,2,3]:
   raw=run(2,pair,3,grid=grid);r=verify(raw,2);assert r['decisions'][0]['quarter']==expected
   controls.append({'pair':pair,'grid':grid,'first_commit':expected})
 for pair in [1,2,3]:
  for route in [0,3]:
   assert events(raws[1,pair,route])==events(raws[2,pair,route]);controls.append({'pair':pair,'route':route,'discrete_equals_morph':True})
 for route in [1,2,4,5]:
  assert events(raws[1,3,route])==events(raws[2,3,route]);controls.append({'pair':3,'route':route,'no_artificial_extra_stage':True})
 # A sudden full gesture must not visit the optional intermediate colour.
 r=next(x for x in results if x['mode']==2 and x['pair']==1 and x['route']==3)
 assert [(x['quarter'],x['type']) for x in r['decisions']]==[(9,14),(21,5),(33,14)]
 # Genuine reversal uses the latest point, not a queued forward interpolation.
 r=next(x for x in results if x['mode']==2 and x['pair']==1 and x['route']==4)
 assert [x['quarter'] for x in r['decisions']]==[9,10,11,12]
 # Known harmonic phrase starts remain scene-relative, not input-relative.
 assert all(s['origin'] in [0,30720,61440,92160] for r in results for s in r['snapshots'])
with zipfile.ZipFile(out/'MUSICAL_MORPHING_MIDI.zip','w',zipfile.ZIP_DEFLATED) as z:
 for mode,pair,route in [(1,1,1),(2,1,1),(2,1,0),(2,1,3),(1,2,1),(2,2,1),(2,2,0),(2,2,3),(2,3,0),(2,3,2)]:
  raw=raws[mode,pair,route];encoded=midi(raw);decoded,_=readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,ch,n,v,o) for t,k,ch,n,v,o in events(raw));z.writestr(f'{"D" if mode==1 else "M"}-P{pair}-R{route}.mid',encoded)
 z.writestr('BITTE_LESEN.txt',(here/'LISTENING.txt').read_text())
record={'provenance':json.loads((exe.parent/'provenance.json').read_text()),'contracts':json.loads((here/'CONTRACTS.json').read_text()),'settings':{'key':'D','bpm':100,'meter':'4/4','samples_per_second':48000,'bars':32,'density':1,'cc_range':[60,127],'motifs':'foreground disabled for controlled accompaniment study','role_thresholds':'existing, inertia off; raw field delivery quantized to existing changeDeadline','palette':'explicit controlled three corridors, not automatic production-field selection'},'cases':results,'controls':controls,'midi_files':10,'runtime_source_unchanged':True}
(out/'RESULTS.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print('Cases',len(results),'controls',len(controls),': chord masks, mono/root bass, no unintended gaps, 12 keys, deadlines, reversals, partitions and 10 SMF readbacks passed')
for r in results:
 if r['mode']==2 and r['route'] in [1,3]:print('P',r['pair'],'route',r['route'],'first pad/bass',r['first_pad_attack_delta_vs_no_input_q'],r['first_bass_attack_delta_vs_no_input_q'],'changes',[(x['quarter'],round(x['t'],3),x['type'],x['bass_cell']) for x in r['decisions'] if x['harmony_changed'] or x['bass_changed']][:7])
