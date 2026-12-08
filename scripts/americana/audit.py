#!/usr/bin/env python3
"""Independent original-data and direct SMF audit; supplied generators are not executed."""
from pathlib import Path
import sys,json,collections,hashlib,csv,math,importlib.util,subprocess
ROOT=Path(__file__).resolve().parents[2];DIR=ROOT/'docs/research/americana';DATA=DIR/'canonical/daten'
spec=importlib.util.spec_from_file_location('americana_smf_decoder',ROOT/'scripts/shore/audit.py');decoder=importlib.util.module_from_spec(spec);spec.loader.exec_module(decoder)
IV=dict(decoder.IV,**{'69':[0,2,4,7,9],'maj9':[0,2,4,7,11],'9':[0,2,4,7,10],'7b9':[0,1,4,7,10],'m9':[0,2,3,7,10],'maj7#5':[0,4,8,11],'7#5':[0,4,8,10],'maj7#11':[0,4,6,7,11],'add#11':[0,4,6,7],'9sus4':[0,2,5,7,10],'sus24':[0,2,5,7],'m11':[0,3,5,7,10],'m69':[0,2,3,7,9],'maj7sus2':[0,2,7,11],'add4':[0,4,5,7],'Q3':[0,5,10],'Q4':[0,3,5,10]})
def read(name):return json.loads((DATA/(name+'.json')).read_text(encoding='utf-8'))
def chord(code):
 if code.startswith('POLY['):
  end=code.index(']');a,b=code[5:end].split('+');pa,ba=chord(a);pb,_=chord(b);return pa|pb,int(code[end+2:])if code[end+1:].startswith('/')else ba
 main,*slash=code.split('/');r,q=main.split(':');r=int(r);return {(r+i)%12 for i in IV[q]},int(slash[0])if slash else r

def audit():
 H=read('harmonische_modelle')['modelle'];R=read('rhythmische_modelle')['modelle'];M=read('motive')['motive'];MF=read('morphing');records=[];errors=[]
 registry=json.loads(subprocess.check_output(['git','show','3b52c76:data/harmony/chord_types.json'],cwd=ROOT,text=True))['types'];sets={tuple(sorted({i%12 for i in t['intervals']})):t['id']for t in registry}
 def row(id,category,status,reason,**kw):records.append(dict(id='AM-'+id,category=category,status=status,reason=reason,**kw))
 for h in H:
  why=[];at=0;slots=[]
  for c in h['akkorde']:
   assert c['start_viertel']==at and c['dauer_viertel']>0;at+=c['dauer_viertel'];pcs,bass=chord(c['code'])
   assert pcs==set(c['tonklassen'])=={n%12 for n in c['voicing_ober']};assert bass==c['bass_tonklasse']==c['voicing_bass']%12;assert c['voicing_bass']<min(c['voicing_ober'])
   relative=tuple(sorted((p-c['grundton'])%12 for p in pcs));slots.append(sets.get(relative))
   if relative not in sets:why.append('Missing exact chord definition '+str(relative))
   if c['dauer_viertel']%4:why.append('Requires exact fractional-bar duration in the common validated harmony path')
   assert len(c['voicing_ober'])<=6
  assert at==h['periode_takte']*4
  if len(slots)>8:why.append('More than eight slots: data-derived catalog supports them; bounded common layer-bass consumer adjustment required')
  row(h['id'],'harmony','bounded_extension'if why else'direct_projection','; '.join(dict.fromkeys(why))or'Exact existing chord definitions, bass and authored voice geometry; no duration or pitch replacement.',xy=[h['x'],h['y']],period_quarters=at,slots=len(slots),types=slots,source_priority=h['prioritaet_erststand'])
  if h['zwillinge']:
   for name,variant in h['zwillinge'].items():
    needs=[];assert len(variant)==len(h['akkorde'])
    for i,(c,v)in enumerate(zip(h['akkorde'],variant)):
     assert v['basis']==c['code']and v['voicing_bass']==c['voicing_bass'];assert set(v['tonklassen'])=={n%12 for n in v['voicing_ober']};assert len(v['voicing_ober'])==len(c['voicing_ober'])
     assert v['bewegung']==[b-a for a,b in zip(c['voicing_ober'],v['voicing_ober'])];assert all(abs(n)<=1 for n in v['bewegung'])
     assert set(v['gemeinsame_tonklassen'])==set(c['tonklassen'])&set(v['tonklassen'])
     rel=tuple(sorted((p-c['grundton'])%12 for p in v['tonklassen']))
     if rel not in sets:needs.append(rel)
    row(h['id']+'-'+name,'unrest_twin','bounded_extension','Prepared same-root/bass/time harmonic colour frames, with exact source voices; no two-composition overlay. Missing tone sets must be registered exactly.',new_pitch_sets=sorted(set(needs)),source=h['id'])
 funcs={'B','B+12','B-12','B+24','Q','T','T+12','A*','V','V-','A1','A2','A3','A4','A5','A6'}
 for r in R:
  parts=[];periods={}
  for role,notes in r['spuren'].items():
   per=r['spur_perioden'].get(role,r['periode_schritte']);assert (3840%r['raster_pro_takt'])==0;unit=3840//r['raster_pro_takt'];periods[role]=per*unit
   for n in notes:assert 0<=n['einsatz']<per and n['dauer']>0 and n['einsatz']+n['dauer']<=per and 1<=n['velocity']<=127
   unknown=sorted({n['tonfunktion']for n in notes if n['tonfunktion']not in funcs})
   if role=='Drums':status='manual_source_pattern';reason='Use selected existing user lane/note, never research generator GM notes. Exact per-step dynamics need bounded shared pattern data. Periods over 32 sixteenths or ternary grid are deferred.'
   elif role=='Stich':status='deferred';reason='Fixed trigger remains fixed; tonal source function cannot silently replace user trigger choice.'
   elif role=='Gegenstimme':status='deferred';reason='Independent authored dialog layer requires explicit coordination with the common motif foreground; no double ownership.'
   elif unknown:status='deferred';reason='Requires source-time resolution semantics for '+','.join(unknown)+'; no arbitrary chord-tone replacement.'
   else:status='direct_projection';reason='Complete event lane fits Tick-based shared layer performer, including independent or ternary period.'
   parts.append(dict(role=role,status=status,reason=reason,events=len(notes),unknown_functions=unknown))
  row(r['id'],'rhythm','lane_specific','Complete lanes classified separately; no silently removed attacks.',period_ticks=periods,lanes=parts)
 for m in M:
  why=[];nonchord=[];unit=3840//m['raster_pro_takt'];last=0
  for i,n in enumerate(m['noten']):
   assert last<=n['einsatz']<n['einsatz']+n['dauer']<=m['laenge_schritte'];last=n['einsatz']+n['dauer']
   assert n['offset']%12 in m['skala_tonklassen']
   for c in m['stuetzakkorde']:
    if n['einsatz']<c['einsatz']+c['dauer']and last>c['einsatz']:
     pcs,_=chord(c['akkord']);assert pcs==set(c['tonklassen'])
     if n['offset']%12 not in pcs:nonchord.append(dict(note=i+1,chord=c['akkord'],pitch=n['offset'],from_tick=max(n['einsatz'],c['einsatz'])*unit,to_tick=min(last,c['einsatz']+c['dauer'])*unit))
  if len(m['noten'])>8:why.append('Exceeds eight-note common motif memory; complete form deferred, never truncated')
  if m['raster_pro_takt']!=16:why.append('Explicit source-unit Tick needed at authored entry; no conversion to straight sixteenths')
  if m['rolle']not in ('Hauptmelodie','Gegenstimme'):why.append('Native '+m['rolle']+' role: use complete layer cell only with actual harmonic legality, not reassignment to lead')
  row(m['id'],'motif','bounded_projection'if not why else'specific_requirements','; '.join(why)or'Complete source form fits common motif core with per-note temporal source contexts.',notes=len(m['noten']),role=m['rolle'],unit_ticks=unit,span_ticks=unit*m['laenge_schritte'],nonchord_segments=nonchord,xy=m['xy'])
  for name,e in m['endungen'].items():
   assert 'noten'in e and 'ab'in e
   for c in e['stuetze']:assert chord(c['akkord'])[0]==set(c['tonklassen'])
   row(m['id']+'-'+name,'motif_ending','deferred','Ending data retained separately; source-defined ending selection is not inferred from generic variation names.',notes=sum(n['einsatz']<e['ab'] for n in m['noten'])+len(e['noten']))
 byid={h['id']:h for h in H}
 for f in MF['familien']:
  assert f['von']in byid and f['nach']in byid
  for s in f['zustaende']:
   pcs,b=chord(s['code']);assert pcs==set(s['tonklassen'])=={p%12 for p in s['ober']};assert b==s['bass']%12
  for a,b,step in zip(f['zustaende'],f['zustaende'][1:],f['schritte']):
   assert set(step['gehaltene_toene'])<=set(a['ober'])&set(b['ober'])
   for u,v,delta in step['bewegte_stimmen']:assert u in a['ober']and v in b['ober']and delta==v-u
  a,b=byid[f['von']],byid[f['nach']];same=[(c['grundton'],c['bass_tonklasse'],c['dauer_viertel'])for c in a['akkorde']]==[(c['grundton'],c['bass_tonklasse'],c['dauer_viertel'])for c in b['akkorde']]
  row(f['id'],'morph','regular_or_texture'if not same else'colour_candidate','Endpoints/pivots inspected. Source and target have different full timelines; do not pretend illustrative pivot chain is a whole-template colour morph. Reuse regular actual voice-leading and suitable texture families.'if not same else'Whole timeline compatible; exact colour-family eligibility still required.',source=f['von'],target=f['nach'],pivot_source=f['start_akkord'],pivot_target=f['ziel_akkord'],states=len(f['zustaende']))
 for cat,key in [('intensity_chain','intensitaetsleitern'),('rhythm_chain','rhythmus_morphs')]:
  for x in MF[key]:row(x['id'],cat,'metadata','Musical relationships, no mandatory time progression.',source_data=x)
 for x in read('motive')['operatoren']:row(x['id'],'motif_operator','shared_or_deferred','Existing transformations may overlap; exact source-defined procedure is not claimed without its own contract.',source_data=x)
 for x in read('unruhe')['operatoren']:row(x['id'],'unrest_operator','existing_exact'if x['id']=='AU14'else'prepared_or_deferred','Existing RISS retained (67–105); no source recommendation changes its tones or timing.'if x['id']=='AU14'else'Prepared twins for applicable harmonic operators; other exact tonal/role procedures need separate source qualification, not blanket permission.',source_data=x)
 for i,x in enumerate(read('unruhe')['rhythmische_zwillinge']):row('RT'+str(i+1),'rhythmic_twin','bounded_projection','Prepared whole event lanes; exact phase-preserving source selection required; no attack interpolation.',source_data=x)
 for x in read('unruhe')['bedrohte_varianten']:row(x['id'],'threatened_study','reference','Combined study, not a mandatory additional scene or arbitrary foreign-tone license.',source_data=x)
 for id,x in read('texturprofile').items():row(id,'texture','metadata_preference','No hard density quotas, roles or instruments are mandated.',source_data=x)
 for group,scenes in read('szenen').items():
  for i,x in enumerate(scenes):row(group+'-'+str(i+1).zfill(2),'scene','listening_reference','Complete illustrative research combination; actual engine listening files remain separate. No mandatory scene macro.',source_data=x)
 decoder.DIR=DIR;midi=[];overlaps=0
 for p in sorted((DIR/'canonical/midi').rglob('*.mid')):
  r=decoder.smf(p);active=collections.defaultdict(list);count=0
  for a,b,ch,n,v in sorted(r['notes']):
   if any(end>a for end in active[ch,n]):count+=1
   active[ch,n].append(b)
  r['overlapping_same_channel_pitch_attacks']=count;overlaps+=count;r.pop('notes');midi.append(r)
 assert len(midi)==275
 # Original harmonic CSV is compared field-for-field, not accepted on file count.
 csvrows=list(csv.DictReader((DATA/'harmonische_akkorde.csv').open(encoding='utf-8-sig'),delimiter=';'));expected=[dict(modell=h['id'],**c)for h in H for c in h['akkorde']];assert len(csvrows)==len(expected)
 for actual,source in zip(csvrows,expected):
  for k,v in actual.items():
   wanted=source[k];assert v==(','.join(map(str,wanted))if isinstance(wanted,list)else str(wanted)),(k,v,wanted)
 result=dict(reference='3b52c76165be1c4b71b2857dfca6a2782858af97',method='Independent explicit chord theory, full original JSON/CSV inspection and direct SMF decoding. Supplied modules not imported/executed.',counts=dict(collections.Counter(r['category']for r in records)),records=records,midi=midi,overlapping_source_attacks=overlaps,limitations=['No original-score similarity corpus; source citations not independently reopened.','Canonical examples are illustrative, not runtime MIDI contracts.','Source region/Gaussian coverage is not engine selection coverage.'])
 (DIR/'TECHNICAL_INVENTORY.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(result['counts']);print('SMF',len(midi),'NoteOns',sum(m['note_ons']for m in midi),'same-note overlaps',overlaps)
if __name__=='__main__':audit()
