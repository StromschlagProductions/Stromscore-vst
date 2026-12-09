"""Preserve case-level classification and actual MIDI listening evidence (analysis only)."""
from pathlib import Path
import json,gzip,csv,hashlib,collections,sys,zipfile
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());O=R/'docs/research/base-orchestra-preservation'
sys.path.insert(0,'/workspace/work/refinement-python');import mido
N=['Neutral','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Dark Synth','Jerry Goldsmith','80s Pop-Rock','Howard Shore','X-MAS','CUSTOM','Cinematic Americana']
a=json.loads((O/'ANALYSIS.json').read_text());cases={c['id']:c for n in ['CASES.json','SUPPLEMENTAL_CASES.json','SPECIAL_CASES.json']for c in json.loads((O/n).read_text())}
def read(f):return [tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(gzip.open(f/'events.csv.gz','rt'))]
def states(f):return [json.loads(l)for l in gzip.open(f/'states.jsonl.gz','rt')]
def ledger(rows):
 h={};errors=[];zero=[]
 for at,s,n,v in rows:
  key=s%16+1,n;kind=s&240
  if kind==144 and v:
   if key in h:errors.append(['duplicate',at,*key])
   h[key]=at
  elif kind in [128,144]:
   if key not in h:errors.append(['orphan',at,*key]);continue
   begin=h.pop(key)
   if begin==at:zero.append([at,*key])
 errors.extend(['dangling',*k]for k in h);return dict(errors=errors,zero_gates=zero)
classified=[]
for r in a:
 fam=[];categories=[];notes=[]
 if not r['equal']:
  categories=[1]
  if r['note_multiset_equal']:fam.append('A03-GLEICHZEITIGE-REIHENFOLGE');notes.append('Alle Noten-/Zeit-/Velocity-Ereignisse und CC gleich; nur Reihenfolge verschiedener physischer Tasten beim selben Sample.')
  else:
   channels=set(r['changed_note_channels'])
   if channels&{1,2}:fam.append('A01-A02-RISS-FLAECHENANSPRUECHE');notes.append('RISS getrennt von normalen Flächenansprüchen und Akkordgedächtnis; umfasst reguläre Folgevoicings/CC. CUSTOM-Unruhe kann RISS bereits unter 80 % autorisieren.')
   if channels&{5,8,9}:fam.append('A03-VORDERGRUND-QUELLGATES');notes.append('Vorbereitung gültiger Vordergrundpläne und eigenständige Sequenz-/Ereignisverbraucher vor Ersatzanschlägen; zulässige Folgegates/CC ausgewiesen.')
   if r['id']=='unavailable-s6-z0-p9':
    categories=[1,4];fam=[x for x in fam if x!='A01-A02-RISS-FLAECHENANSPRUECHE']+['U01-GOLDSMITH-LF'];notes.append('GS-Anpassung gehört zum A03-Pfad. LF bei q76: geplante Quelle 91190 → 90075, Velocity 88 → 81, neue 256-Sample-Zwischenartikulation. Keine RISS-Erklärung bei Z0; musikalische Notwendigkeit der LF-Folge nicht nachgewiesen. Kategorie 4 für diesen Teil, keine vorschnelle Einstufung als erlaubte Korrektur.')
  notes.append('97f5f0f wurde für diesen Unterschied neu gerendert und entspricht vollständig 600748d; Unterschied entsteht erst in Refinement I. Zeitliche Zuordnung allein ist kein musikalischer Freibrief.')
 classified.append(dict(id=r['id'],style=r['style'],profile=N[r['style']],categories=categories,families=fam,explanation=notes,equal=r['equal'],harmony_equal=r['harmony_equal'],physical_keys_equal=r['physical_key_sequences_equal'],planned_source_changes=r['id']=='unavailable-s6-z0-p9',raw_before=f'measurements/600748d/{r["id"]}',raw_after=f'measurements/056b185/{r["id"]}',details=None if r['equal']else f'measurements/056b185/{r["id"]}/differences.json.gz'))
(O/'CLASSIFICATION.json').write_text(json.dumps(classified,ensure_ascii=False,indent=2)+'\n')
with(O/'PROFILE_COMPARISON.csv').open('w')as f:
 w=csv.writer(f);w.writerow(['profile_id','profile','cases','full_midi_cc_equal','notes_time_pitch_velocity_equal','harmony_equal','before_zero_gates','after_zero_gates'])
 for s,n in enumerate(N):
  rows=[r for r in a if r['style']==s];w.writerow([s,n,len(rows),sum(r['equal']for r in rows),sum(r['note_multiset_equal']for r in rows),sum(r['harmony_equal']for r in rows),sum(len(r['before_zeros'])for r in rows),sum(len(r['after_zeros'])for r in rows)])
(O/'REMAINING_ZERO_GATES.json').write_text(json.dumps([dict(id=r['id'],profile=N[r['style']],events=r['after_zeros'],already_present_in_4x=all(tuple(x)in set(map(tuple,r['before_zeros']))for x in r['after_zeros']))for r in a if r['after_zeros']],ensure_ascii=False,indent=2)+'\n')
# Actual exported SMFs, separately from the live path (which starts at different XYZ).
def midi_rows(file):
 t=0;out=[]
 for e in mido.merge_tracks(mido.MidiFile(file).tracks):
  t+=e.time
  if not e.is_meta:out.append((t,tuple(e.bytes())))
 return out
ex=[]
for c in cases.values():
 if not c.get('export'):continue
 id=c['id'];f=O/'measurements/600748d'/id/'export.mid';g=O/'measurements/056b185'/id/'export.mid';x=midi_rows(f);y=midi_rows(g)
 ex.append(dict(id=id,profile=N[c['style']],bytes_equal=f.read_bytes()==g.read_bytes(),midi_events_equal=x==y,notes_equal=[e for e in x if e[1][0]&240 in [128,144]]==[e for e in y if e[1][0]&240 in [128,144]],before_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),after_sha256=hashlib.sha256(g.read_bytes()).hexdigest()))
(O/'EXPORT_COMPARISON.json').write_text(json.dumps(ex,ensure_ascii=False,indent=2)+'\n')
# Complete independent dynamic-factor recordings and per-physical-key ledger.
nd=json.loads((O/'native-dynamic/RESULTS.json').read_text());factors=[]
for ref in ['600748d','97f5f0f','056b185']:
 for s in range(12):
  base=O/'native-dynamic'/ref/f'dynamic-s{s}-m0';bs=states(base);b=read(base)
  for m in range(4):
   folder=O/'native-dynamic'/ref/f'dynamic-s{s}-m{m}';r=read(folder);st=states(folder)
   factors.append(dict(source=ref,style=s,profile=N[s],mode=m,equal_to_fixed=r==b,harmony_equal_to_fixed=[v['harmony']for v in st]==[v['harmony']for v in bs],**ledger(r)))
(O/'NATIVE_FACTOR_ANALYSIS.json').write_text(json.dumps(factors,ensure_ascii=False,indent=2)+'\n')
# MIDI hearing aids: raw CSV remains the sample-accurate proof. 960 PPQ quantizes to <=half a tick.
L=O/'listening';L.mkdir(exist_ok=True)
def write_midi(folder,dest,sr=48000,bpm=100,title=''):
 rows=read(folder);m=mido.MidiFile(type=0,ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('track_name',name=title));t.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)));t.append(mido.MetaMessage('time_signature',numerator=4,denominator=4));prev=0
 for at,s,n,v in rows:
  tick=round(at/sr*bpm/60*960);e=mido.Message.from_bytes([s,n,v]);e.time=tick-prev;t.append(e);prev=tick
 t.append(mido.MetaMessage('end_of_track',time=0));m.save(dest)
pairs=[('01_Williams_Ruhig','reference-s3-p2-z0-seed23-b32-j0'),('02_Barry_RISS_und_Uebergaenge','reference-s1-p8-z1-seed23-b64-j0'),('03_Neutral_RISS','reference-s0-p3-z1-seed23-b32-j0'),('04_DarkSynth_Quellgate','reference-s5-p5-z0-seed23-b64-j0'),('05_CUSTOM_Langflaeche','reference-s10-p0-z0.5-seed23-b32-j0'),('07_Goldsmith_Klaerungsfall','unavailable-s6-z0-p9')]
listing=[]
for title,id in pairs:
 for label,ref in [('A_600748d','600748d'),('B_056b185','056b185')]:write_midi(O/'measurements'/ref/id,L/f'{title}_{label}.mid',title=f'{title} {label}')
 listing.append(dict(name=title,input=id,config=cases[id],sources=['600748d','056b185']))
for mode,label in [(0,'A_Ausgeschaltet_unveraendert'),(2,'B_Ausgeschaltet_Artikulationen_geaendert')]:write_midi(O/'native-dynamic/056b185'/f'dynamic-s2-m{mode}',L/f'06_Herrmann_Inaktive_Artikulationen_{label}.mid',title=label)
listing.append(dict(name='06_Herrmann_Inaktive_Artikulationen',input='native-dynamic/dynamic-s2-m0 vs m2',sources=['056b185','056b185'],condition='Palette immer AUS; nur Artikulationseinstellungen nicht verfügbarer Blechgruppen ändern sich.'))
(L/'INDEX.json').write_text(json.dumps(listing,ensure_ascii=False,indent=2)+'\n')
# One compact machine-readable verdict without hiding uncertain or pre-existing cases.
summary=dict(baseline='600748d',current='056b185',pre_refinement='97f5f0f',cases=len(a),full_midi_cc_equal=sum(r['equal']for r in a),same_note_time_pitch_velocity=sum(r['note_multiset_equal']for r in a),harmony_equal=sum(r['harmony_equal']for r in a),heard_and_planned_sources_equal=sum(r['base_sources_equal']for r in a),planned_sources_equal=len(a)-1,before_zero_gates=sum(len(r['before_zeros'])for r in a),after_zero_gates=sum(len(r['after_zeros'])for r in a),new_zero_gates=0,category1_cases=sum(1 in r['categories']for r in classified),category4_partial_cases=['unavailable-s6-z0-p9'],native_dynamic_recordings=len(factors),category2_profiles=[N[s]for s in sorted({r['style']for r in nd if r['source']=='056b185'and not r['equal']})],native_dynamic_ledger_errors=sum(len(r['errors'])for r in factors),native_harmony_changed=sum(not r['harmony_equal_to_fixed']for r in factors),export_cases=len(ex),export_full_midi_cc_equal=sum(r['midi_events_equal']for r in ex),runtime_changes=False,unconditional_preservation_confirmed=False)
(O/'SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(json.dumps(summary,ensure_ascii=False,indent=2));print('export',collections.Counter((r['bytes_equal'],r['midi_events_equal'],r['notes_equal'])for r in ex))
