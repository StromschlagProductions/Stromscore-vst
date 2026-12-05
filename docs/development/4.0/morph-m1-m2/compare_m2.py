"""M2 full-event comparisons and listening files from actual normal AUTO inputs."""
from pathlib import Path
import sys,subprocess,hashlib,json,zipfile,collections,importlib.util
old,new=map(Path,sys.argv[1:3]);here=Path(__file__).parent;out=here/'m2';out.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('listening',here.parent/'field-distribution/listening.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def run(exe,args):return subprocess.check_output([str(exe),*map(str,args)])
def stats(raw):
 es=m.events(raw);result={};total=128*28800
 for output,name in enumerate(m.roles):
  rows=[r for r in es if r[5]==output and not r[1]];ons=[r for r in rows if r[4]];active=set();start=0;intervals=[]
  for at,kind,ch,key,v,o in rows:
   if v:
    if not active:start=at
    active.add((ch,key))
   else:
    active.remove((ch,key))
    if not active:intervals.append((start,at))
  assert not active
  pauses=[];prev=0
  for a,b in intervals:
   if a>prev:pauses.append((a-prev)/28800)
   prev=b
  if prev<total:pauses.append((total-prev)/28800)
  result[name]=dict(note_ons=len(ons),sounding_quarters=round(sum(b-a for a,b in intervals)/28800,5),longest_silence_quarters=round(max(pauses,default=0),5),first_notes=[dict(q=round(at/28800,5),pitch=key,v=v) for at,k,ch,key,v,o in ons[:12]])
 result['cc_events']=sum(r[1] for r in es)
 return result
records=[]
def compare(args,category,exact=False):
 a,b=run(old,args),run(new,args)
 if exact:assert a==b,('Unexpected change',category,args)
 records.append(dict(category=category,args=args,equal=a==b,old_sha256=hashlib.sha256(a).hexdigest(),new_sha256=hashlib.sha256(b).hexdigest(),old=stats(a),new=stats(b)))
 return a,b
# Approved gestures at their originally heard Z trajectory MUST stay exact.
for key in range(12):
 for route in [0,1,2,10,11,12]:compare([1,route,-1,key,512,key%4,.6 if key%2 else 0,23,1],'accepted_gestures',True)
# Other profiles and ordinary Barry paths outside applications remain exact.
for profile in range(8):
 if profile==1:continue
 for route in [1,11,21,31,81]:compare([profile,route,0 if route!=81 else 1,2,512,0,.4,7,1],'unmodified_profiles',True)
for route in [20,21,22,81]:compare([1,route,-1,2,512,0,.4,23,1],'ordinary_Barry',True)
# Different output in these cases is intended spatial access / native unrest.
for z in [0,.3,.6,.75,.8,1]:
 for route in [1,2,11,12,31,51,61,71]:compare([1,route,z,2,512,0,0,23,0],'spatial_or_unrest_change')
# Actual identical-input event partitioning and replay, independent of sample blocks.
for z in [0,.6,1]:
 for route in [1,11,31,51,61,71,81]:
  args=[1,route,z,2,3600,0,.6,23,1];expected=run(new,args)
  for block in [64,128,256,512,1024,4096]:
   altered=args.copy();altered[4]=block;assert run(new,altered)==expected,('partition',altered)
records.append(dict(category='partition_invariance',cases=126,passed=True))
readme='''M1/M2 – gemeinsame Übergangsdaten und UNRUHE-unabhängiger XY-Zugang

A = musikalisch akzeptierte Referenz 3c1ced0, B = M2. Gleiche Engine-Eingaben.
32 Takte, 4/4, D, 100 BPM, DICHTE 100, AUTO, Follow EIN, WECHSEL nächster
Schlag, unbegrenzt ohne Aufbau. CC1/CC11 aktiv 60–127. HM/GS aus, um die
Begleitübergabe zu hören. LF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9.
Keine Instrumente vorgegeben. A und B mit identischen Patches/Pegeln hören.
Noten/CC stammen vollständig aus Generator::process(), keine erfundenen
Zwischennoten, keine erzwungenen Katalogindizes. SMF 960 PPQ; Rundung der
Samplezeit auf nächste MIDI-Tickzeit (maximal 15 Samples bei diesen Bedingungen).

01 Farbstimme bei UNRUHE 0: XY 8/3 -> 24/10, langsam.
02 Bass bei UNRUHE 0: XY 24/10 -> 35/45, langsam.
03 Eckdiagonale bei UNRUHE 0: 0/0 -> 20/20.
04 Farbstimme umkehren bei UNRUHE 0.
05 Bass schnelle Sprünge bei UNRUHE 0.
06 Farbstimme extreme UNRUHE 100: vorhandene Dissonanzgestaltung bleibt möglich.
07 unveränderter akzeptierter Weg: Farbstimme mit Z20 ->18 (A/B identisch).
08 horizontale Ecke bei UNRUHE 0: X0->35, Y0.
09 vertikale Ecke bei UNRUHE 0: X0, Y0->35.

Langsam: 8 Viertelnoten halten, bis Viertelnote 64 fahren, dann halten.
Umkehr: ab q8 in 32 Vierteln hoch, in 32 Vierteln zurück, weiter dreieckförmig.
Sprünge: q8.375 zum Ziel, q20.375 zurück, q32.375 zum Ziel. Ausführung am
nächsten regulären Schlag, keine zusätzliche Morphingwartezeit.
Nicht das ganze Feld hat neue Übergänge. Wo die zwei freigegebenen Familien
nicht passen oder anderes Material räumlich näher ist, bleibt der normale
musikalische Wechsel gültig. Mehr Anschläge oder weniger Stille sind kein
Qualitätsziel; gemeinsame Töne, nachvollziehbare Bewegung und Spielbarkeit hören.
'''
(out/'HOERANLEITUNG.txt').write_text(readme)
examples=[('01_Farbstimme_Z0',0,0),('02_Bass_Z0',10,0),('03_Eckdiagonale_Z0',30,0),('04_Farbstimme_Umkehr_Z0',1,0),('05_Bass_Spruenge_Z0',12,0),('06_Farbstimme_Z100',1,1),('07_Akzeptierter_Weg',0,-1),('08_Horizontal_Z0',50,0),('09_Vertikal_Z0',60,0)]
provenance=[]
with zipfile.ZipFile(out/'MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as dest,zipfile.ZipFile(out/'RAW.zip','w',zipfile.ZIP_DEFLATED) as archive:
 dest.writestr('BITTE_LESEN.txt',readme)
 for title,route,z in examples:
  args=[1,route,z,2,512,0,0,23,0]
  for side,exe in [('A_3c1ced0',old),('B_M2',new)]:
   raw=run(exe,args);encoded=m.midi(raw);decoded,ons=m.readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,c,n,v,o) for t,k,c,n,v,o in m.events(raw))
   name=title+'_'+side;dest.writestr(name+'.mid',encoded);archive.writestr(name+'.csv',raw)
   provenance.append(dict(file=name+'.mid',args=args,raw_sha256=hashlib.sha256(raw).hexdigest(),midi_sha256=hashlib.sha256(encoded).hexdigest(),readback_matches=True,balanced=True,note_ons=ons))
 dest.writestr('PROVENANCE.json',json.dumps(provenance,indent=2)+'\n')
# Causal difference: compare same clock, same Z and seed against no input.
causal=[]
for route in [0,10,30,50,60]:
 moving=run(new,[1,route,0,2,512,0,0,23,0]);still=run(new,[1,(route//10)*10+3,0,2,512,0,0,23,0]);changes={}
 for o,name in enumerate(m.roles):
  a=[r for r in m.events(moving) if r[5]==o];b=[r for r in m.events(still) if r[5]==o]
  i=0
  while i<min(len(a),len(b)) and a[i]==b[i]:i+=1
  times=[rows[i][0] for rows in [a,b] if i<len(rows)];changes[name]=None if not times else min(times)/28800
 causal.append(dict(route=route,first_changed_quarter_by_role=changes,moving=stats(moving),no_input=stats(still)))
(out/'REFERENCE_COMPARISON.json').write_text(json.dumps(dict(reference='3c1ced0',records=records,causal_same_clock_and_seed=causal,midi_files=provenance),indent=2)+'\n')
print('M2:',len(records)-1,'full event comparisons; 126 exact partition controls; 18 actual-output MIDI files with readback/physical ledger; causal pairs.')
print('Exact reference cases:',sum(r.get('equal',False) for r in records),'/',len(records)-1)
print('Causal first differing quarter:',[(x['route'],x['first_changed_quarter_by_role']) for x in causal])
