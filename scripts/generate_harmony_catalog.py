#!/usr/bin/env python3
"""Validate editable harmony sources offline; emit immutable C++17 catalog views."""
import argparse, collections, hashlib, json, math, pathlib, re, struct, sys
from fractions import Fraction
ROOT=pathlib.Path(__file__).resolve().parents[1]
FILES=('chord_types.json','catalog.json','arrangements.json','profiles.json','notes.json')
ENGINE_TYPES='Maj Min Maj7 Min7 Dom7 MinMaj7 MinMaj9 Dim7 HalfDim Sus4 Quartal Add9 Min9 Aug Min6 Dom7b9 Sus2 Fifth'.split()
ARP='ArpAuto ArpUp ArpDown ArpCircle ArpCell ArpRiff ArpGlitter ArpLeaps ArpCascade ArpOctatonic ArpQuartal ArpSid'.split()
BASS='BassAuto BassHeld BassHalf BassQuarter BassEighth BassPulse BassFunk BassPendulum BassWalking BassAlternating BassHeartbeat BassArpeggio BassPedal BassHiNrg BassGallop'.split()
PAD='PadAuto PadHeld PadStabs PadPulse PadStaccato PadGated'.split()
ENGINE_VOCABULARY_SIGNATURE='b9358ee8884a096c609ef792ca9ad2cc065650a3ec805c2aa6c13dcf38c67c68' # existing engine contract, not a second chord dictionary
MODES={'automatic':None,'ionian':{0,2,4,5,7,9,11},'mixolydian':{0,2,4,5,7,9,10},'dorian':{0,2,3,5,7,9,10},'aeolian':{0,2,3,5,7,8,10},'octatonic':{0,1,3,4,6,7,9,10}}
KEYWORDS=set('alignas alignof and asm auto bool break case catch char char16_t char32_t class const const_cast constexpr continue decltype default delete do double dynamic_cast else enum explicit export extern false float for friend goto if inline int long mutable namespace new noexcept not nullptr operator or private protected public register reinterpret_cast return short signed sizeof static static_assert static_cast struct switch template this thread_local throw true try typedef typeid typename union unsigned using virtual void volatile wchar_t while xor xor_eq and_eq bitand bitor compl not_eq or_eq template'.split())
class ValidationError(ValueError):pass
def require(ok,path,message):
 if not ok:raise ValidationError(path+': '+message)
def obj(v,keys,path):require(type(v)is dict,path,'object required');require(set(v)==set(keys),path,'missing/unknown fields: '+str(set(v)^set(keys)))
def integer(v,lo,hi,path):require(type(v)is int and lo<=v<=hi,path,f'integer {lo}..{hi} required')
def text(v,path,empty=False):require(type(v)is str and (empty or bool(v.strip())) and '\0' not in v,path,'nonempty text without NUL required')
def identifier(v,path):text(v,path);require(bool(re.fullmatch('[A-Za-z_][A-Za-z0-9_]*',v)) and v not in KEYWORDS and not v.startswith('__') and not re.match('_[A-Z]',v),path,'nonreserved C++ identifier required')
def sequence(v,path):require(type(v)is list,path,'array required')
def number(v,path):require(type(v)in(int,float) and math.isfinite(v),path,'finite number required')
def load(directory):
 def pairs(xs):
  result={}
  for k,v in xs:require(k not in result,k,'duplicate JSON key');result[k]=v
  return result
 result={}
 for f in FILES:
  try:result[f]=json.loads((directory/f).read_text(encoding='utf-8'),object_pairs_hook=pairs)
  except (OSError,json.JSONDecodeError) as e:raise ValidationError(f+': '+str(e)) from e
 return result

def _validate(data):
 for f in FILES:require(f in data,f,'source missing');require(type(data[f].get('schema_version'))is int and data[f].get('schema_version')==1,f,'schema_version 1 required')
 shapes=data['chord_types.json'];obj(shapes,['schema_version','types','custom_choice_order'],'chord_types')
 sequence(shapes['types'],'types');require(len(shapes['types'])>=len(ENGINE_TYPES),'types','existing stable definitions required')
 definitions={}
 for i,t in enumerate(shapes['types']):
  p=f'types[{i}]';obj(t,['id','value','suffix','minor','intervals'],p);identifier(t['id'],p+'.id');require(t['id'] not in definitions and t['id']!='kNumChordTypes',p,'duplicate/reserved chord identity');require(type(t['value'])is int and t['value']==i,p,'contiguous stable chord value required')
  if i<len(ENGINE_TYPES):require(t['id']==ENGINE_TYPES[i],p,'existing chord identities must remain stable')
  text(t['suffix'],p+'.suffix',True);require(type(t['minor'])is bool,p,'minor must be boolean');ns=t['intervals'];sequence(ns,p);require(1<=len(ns)<=5,p,'1..5 intervals supported')
  for n in ns:integer(n,0,23,p+'.interval')
  require(ns[0]==0 and ns==sorted(set(ns)),p,'root 0 and strictly increasing intervals required');definitions[t['id']]=t
 require(hashlib.sha256(json.dumps([{k:t[k] for k in ['id','value','intervals','minor']} for t in shapes['types'][:len(ENGINE_TYPES)]],sort_keys=True).encode()).hexdigest()==ENGINE_VOCABULARY_SIGNATURE,'types','unsupported musical redefinition of existing engine chord vocabulary')
 require(shapes['custom_choice_order']==list(dict.fromkeys(shapes['custom_choice_order'])) and set(shapes['custom_choice_order'])==set(ENGINE_TYPES),'custom_choice_order','each existing type exactly once')
 cat=data['catalog.json'];obj(cat,['schema_version','sources','templates','pools'],'catalog');sources={}
 for i,s in enumerate(cat['sources']):
  p=f'sources[{i}]';obj(s,['id','text','verification'],p);text(s['id'],p);text(s['text'],p);text(s['verification'],p);require(s['id'] not in sources,p,'duplicate source');sources[s['id']]=s
 templates={};symbols=set();require(type(cat['templates'])is list and len(cat['templates'])>0,'templates','nonempty array required')
 for i,t in enumerate(cat['templates']):
  p=f'templates[{i}]';obj(t,['id','symbol','name','xyz','genres','tonality','source_ref','chords','coloration']+([k for k in ('voicings','period_bars','melodic_collection','unrest_colours') if k in t]),p)
  require(t['coloration'] in ('flexible','protected'),p+'.coloration','flexible or protected required')
  integer(t['id'],1,0xffffffff,p+'.id');require(t['id']!=65535,p,'reserved custom ID');require(t['id'] not in templates,p,'duplicate stable ID');identifier(t['symbol'],p+'.symbol');require(t['symbol'] not in symbols and t['symbol'] not in ('custom','invalid'),p,'duplicate/reserved symbol');symbols.add(t['symbol']);text(t['name'],p+'.name')
  sequence(t['xyz'],p+'.xyz');require(len(t['xyz'])==3,p,'three static coordinates required')
  for v in t['xyz']:number(v,p+'.xyz');require(0<=v<=1,p,'XYZ outside unit cube')
  require(type(t['genres'])is list and bool(t['genres']) and len(set(t['genres']))==len(t['genres']) and set(t['genres'])<=set(['score','pop_rock']),p,'invalid genre suitability')
  obj(t['tonality'],['center_pc','mode'],p+'.tonality');integer(t['tonality']['center_pc'],0,11,p+'.center');require(t['tonality']['mode'] in MODES,p,'unsupported mode')
  require(t['source_ref'] in sources,p,'unknown source reference');sequence(t['chords'],p+'.chords');require(1<=len(t['chords'])<=0x7fff,p,'representable nonempty slot list required')
  duration=0;vocabulary=set()
  for j,c in enumerate(t['chords']):
   q=f'{p}.chords[{j}]';obj(c,['root','type','bars','bass']+(['bar_divisor'] if 'bar_divisor' in c else []),q);integer(c['root'],0,11,q+'.root');require(c['type'] in definitions,q,'unknown chord type; no aliases/substitution');integer(c['bars'],1,0x7fff,q+'.bars');divisor=c.get('bar_divisor',1);require(type(divisor)is int and divisor in (1,2) and math.gcd(c['bars'],divisor)==1,q,'normalized exact whole/half-bar span required');duration+=Fraction(c['bars'],divisor)
   if c['bass'] is not None:integer(c['bass'],0,11,q+'.bass')
   vocabulary|={(c['root']+n)%12 for n in definitions[c['type']]['intervals']};vocabulary.add(c['root'] if c['bass'] is None else c['bass'])
  period=t.get('period_bars',8);integer(period,1,0x7fffffff,p+'.period_bars');require(duration==period,p,'total duration must equal declared period (default eight bars; exact rational source spans)')
  # Exact source geometry and held-tone validity are local contracts, independent of automatic coloration.
  if 'voicings' in t:
   vs=t['voicings'];sequence(vs,p+'.voicings');require(len(vs)==len(t['chords']),p,'one authored voicing per chord required')
   for j,v in enumerate(vs):
    q=p+'.voicings['+str(j)+']';obj(v,['notes','held','bass'],q)
    for name in ('notes','held'):
     sequence(v[name],q);require(len(v[name])<=6 and v[name]==sorted(set(v[name])),q,'sorted distinct pitches, at most six')
     for n in v[name]:integer(n,-48,48,q+'.'+name)
    require(1<=len(v['notes'])<=6,q,'nonempty voicing required')
    integer(v['bass'],-48,48,q+'.bass')
    c=t['chords'][j];pcs={(c['root']+n)%12 for n in definitions[c['type']]['intervals']};bass=c['root'] if c['bass'] is None else c['bass']
    require(v['bass']%12==bass,q,'voiced bass disagrees with explicit harmonic bass')
    require({n%12 for n in v['notes']}<=pcs and {n%12 for n in v['notes']}|{bass}==pcs|{bass},q,'voicing loses chord identity or adds unauthorised tones')
    require(set(v['held'])<=set(v['notes'])&set(vs[(j-1)%len(vs)]['notes']),q,'required hold must be identical pitch in both adjacent voicings')
  validate_colours(t,definitions,p)
  mode=MODES[t['tonality']['mode']]
  if mode is not None:require(vocabulary<={(n+t['tonality']['center_pc'])%12 for n in mode},p,'declared mode incompatible with complete chord/bass vocabulary')
  templates[t['id']]=t
 obj(cat['pools'],['score','pop_rock'],'pools')
 for genre,ids in cat['pools'].items():
  sequence(ids,'pool '+genre);require(len(ids)>0 and len(ids)<0x7ffffffd,'pool '+genre,'nonempty, representable runtime index count required');require(len(set(ids))==len(ids),'pool '+genre,'duplicate pool reference')
  for i in ids:require(type(i)is int and i in templates and genre in templates[i]['genres'],'pool '+genre,'invalid/ineligible template reference')
 arr=data['arrangements.json'];obj(arr,['schema_version','recipes','bindings'],'arrangements');recipes={}
 for r in arr['recipes']:
  obj(r,['id','arp','bass','pad','hook'],'recipe');text(r['id'],'recipe.id');require(r['id'] not in recipes,'recipe','duplicate recipe')
  require(type(r['arp'])is list and len(r['arp'])==2 and all(v in ARP[1:] for v in r['arp']),'recipe','two concrete existing arp choices required')
  require(type(r['bass'])is list and len(r['bass'])==2 and all(v in BASS[1:] for v in r['bass']),'recipe','two concrete existing bass choices required');require(r['pad'] in PAD[1:],'recipe','concrete pad pattern required')
  if r['hook'] is not None:integer(r['hook'],0,8,'recipe.hook')
  recipes[r['id']]=r
 bindings={}
 for r in arr['bindings']:
  obj(r,['template_id','recipe'],'binding');require(type(r['template_id'])is int and r['template_id'] in templates,'binding','unknown template');require(r['template_id'] not in bindings,'binding','duplicate default binding');require(r['recipe'] in recipes,'binding','unknown recipe');bindings[r['template_id']]=r['recipe']
 require(set(bindings)==set(templates),'bindings','each template needs one independent default strategy')
 profiles=data['profiles.json'];obj(profiles,['schema_version','profiles'],'profiles');pids=set();pnames=set();prefs={}
 require(type(profiles['profiles'])is list and len(profiles['profiles'])>0,'profiles','nonempty registry required')
 for p in profiles['profiles']:
  obj(p,['id','symbol','name','harmony_selection_only','weights']+[k for k in ('score_pool','score_overrides','base_strategy') if k in p],'profile');integer(p['id'],0,0x7fffffff,'profile.id');identifier(p['symbol'],'profile.symbol');text(p['name'],'profile.name');require(p['id'] not in pids and p['symbol'] not in pnames,'profile','duplicate profile identity');pids.add(p['id']);pnames.add(p['symbol']);require(type(p['harmony_selection_only'])is bool,'profile','boolean required');sequence(p['weights'],'profile.weights');weights={}
  for w in p['weights']:
   obj(w,['template_id','factor'],'weight');require(type(w['template_id'])is int and w['template_id'] in templates,'weight','unknown template reference');require(w['template_id'] not in weights,'weight','duplicate template/profile weight');number(w['factor'],'weight.factor');require(w['factor']>0,'weight.factor','positive weights only; no exclusion lists')
   try:f32=struct.unpack('<f',struct.pack('<f',w['factor']))[0]
   except OverflowError:raise ValidationError('weight.factor: not representable as float32')
   require(math.isfinite(f32) and f32>0,'weight.factor','finite positive float32 required');weights[w['template_id']]=w['factor']
  require(p.get('base_strategy','score') in ('score','pop_rock'),'profile.base_strategy','unknown composition strategy')
  pool=p.get('score_pool',[]);sequence(pool,'profile.score_pool');require(len(pool)==len(set(pool)),'profile.score_pool','duplicate material reference')
  for i in pool:require(type(i)is int and i in templates and 'score' in templates[i]['genres'],'profile.score_pool','unknown/ineligible score material')
  overrides=p.get('score_overrides',[]);sequence(overrides,'profile.score_overrides');seen=set()
  for o in overrides:
   obj(o,['template_id','xyz','coloration','source_ref','name'],'profile.override');i=o['template_id'];require(i in pool and i not in seen,'profile.override','unknown/duplicate material');seen.add(i)
   sequence(o['xyz'],'override.xyz');require(len(o['xyz'])==3,'override.xyz','three static coordinates required')
   for v in o['xyz']:number(v,'override.xyz');require(0<=v<=1,'override.xyz','outside unit cube')
   require(o['coloration'] in ('flexible','protected') and o['source_ref'] in sources,'profile.override','invalid coloration/source');text(o['name'],'override.name')
  # Derived numeric safety, not a fixed artistic weight cap.
  require(sum(max(1.,weights.get(i,1.)) for i in templates)<3.4028234663852886e38/4,'profile.weights','unsafe floating-point accumulator total');prefs[p['symbol']]=weights
 require(profiles['profiles'][0]['id']==0 and profiles['profiles'][0]['symbol']=='neutral','profiles','stable unique identities with neutral=0 required')
 for t in templates.values():
  for g in t['genres']:require(t['id'] in cat['pools'][g] or (g=='score' and any(t['id'] in p.get('score_pool',[]) for p in profiles['profiles'])),t['symbol'],'genre suitability and published pools disagree')
 notes=data['notes.json'];obj(notes,['schema_version','entries'],'notes');noteMap={}
 for n in notes['entries']:
  obj(n,['template_id','idea','instruments'],'notes.entry');require(type(n['template_id'])is int and n['template_id'] in templates and n['template_id'] not in noteMap,'notes','unknown/duplicate reference');text(n['idea'],'notes.idea');text(n['instruments'],'notes.instruments');noteMap[n['template_id']]=n
 require(set(noteMap)==set(templates),'notes','each existing template needs display notes')
 # Harmonic duplicate warnings preserve IDs and strategy differences. No automatic merge.
 groups=collections.defaultdict(list)
 for t in templates.values():
  frames=[]
  for c in t['chords']:
   frame=(c['root'],tuple(sorted({(c['root']+n)%12 for n in definitions[c['type']]['intervals']})),c['root'] if c['bass'] is None else c['bass']);frames += [frame]*(2*c['bars']//c.get('bar_divisor',1))
  fingerprint=min(tuple(frames[j:]+frames[:j]) for j in range(len(frames)));groups[fingerprint].append(t['id'])
 duplicates=[sorted(ids) for ids in groups.values() if len(ids)>1]
 return {'templates':templates,'definitions':definitions,'recipes':recipes,'bindings':bindings,'profiles':sorted(profiles['profiles'],key=lambda p:p['id']),'prefs':prefs,'sources':sources,'notes':noteMap,'duplicate_groups':sorted(duplicates)}

def validate_colours(t,definitions,path):
 if 'melodic_collection' in t:
  xs=t['melodic_collection'];require(type(xs)is list and xs==sorted(set(xs)) and 1<=len(xs)<=12,path,'explicit sorted collection required')
  for n in xs:integer(n,0,11,path+'.collection')
 if 'unrest_colours' not in t:return
 v=t['unrest_colours'];obj(v,['mild_at','strong_at','frames'],path+'.unrest_colours')
 for name in ('mild_at','strong_at'):number(v[name],path+'.'+name)
 require(0<v['mild_at']<v['strong_at']<=1,path,'ordered positive colour positions required')
 require('voicings' in t and len(v['frames'])==2,path,'two complete authored colour frames required')
 seen=[{}for _ in t['chords']]
 for stage,f in enumerate(v['frames']):
  obj(f,['types','voicings'],path+'.frame');require(len(f['types'])==len(t['chords'])==len(f['voicings']),path,'complete frame required')
  for i,(typ,voice,c,original) in enumerate(zip(f['types'],f['voicings'],t['chords'],t['voicings'])):
   require(typ in definitions,path,'unknown exact colour type');obj(voice,['notes','held','bass'],path+'.frame.voice')
   ns=voice['notes'];require(type(ns)is list and ns==sorted(set(ns)) and len(ns)==len(original['notes']),path,'colour frame must preserve complete voice count')
   for n in ns:integer(n,-48,48,path+'.colour.note')
   require(voice['bass']==original['bass'],path,'colour frames may not alter bass')
   require({n%12 for n in ns}=={(c['root']+n)%12 for n in definitions[typ]['intervals']},path,'colour type and actual voices disagree')
   require(all(abs(a-b)<=1 for a,b in zip(ns,original['notes'])),path,'bounded chromatic voice motion required')
   require(type(voice['held'])is list and voice['held']==sorted(set(voice['held'])),path,'explicit unique physical holds required')
   for n in voice['held']:integer(n,-48,48,path+'.colour.held')
   require(set(voice['held'])<=set(ns)&set(f['voicings'][(i-1)%len(t['chords'])]['notes']),path,'invalid physical colour hold')
   if typ==c['type']:require(ns==original['notes'],path,'same type cannot imply ambiguous source geometry')
   if typ in seen[i]:require(seen[i][typ]==ns,path,'same colour type cannot imply two different geometries')
   seen[i][typ]=ns

def validate(data):
 try:return _validate(data)
 except ValidationError:raise
 except (TypeError,KeyError,AttributeError,OverflowError,IndexError) as e:raise ValidationError('malformed typed source: '+str(e)) from e

def string(s):return json.dumps(s,ensure_ascii=False)
def flt(v):
 s=format(v,'.9g');return s+('' if '.' in s or 'e' in s.lower() else '.0')+'f'
def emit(data):
 m=validate(data);ts=sorted(m['templates'].values(),key=lambda t:t['id']);ps=m['profiles'];sh=data['chord_types.json'];out={}
 out['Source/HarmonyLimits.generated.h']='#pragma once\nnamespace stromscore {inline constexpr int kCatalogChordSlots='+str(max(8,max(len(t['chords']) for t in ts)))+';}\n'
 banner='// Generated by scripts/generate_harmony_catalog.py; edit data/harmony/*.json.\n#pragma once\n'
 ids=banner+'#include <cstdint>\nnamespace stromscore {\nenum class WendungId : uint32_t { invalid=0,\n'+''.join(f"    {t['symbol']}={t['id']}u,\n" for t in ts)+'    custom=65535u\n};\n}\n';out['Source/WendungId.h']=ids
 prof=banner+'#include <array>\nnamespace stromscore::composition {\nenum class ProfileId { '+','.join(p['symbol']+'='+str(p['id']) for p in ps)+' };\nenum class StyleStrategy { score, popRock };\nstruct ProfileIdentity {ProfileId id;const char* name;bool harmonySelectionOnly;StyleStrategy strategy=StyleStrategy::score;};\ninline constexpr std::array<ProfileIdentity,'+str(len(ps))+'> profileIdentities {{\n'+''.join('{ProfileId::'+p['symbol']+','+string(p['name'])+','+str(p['harmony_selection_only']).lower()+',StyleStrategy::'+('popRock' if p.get('base_strategy')=='pop_rock' else 'score')+'},\n' for p in ps)+'}};\n}\n';out['Source/ProfileIdentity.generated.h']=prof
 shapes=banner+'namespace stromscore {\nenum ChordType {'+','.join(t['id']+'='+str(t['value']) for t in sh['types'])+',kNumChordTypes};\nstruct ChordShape {int n;int iv[5];const char* suffix;bool minor;};\ninline constexpr ChordShape kShapes[kNumChordTypes]={\n'+''.join('{'+str(len(t['intervals']))+',{'+','.join(map(str,t['intervals']))+'},'+string(t['suffix'])+','+str(t['minor']).lower()+'},\n' for t in sh['types'])+'};\ninline constexpr const char* kChordTypeNames[]={'+','.join(string(t['id']) for t in sh['types'])+'};\ninline constexpr int kCustomTypes[]={'+','.join(sh['custom_choice_order'])+'};\ninline constexpr int kNumCustomTypes=sizeof(kCustomTypes)/sizeof(kCustomTypes[0]);\n}\n';out['Source/ChordTypes.generated.h']=shapes
 colourTemplates=[(i,t)for i,t in enumerate(ts)if 'unrest_colours'in t];colourIndex={t['id']:i for i,(_,t)in enumerate(colourTemplates)}
 pure=banner+'#include "HarmonyTypes.h"\nnamespace stromscore {\ninline constexpr std::array<HarmonicColours,'+str(len(colourTemplates))+'> harmonicColours {{\n'
 for _,t in colourTemplates:
  v=t['unrest_colours'];fingerprint=int.from_bytes(hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).digest()[:8],'little')&0x7fffffffffffffff
  pure+='[]{HarmonicColours c{};c.mildAt='+flt(v['mild_at'])+';c.strongAt='+flt(v['strong_at'])+';c.fingerprint='+str(fingerprint)+'ull;'
  for stage,f in enumerate(v['frames']):
   for slot,(typ,voice)in enumerate(zip(f['types'],f['voicings'])):
    pure+='c.frames['+str(stage)+'].types['+str(slot)+']='+typ+';c.frames['+str(stage)+'].voicings['+str(slot)+']={'+str(len(voice['notes']))+',{'+','.join(map(str,voice['notes']))+'},'+str(len(voice['held']))+',{'+','.join(map(str,voice['held']))+'},'+str(voice['bass'])+'};'
  pure+='return c;}(),\n'
 pure+='}};\ninline constexpr std::array<int,'+str(len(colourTemplates))+'> harmonicColourTemplates {{'+','.join(str(i)for i,t in colourTemplates)+'}};\ninline constexpr std::array<HarmonyTemplate,'+str(len(ts))+'> harmonyTemplates {{\n'
 for t in ts:
  chords=','.join('{'+','.join([str(c['root']),c['type'],str(c['bars']),'-1' if c['bass']is None else str(c['bass'])]+([str(c['bar_divisor'])]if c.get('bar_divisor',1)!=1 else []))+'}' for c in t['chords'])
  pure+='{WendungId::'+t['symbol']+','+string(t['name'])+','+','.join(flt(v) for v in t['xyz'])+','+str(len(t['chords']))+',{{'+chords+'}},{'+str(t['tonality']['center_pc'])+',composition::Mode::'+t['tonality']['mode']+'},'+str(sum(1 if g=='score' else 2 for g in t['genres']))+','+string(t['source_ref'])+',ChordColoration::'+('flexible' if t['coloration']=='flexible' else 'protectedColor')+(' ,{{'+','.join('{'+str(len(v['notes']))+',{'+','.join(map(str,v['notes']))+'},'+str(len(v['held']))+',{'+','.join(map(str,v['held']))+'},'+str(v['bass'])+'}' for v in t['voicings'])+'}}' if 'voicings' in t else '')+(','+str(sum(1<<n for n in t.get('melodic_collection',[])))+','+str(colourIndex.get(t['id'],-1)) if 'melodic_collection'in t or t['id']in colourIndex else '')+'},\n'
 pure+='}};\ninline constexpr int harmonyIndex(WendungId id){\n int lo=0,hi=static_cast<int>(harmonyTemplates.size());while(lo<hi){int mid=lo+(hi-lo)/2;if(static_cast<uint32_t>(harmonyTemplates[mid].id)<static_cast<uint32_t>(id))lo=mid+1;else hi=mid;}return lo<static_cast<int>(harmonyTemplates.size())&&harmonyTemplates[lo].id==id?lo:-1;\n}\ninline constexpr const HarmonyTemplate* findHarmonyTemplate(WendungId id){int i=harmonyIndex(id);return i<0?nullptr:&harmonyTemplates[i];}\n}\n';out['Source/HarmonyCatalog.generated.h']=pure
 arr=banner+'#include "ArrangementTypes.h"\n#include "HarmonyCatalog.generated.h"\nnamespace stromscore {\ninline constexpr std::array<ArrangementRecipe,'+str(len(ts))+'> defaultArrangements {{\n'
 for t in ts:
  r=m['recipes'][m['bindings'][t['id']]];arr+='{{'+','.join(r['arp'])+'},{'+','.join(r['bass'])+'},'+r['pad']+','+str(-1 if r['hook']is None else r['hook'])+'},\n'
 arr+='}};\ninline constexpr int popHookPattern(WendungId id){int i=harmonyIndex(id);return i<0?-1:defaultArrangements[i].hook;}\n'
 for genre,variable in [('score','kWendungen'),('pop_rock','kPopWendungen')]:
  indices=[next(i for i,t in enumerate(ts) if t['id']==id) for id in data['catalog.json']['pools'][genre]]
  arr+='inline constexpr std::array<int,'+str(len(indices))+'> '+variable+'Indices {{'+','.join(map(str,indices))+'}};\n'
 arr+='}\n';out['Source/HarmonyStrategies.generated.h']=arr
 # Profile membership is a shared-catalog view, never another harmonic authoring catalog.
 pools=banner+'namespace stromscore {\n';sizes=[]
 for p in ps:
  ids=p.get('score_pool',[])
  if not ids:continue
  sizes.append(len(ids));indices=[next(i for i,t in enumerate(ts) if t['id']==id) for id in ids];name='profileScore'+str(p['id'])
  pools+='inline constexpr auto '+name+'=[] {auto result=playbackPool(std::array<int,'+str(len(ids))+'>{{'+','.join(map(str,indices))+'}});\n'
  for o in p.get('score_overrides',[]):
   access='result['+str(ids.index(o['template_id']))+']';pools+=';'.join(access+'.'+k+'='+flt(v) for k,v in zip(('x','y','z'),o['xyz']))+';'+access+'.coloration=ChordColoration::'+('protectedColor' if o['coloration']=='protected' else 'flexible')+';'+access+'.name='+string(o['name'])+';\n'
  pools+='return result;}();\n'
 pools+='inline constexpr int profilePoolCapacity='+str(max(sizes,default=0))+';\n'
 for what,ret,default in [('Table','const Wendung*','kWendungen.data()'),('Count','int','kNumWendungen')]:
  pools+='inline constexpr '+ret+' scoreProfile'+what+'(composition::ProfileId id){switch(id){\n'
  for p in ps:
   if p.get('score_pool'):pools+='case composition::ProfileId::'+p['symbol']+':return profileScore'+str(p['id'])+('.data()' if what=='Table' else '.size()')+';\n'
  pools+='default:return '+default+';}}\n'
 pools+='}\n';out['Source/HarmonyProfilePools.generated.h']=pools

 pref=banner+'#include "WendungId.h"\n#include "ProfileIdentity.generated.h"\n#include <array>\nnamespace stromscore::composition {\nstruct TemplatePreference {WendungId id;std::array<float,'+str(len(ps))+'> weights;};\ninline constexpr std::array<TemplatePreference,'+str(len(ts))+'> templatePreferences {{\n'
 for t in ts:pref+='{WendungId::'+t['symbol']+',{{'+','.join(flt(m['prefs'][p['symbol']].get(t['id'],1.)) for p in ps)+'}}},\n'
 pref+='}};\ninline constexpr float harmonicPreference(ProfileId p,WendungId id){int index=-1;for(size_t i=0;i<profileIdentities.size();++i)if(profileIdentities[i].id==p){index=static_cast<int>(i);break;}if(index<0)return 1.f;int lo=0,hi=static_cast<int>(templatePreferences.size());while(lo<hi){int mid=lo+(hi-lo)/2;if(static_cast<uint32_t>(templatePreferences[mid].id)<static_cast<uint32_t>(id))lo=mid+1;else hi=mid;}return lo<static_cast<int>(templatePreferences.size())&&templatePreferences[lo].id==id?templatePreferences[lo].weights[index]:1.f;}\n}\n';out['Source/HarmonyPreferences.generated.h']=pref
 notes=banner+'// Editorial descriptions, independent of playback and instrument assignment.\nstruct WendungInfo {const char* idea;const char* instruments;const char* source;};\n'
 for genre,var in [('score','kScoreInfo'),('pop_rock','kPopInfo')]:
  notes+='inline constexpr WendungInfo '+var+'[]={\n'
  for id in data['catalog.json']['pools'][genre]:
   n=m['notes'][id];t=m['templates'][id];notes+='{'+','.join(string(v) for v in [n['idea'],n['instruments'],m['sources'][t['source_ref']]['text']])+'},\n'
  notes+='};\n'
 for p in ps:
  ids=p.get('score_pool',[])
  if not ids:continue
  overrides={o['template_id']:o for o in p.get('score_overrides',[])}
  notes+='inline constexpr WendungInfo kProfileInfo'+str(p['id'])+'[]={\n'
  for id in ids:
   n=m['notes'][id];t=m['templates'][id];o=overrides.get(id,{})
   notes+='{'+','.join(string(v) for v in [o.get('name',n['idea']),n['instruments'],m['sources'][o.get('source_ref',t['source_ref'])]['text']])+'},\n'
  notes+='};\n'
 notes+='inline const WendungInfo& scoreProfileInfo(stromscore::composition::ProfileId id,int index){switch(id){\n'
 for p in ps:
  if p.get('score_pool'):notes+='case stromscore::composition::ProfileId::'+p['symbol']+':return kProfileInfo'+str(p['id'])+'[index];\n'
 notes+='default:return kScoreInfo[index];}}\n'
 out['Source/WendungInfo.h']=notes
 out['docs/development/HARMONY_DATA_VALIDATION.json']=json.dumps({'schema_version':1,'templates':len(ts),'chord_types':len(sh['types']),'profiles':len(ps),'pools':{g:len(v) for g,v in data['catalog.json']['pools'].items()},'potential_harmonic_duplicate_groups':m['duplicate_groups'],'duplicate_policy':'warning only; preserve IDs, entry phase and independent strategies','source_sha256':{f:hashlib.sha256((json.dumps(data[f],sort_keys=True,ensure_ascii=False)).encode()).hexdigest() for f in FILES}},ensure_ascii=False,indent=2)+'\n'
 return out

def main():
 p=argparse.ArgumentParser();p.add_argument('--source',type=pathlib.Path,default=ROOT/'data/harmony');p.add_argument('--output-root',type=pathlib.Path,default=ROOT);p.add_argument('--check',action='store_true');a=p.parse_args()
 try:
  outputs=emit(load(a.source));stale=[]
  for name,content in outputs.items():
   target=a.output_root/name
   if a.check:
    if not target.exists() or target.read_text(encoding='utf-8')!=content:stale.append(name)
   else:target.parent.mkdir(parents=True,exist_ok=True);target.write_text(content,encoding='utf-8')
  if stale:raise ValidationError('generated files stale/missing: '+', '.join(stale)+'; run scripts/generate_harmony_catalog.py')
 except ValidationError as e:print(e,file=sys.stderr);return 1
 print('Harmony sources valid; generated static catalog '+('up to date' if a.check else 'written'));return 0
if __name__=='__main__':sys.exit(main())
