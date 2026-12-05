"""Verify isolation, determinism and actual event-stream MIDI delivery."""
from pathlib import Path
import sys,subprocess,json,zipfile,hashlib,csv,io,statistics
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here.parent/'field-distribution'))
from listening import midi,readback,events
exe,reference=sys.argv[1:3];out=here/'results'
def run(v,style=1,sc=3,seed=7,x=0,y=0,z=0,bars=32,block=7200):return [str(exe),'render',str(style),str(seed),str(sc),'0',str(z),str(bars),str(v),str(x),str(y),str(block),'16','1']
checks={}
for style in range(8):
 c=run(0,style);a=subprocess.check_output(c);c[0]=reference;b=subprocess.check_output(c);assert a==b
checks['unmodified_source_vs_offline_reference']={'exact_matches':8,'total':8}
for style in [0,2,3,4,5,6,7]:
 for v in [9,11]:assert subprocess.check_output(run(0,style))==subprocess.check_output(run(v,style))
checks['other_profiles_full_note_cc_and_state_equality']={'passed':14,'total':14}
for v in [0,6,7,8,9,10,11]:
 c=run(v);a=subprocess.check_output(c);assert a==subprocess.check_output(c)
 c=run(v,block=512);b=subprocess.check_output(c);ea,eb=events(a),events(b);assert len(ea)==len(eb)
 assert all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(ea,eb))
checks['repeat_and_512_vs_7200_samples']={'variants':[0,6,7,8,9,10,11],'note_cc_equality':'passed','maximum_timing_tolerance_samples':1}
checks['stationary_proposals_same_without_movement']=subprocess.check_output(run(9,sc=0,x=.1,y=.1,bars=128))==subprocess.check_output(run(11,sc=0,x=.1,y=.1,bars=128))
assert checks['stationary_proposals_same_without_movement']
checks['barry_outer_static_equality']={}
for z in [0,.5,1]:checks['barry_outer_static_equality'][str(z)]=subprocess.check_output(run(0,sc=0,x=.85,y=.85,z=z))==subprocess.check_output(run(9,sc=0,x=.85,y=.85,z=z))
# Export only original archived streams; reparse every event, not just counts.
from importlib.util import spec_from_file_location,module_from_spec
spec=spec_from_file_location('study_run',here/'run.py')
# Keep filename contract explicit rather than execute the batch runner.
def key(v,seed,sc,z,x,y,bars,grid=0,style=1,block=7200):return f'v{v}-seed{seed}-sc{sc}-z{z:g}-x{x:g}-y{y:g}-bars{bars}-grid{grid}-style{style}-block{block}.csv'
provenance=[]
requests=[('01_Diagonale_Seed0',3,0,0,0,0,64,0,9),('02_Diagonale_Seed23',3,23,0,0,0,64,0,9),('03_Y_Fahrt_Seed7',2,7,0,0,0,64,0,9),('04_Stand_10_10_Seed23',0,23,0,.1,.1,128,0,9),('05_Kreis_Daten_gegen_Retention',4,0,0,0,0,64,9,7),('06_Kleiner_Sprung_15_15',14,7,0,.15,.15,32,0,9),('07_Daten_gegen_nur_stationaere_Retention',3,23,0,0,0,64,9,11)]
archives={0:'RAW.zip',6:'RAW-balanced.zip',7:'RAW-balanced.zip',8:'RAW-balanced.zip',1:'RAW.zip',2:'RAW.zip',3:'RAW.zip',4:'RAW.zip',5:'RAW.zip',9:'RAW-weighted.zip',10:'RAW-pool.zip',11:'RAW-stationary.zip'}
with zipfile.ZipFile(out/'MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as dest:
 for title,sc,seed,z,x,y,bars,left,right in requests:
  for side,v in [('A',left),('B',right)]:
   entry=key(v,seed,sc,z,x,y,bars)
   with zipfile.ZipFile(out/archives[v]) as a:raw=a.read(entry)
   encoded=midi(raw);decoded,ons=readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,c,n,vel,o) for t,k,c,n,vel,o in events(raw))
   name=title+'_'+side+'.mid';dest.writestr(name,encoded);provenance.append({'file':name,'variant':v,'archive':archives[v],'entry':entry,'midi_sha256':hashlib.sha256(encoded).hexdigest(),'raw_sha256':hashlib.sha256(raw).hexdigest(),'note_ons':ons,'readback_exact':True,'ledger_balanced':True})
 dest.writestr('PROVENIENZ.json',json.dumps(provenance,ensure_ascii=False,indent=2))
readme='''STROMSCORE – John Barry, unterer Feldbereich: kontrollierte A/B-Vergleiche
5.12.2026, Referenz 33f387c / Dokumentation 4505009.
Keine Änderung des installierten Plugins und kein neuer Plugin-Build.

Alle Beispiele: tatsächlicher Generator, D, 4/4, 100 BPM, DICHTE 100%,
UNRUHE 0%, nächster Schlag, Auto/Follow, alle Stimmen und Motive EIN,
ohne Aufbau, Szenenlimit oder Harmonie halten. CC1/CC11-Bereiche 60–127.
Neun Spuren LF/KF/LB/KB/AR/TU/ST/GS/HM auf Kanälen 1–9. ST bleibt fest.
Gleiche externen Patches und Pegel je Paar verwenden. MIDI enthält auch CC.
Es wurden keine Noten erfunden oder nachträglich komponiert.

01/02: 64 Takte, erst 2 Takte Ursprung halten, dann bis Takt 33 langsam
0/0 → 35/35 fahren, danach halten. Zwei unterschiedliche Seeds.
03: derselbe Ablauf nur vertikal X=0, Y=0 →35%.
04: 128 Takte statisch X/Y=10/10%, Entwicklung ohne Feldbewegung.
06: 32 Takte; nach 2 Takten ein Sprung von 0/0 auf 15/15%.
In 01–04 und 06 ist A der unveränderte aktuelle Produktionspfad,
B die bevorzugte Datenvariante 9 (6 lokale Anker und 4 geänderte Präferenzen;
keine geänderten Akkorde, Dauern, Aktivitätsschwellen oder Retention).

07: Datenvariante 9 gegen Variante 11: nur bei gerade stationärem Einzelklang\n    lokale Bewegungs-Retention .8; Mehrakkordverläufe unverändert .5.\n05: 64 Takte Kreisfahrt 2/2 →35/2 →35/35 →2/35 →2/2,
je Seite 4 Takte nach 2 Takten Vorlauf. A=Datenvariante 9;
B=Ankervariante 7 mit zusätzlicher lokaler Bewegungs-Retention .8.
Dieses Paar zeigt den kritischen Gegenversuch: mehr Wechsel ist kein
Qualitätsziel; auf Fragmentierung, vollständige Verläufe und Pausen achten.

Die Anker sind redaktionelle Versuchswerte, keine wissenschaftlichen Messwerte.
Die Vorlagen selbst, ihre IDs, Akkorde, Dauern und Rhythmusquellen bleiben erhalten.
Bitte besonders auf erkennbare Akkordentwicklungen und die Spielbarkeit kleiner
Bewegungen hören. Eine neue Wendungs-ID ist noch kein hörbarer Akkordwechsel.
Die Datenvariante ist ein Vorschlag zur Hörbeurteilung, noch keine Produktfreigabe.
'''
(out/'MIDI_AB.txt').write_text(readme)
# Add listening guide after stream validation.
with zipfile.ZipFile(out/'MIDI_AB.zip','a',zipfile.ZIP_DEFLATED) as dest:dest.writestr('BITTE_LESEN.txt',readme)
(out/'MIDI_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
checks['midi']={'files':len(provenance),'all_events_read_back':True,'all_ledgers_balanced':True,'ppq':960,'maximum_quantization_samples':15}
checks['source_tree']=subprocess.check_output(['git','rev-parse','HEAD:Source'],text=True).strip();checks['data_tree']=subprocess.check_output(['git','rev-parse','HEAD:data'],text=True).strip()
assert subprocess.run(['git','diff','--quiet','HEAD','--','Source','data','Tests','CMakeLists.txt','.github']).returncode==0
# Confirm the offline data candidate is a real supported data-pipeline change.
base=list(csv.DictReader(io.StringIO(subprocess.check_output([exe,'catalog','0'],text=True))));candidate=list(csv.DictReader(io.StringIO(subprocess.check_output([exe,'catalog','9'],text=True))))
for a,b in zip(base,candidate):
 for k in a:
  if a['style']=='1' and k in ['x','y','z','preference']:continue
  assert a[k]==b[k],(k,a['id'])
checks['catalogue_content_recipe_id_duration_coloration_unchanged']={'rows':len(base),'passed':True}
for sc in [0,2,3]:
 a=run(0,sc=sc,x=.1,y=.1);a[0]=sys.argv[3];b=run(9,sc=sc,x=.1,y=.1);assert subprocess.check_output(a)==subprocess.check_output(b)
checks['validated_immutable_candidate_matches_experiment']={'passed':3,'total':3}
# Rerender archived representative cases with the final diagnostic executable.
for v,archive in archives.items():
 entry=key(v,7,3,0,0,0,64)
 with zipfile.ZipFile(out/archive) as a:expected=a.read(entry)
 assert expected==subprocess.check_output(run(v,seed=7,sc=3,bars=64)),v
checks['archived_cases_match_final_probe']={'passed':len(archives),'total':len(archives)}
checks['final_probe_sha256']=hashlib.sha256(Path(exe).read_bytes()).hexdigest()
(out/'VERIFICATION.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2))
