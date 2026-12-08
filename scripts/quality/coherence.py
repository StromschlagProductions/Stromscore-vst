"""Offline source-bundle and colour preferences for the three revised vocabularies.
These are selection facts, not altered events, periods, harmonies or MIDI channels.
"""
def decorate(figures,harmonies,motifs):
 centres={}
 for h in harmonies:
  for ref in h['rhythmen']:centres.setdefault(ref,[]).append((h['x'],h['y']))
 by_m={m['id']:m for m in motifs}
 for f in figures:
  ref=f['source'][3:];n=int(ref[1:]);f['bundle']=n if ref.startswith('R')else 100+n
  points=centres.get(ref,[])
  f['x']=sum(x for x,y in points)/len(points)if points else by_m[ref]['xy'][0]if ref in by_m else .5
  # Original authoring Y remains unchanged; source functions, all events and own periods remain exact.
 return figures

def cpp(f):return 's.bundle='+str(f['bundle'])+';s.x='+str(float(f['x']))+'f;'

def relations(profile,harmonies,figures,research,transitions):
 """Use complete endpoint bundles. A shared first chord alone is not a texture plan."""
 import copy
 base=copy.deepcopy(next(f for f in transitions['families']if f['operation']=='layer_texture'))
 prefix={'howardShore':'shore','xmas':'xmas','americana':'americana'}[profile]
 transitions['applications']=[a for a in transitions['applications']if a['profile']!=profile]
 transitions['families']=[f for f in transitions['families']if not f['id'].startswith(prefix+'_')]
 byH={h['source'][3:]:h for h in harmonies};rows=[];seen=set()
 roles=['harmonyLong','harmonyShort','bassLong','bassShort','movement','impulse','effect','dialog','melody']
 def bundle(h):
  for ref in h['suggested_rhythms']:
   fs=[f for f in figures if f['source'][3:]==ref and not f.get('unrest_base')]
   if fs:return fs
  return []
 for research_relation in research:
  a,b=byH.get(research_relation['von']),byH.get(research_relation['nach']);record=dict(source=research_relation['id'],from_id=research_relation['von'],to_id=research_relation['nach'],mode='regular')
  if not a or not b:record['reason']='Endpoint is not correctly supported.';rows.append(record);continue
  pair=tuple(sorted([a['runtime_id'],b['runtime_id']]))
  if pair in seen:record['reason']='Reverse relationship uses the same bidirectional performer.';rows.append(record);continue
  ca,cb=a['template']['chords'][0],b['template']['chords'][0];fa,fb=bundle(a),bundle(b)
  if(ca['root'],ca['bass'])!=(cb['root'],cb['bass'])or not fa or not fb:record['reason']='Regular harmonic entry; no compatible complete endpoint texture.';rows.append(record);continue
  if fa[0]['bundle']==fb[0]['bundle']or not any(len(f['events'])>1 for f in fa+fb):record['reason']='No additional rhythmic development beyond the regular harmonic/voice-leading transition.';rows.append(record);continue
  family=copy.deepcopy(base);family['id']=prefix+'_coherent_'+research_relation['id'];family['reference']='Whole researched endpoint rhythm bundles '+a['source']+' / '+b['source']+'; one harmony and existing source periods. No forced intermediate chain.';family['layer_states']=[]
  for fs in [fa,fb]:
   refs=[0]*9
   for f in fs:refs[roles.index(f['part'])]=f['id']
   family['layer_states'].append(dict(group=fs[0]['bundle'],sources=refs))
  transitions['families'].append(family);transitions['applications'].append(dict(id=family['id'],profile=profile,genre='score',**{'from':a['runtime_id'],'to':b['runtime_id']},family=family['id']));seen.add(pair);record.update(mode=family['id'],reason='Complete researched endpoint bundles, not independent generic figure substitution.');rows.append(record)
 # The one whole-timeline third/open-fifth relationship in Shore is genuinely compatible.
 if profile=='howardShore':
  a,b=byH['H04'],byH['H15'];ca,cb=a['template']['chords'],b['template']['chords']
  assert all((c['root'],c['bass'],c['bars'],c.get('bar_divisor',1))==(d['root'],d['bass'],d['bars'],d.get('bar_divisor',1))for c,d in zip(ca,cb))and len(ca)==len(cb)
  f=dict(id='shore_minor_sus_colour',operation='colour_voice',meters=[[4,4]],colours=['Min','Sus2'],guide=[3,2],common=[0,7],base_selection='terminal_state',target_at=.5,coloration='explicit_with_unrest',bass_cells=[],phase='scene_phrase',entry='harmonic_context',reference='HS-H04/H15: exact complete equal root/bass/duration timelines; minor third opens to second, common root/fifth.',guide_motion='stepwise')
  transitions['families'].append(f);transitions['applications'].append(dict(id=f['id'],profile=profile,genre='score',**{'from':a['runtime_id'],'to':b['runtime_id']},family=f['id']));rows.append(dict(source='whole_timeline_H04_H15',from_id='H04',to_id='H15',mode=f['id'],reason='Whole compatible harmony, no invented intermediate chord.'))
 return rows
