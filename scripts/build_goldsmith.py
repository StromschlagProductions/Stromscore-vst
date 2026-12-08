"""Offline projection of immutable Goldsmith originals into the common data path.
No inference from work titles, no substitution of approximate chord qualities.
"""
from pathlib import Path
import json,re,sys,hashlib,collections
ROOT=Path(__file__).resolve().parents[1];F=ROOT/'docs/research/jerry-goldsmith'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def encoded(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
D=read(F/'JG_Vokabular.json');assert D['ppq']==960 and D['bar_ticks']==3840
categories=['harmony','rhythm','bass','ostinato','tupfer','melody','layers','development','studies']
records=[dict(id=t['id'],category=k,name=t.get('name',t.get('title')),status='deferred',reason='Not yet projected',runtime=[]) for k in categories for t in D[k]]
assert len(records)==285 and len({r['id']for r in records})==285
inventory={r['id']:r for r in records};errata=[]
def mark(t,status,reason,runtime=()):inventory[t['id']].update(status=status,reason=reason,runtime=list(runtime))
def pc(n):
 m=re.match(r'([A-G])([#b♯♭]?)',n);assert m,n
 return ({'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[m[1]]+{'#':1,'♯':1,'b':-1,'♭':-1}.get(m[2],0))%12
def mask(ns):return sum(1<<n for n in set(n%12 for n in ns))
def domains(raw):
 out=[]
 for v in raw:
  ns=re.findall(r'\d+(?:[.,]\d+)?',str(v));assert len(ns)==2 or v=='alle',('Unspecified XYZ domain',v);out.append([float(n.replace(',','.')) for n in ns] if len(ns)==2 else [0.,1.])
 assert len(out)==3 and all(0<=a<=b<=1 for a,b in out);return out
def xyz(t):return [(a+b)/2 for a,b in domains(t['xyz'])]
cat=read(ROOT/'data/harmony/catalog.json');shapes=read(ROOT/'data/harmony/chord_types.json');arr=read(ROOT/'data/harmony/arrangements.json');prof=read(ROOT/'data/harmony/profiles.json');notes=read(ROOT/'data/harmony/notes.json')
# Preserve stable source ordering when later profile imports follow this projection.
original_orders=[(d,key,{r[field]:i for i,r in enumerate(d[key])},field) for d,key,field in
 [(cat,'templates','id'),(arr,'bindings','template_id'),(arr,'recipes','id'),(notes,'entries','template_id'),(prof,'profiles','id')]]
# Remove only this projection when rebuilding; stable foreign IDs never move.
owned={t['id']for t in cat['templates']if t['source_ref']=='goldsmith_p1'}
cat['templates']=[t for t in cat['templates']if t['id']not in owned]
arr['bindings']=[t for t in arr['bindings']if t['template_id']not in owned]
arr['recipes']=[t for t in arr['recipes']if not t['id'].startswith('goldsmith_')]
notes['entries']=[t for t in notes['entries']if t['template_id']not in owned]
goldsmithProfileId=next((p['id']for p in prof['profiles']if p['symbol']=='jerryGoldsmith'),6)
prof['profiles']=[p for p in prof['profiles']if p['symbol']!='jerryGoldsmith']
if not any(s['id']=='goldsmith_p1'for s in cat['sources']):cat['sources'].append(dict(id='goldsmith_p1',text='docs/research/jerry-goldsmith/JG_Vokabular.json; constructed canonical sources, not film transcriptions',verification='canonical_research_constructions'))
harmonies=[];bindings=[]
deferredH={5:'Six-quarter chord slots are not representable by the current integer-bar harmony data.',76:'Two-quarter slots and six-quarter total period require a separate harmonic duration extension.',14:'Noncyclic continuation requires an explicit continuation planner; not silently looped.',29:'Noncyclic foreign-held-tone continuation not silently looped.',37:'Contradiction: described lower foreign layer is voiced ABOVE the base. Register decision pending.',46:'Nine physical held voices exceed six-voice LF; no authorized reduction or suitable polyphonic second-role contract.',15:'Declared F#7 pitch C# is absent from the binding reference voicing.',56:'Declared E7 pitch B is absent from the binding reference voicing.',59:'Declared C7sus4 pitch G is absent from the binding reference voicing.',30:'A limited rare raising operation is not equivalent to repeatedly cycling this rising three-note field.'}
for n in (17,35,36,38):deferredH[n]='Independent polyphonic foreign component needs an appropriate role contract; no union substituted for two components.'
for h in D['harmony']:
 n=int(h['id'][-3:]);rid=90000+n
 if n in deferredH:mark(h,'clarification_required' if n in (15,37,56,59)else 'extension_required',deferredH[n]);continue
 chords=[];vs=[];reason=None;high=-1
 if n==39:high=78;errata.append(dict(id=h['id'],decision='F# is augmented fifth over Bb, not raised third. Physical F#5 retained as separately bound high pedal.'))
 for slot,c in enumerate(h['chords']):
  assert c['ticks']==c['beats']*960 and c['beats']%4==0,(h['id'],slot)
  ns=c['voicing'][:];pcs=c['pcs'][:]
  if n==34:ns=[39,58,63,67];pcs=[3,7,10] # Explicit E-flat base, Em7 is a separate AR figure.
  if n==39:ns=[p for p in ns if p!=78]
  root=pc(c['symbol']) if not c['symbol'].startswith('{') else min(pcs)
  iv=sorted((p-root)%12 for p in pcs)
  if not iv or iv[0]!=0:root=min(pcs);iv=sorted((p-root)%12 for p in pcs)
  if len(iv)>5:reason='More than five harmonic classes require a component or chord-cardinality extension.';break
  typ=next((t['id']for t in shapes['types']if t['intervals']==iv),None)
  if typ is None:
   typ='JGSet'+('_'.join(map(str,iv)));shapes['types'].append(dict(id=typ,value=len(shapes['types']),suffix='{'+','.join(map(str,iv))+'}',minor=3 in iv and 4 not in iv,intervals=iv))
  if set(p%12 for p in ns)!=set(pcs):reason='Reference voicing and declared harmonic classes disagree.';break
  # The canonical bass is an explicit separate performer; remove it from LF only
  # when this is necessary for the existing capacity, and all colours survive.
  if len(ns)>6 and c['bass']in ns:ns.remove(c['bass'])
  if len(ns)>6:reason='Full binding voicing exceeds six LF voices.';break
  previous=h['chords'][slot-1]['voicing'] if slot else []
  held=[p for p in c['held_from_previous']if p in ns and p in previous and p!=high]
  chords.append(dict(root=root,type=typ,bars=c['beats']//4,bass=c['bass']%12))
  vs.append(dict(notes=[p-60 for p in ns],held=[p-60 for p in held],bass=c['bass']-60))
 if reason:mark(h,'extension_required',reason);continue
 point=xyz(h)
 if n==57:point[0]=.15 # S016 and the explicit minimal-texture note justify soft reach into darkness.
 t=dict(id=rid,symbol='goldsmithH'+str(n).zfill(3),name=h['id']+' – '+h['name'],xyz=point,genres=['score'],tonality=dict(center_pc=0,mode='automatic'),source_ref='goldsmith_p1',chords=chords,coloration='flexible',voicings=vs,period_bars=sum(c['bars']for c in chords))
 harmonies.append((h,t));cat['templates'].append(t)
 b=dict(harmony=rid,source=n,high=high,bass=[c['bass']for c in h['chords']],bass_mode=1 if h['roles']=='LF' or n in (47,48)else 0)
 explicit_pedal=len(set(b['bass']))==1 and any(word in h['name'].lower()for word in ('orgelpunkt','pedal','liegend','tonikabass','bordun')) and b['bass_mode']==0
 b['pedal']=b['bass'][0]%12 if explicit_pedal else -1;b['bass_register']=b['bass'][0]-b['pedal']if explicit_pedal else 36
 bindings.append(b)
 recipe='goldsmith_'+str(n);arr['recipes'].append(dict(id=recipe,arp=['ArpCircle','ArpUp'],bass=['BassHeld','BassHalf'],pad='PadHeld',hook=None));arr['bindings'].append(dict(template_id=rid,recipe=recipe));notes['entries'].append(dict(template_id=rid,idea=h['function']+' Evidence: '+h['evidence'],instruments='Freie externe Instrumentierung; vollständige Register- und Spielweisenprüfung.'))
 mark(h,'integrated','Exact protected pitches, physical voicing/bass and required holds in shared harmony/layer path; integer-bar period retained.',[rid])
errata.extend([dict(id='JG-H-046',decision='Canonical final voicing ends at MIDI 74 D5; final symbol must end in D, not C#. Original untouched; entire source deferred for polyphony.'),dict(id='JG-H-037',decision=deferredH[37]),dict(id='JG-H-057',decision='Use X=.15 anchor, Y=.15 Z=.15; original ranges remain archived, soft XYZ picker unchanged.')])
# Preserve harmonic references for source-specific A/T/V/F/U authorization.
symbols={}
for h in D['harmony']:
 for c in h['chords']:symbols.setdefault(c['symbol'],set(c['pcs']))
def pool(label):
 braces=re.search(r'\{([^}]+)\}',label)
 if braces:return {pc(n)for n in braces[1].split()}
 if label.startswith('OCT'):return {(n+int(label[3:4]or 0))%12 for n in [0,1,3,4,6,7,9,10]}
 scales={'ionisch':[0,2,4,5,7,9,11],'äolisch':[0,2,3,5,7,8,10],'dorisch':[0,2,3,5,7,9,10],'phrygisch':[0,1,3,5,7,8,10],'lydisch':[0,2,4,6,7,9,11],'harmonisch Moll':[0,2,3,5,7,8,11]}
 for name,ivs in scales.items():
  if name in label:return {(pc(label)+v)%12 for v in ivs}
 if label=='C-Dur mit ♭6':return {0,2,4,5,7,8,9,11}
 # A chromatic label never blanket-authorizes chromatic accompaniment.
 return set()
seq=[];events=[];leads=[];motifs=[];figures=[];scopes=[]
role_output={'AR':4,'TU':5,'GS':7,'HM':8}
for category in ['ostinato','tupfer','melody']:
 for s in D[category]:
  ns=s.get('reference_realisation',s['notes']);ref=s.get('ref',s.get('ctx',[]));period=s.get('period',max(v[2]for v in ref)if ref else 0)
  if any(not isinstance(n,dict)for n in ns):raise ValueError(s['id'])
  reason=None
  if s['id']in ['JG-TU-016','JG-M-007','JG-M-016','JG-M-022','JG-M-023','JG-M-029']:reason='This semantic recall/echo must derive from actually played material; fixed reference notes are not imported as a false live response.'
  if len(ns)>32 or len(ns)<1 or period<=0:reason='Figure size/period outside current finite source contract.'
  for i,n in enumerate(ns):
   if n['dur']<=0 or n['start']<0 or n['start']>=period or n['start']+n['dur']>(ns[i+1]['start']if i+1<len(ns)else period):reason='Polyphony, overlapping note or duration exceeds monophonic finite period.'
  if category=='tupfer'and len(ns)>10:reason='Tupfer memory capacity exceeded.'
  if category=='tupfer'and any(n['dur']>7680 for n in ns):reason='Tupfer articulation duration exceeds current instrument capability.'
  permissions=[]
  if not reason:
   for h,t in harmonies:
    if s.get('harm') and s['harm']!=h['id']:continue
    for slot,c in enumerate(h['chords']):
     allowed=[]
     for i,n in enumerate(ns):
      f=n['intent'];pitch=n['note']%12;context=n.get('context','');reference=symbols.get(context)
      same=reference is not None and set(c['pcs'])==reference
      # The explicit superposition source alone may use the upper Em7 over Eb.
      if s['id']=='JG-Q-022'and h['id']=='JG-H-034':same=True
      source_pool=pool(s.get('pool',''));harmonic_pool=set(h['pool_pcs'])
      for local in s.get('local',[]):
       if len(local)==3 and local[1]<=n['start']<local[2]:source_pool=pool(local[0])
      chord_at=sum(q['ticks']for q in h['chords'][:slot])
      for local in h.get('local',[]):
       if local['from_beat']*960<=chord_at<local['to_beat']*960:harmonic_pool=set(local['pool_pcs'])
      ok=same and ((f=='A'and pitch in c['pcs'])or(f=='T'and pitch in source_pool and pitch in harmonic_pool))
      if same and f in 'FU':ok=pitch in {pc(p)for p in s.get('auth',{})}
      if same and f=='V'and i+1<len(ns):
       target=ns[i+1];ok=abs(target['note']-n['note'])<=2 and target['intent']=='A'and target['note']%12 in c['pcs']
      allowed.append((1<<pitch)if ok else 0)
     if any(allowed):permissions.append(dict(harmony=t['id'],slot=slot,tones=allowed))
   assert [(p['harmony'],p['slot'])for p in permissions]==sorted({(p['harmony'],p['slot'])for p in permissions})
   if not permissions:reason='No exact supported harmonic reference/authorized context in the P1 harmonic pool.'
  if reason:mark(s,'clarification_required'if 'semantic' in reason else 'instrument_deferred'if 'Polyphony' in reason else 'extension_required',reason);continue
  num=int(s['id'][-3:]);rid={'ostinato':93000,'tupfer':94000,'melody':95000}[category]+num
  outs=(1<<4)if category=='ostinato'else(1<<5)if category=='tupfer'else(1<<8)
  if category=='melody'and 'HM'not in s['roles']:
   # Existing authored motif adapter supplies independent voice memory and role
   # coordination. Do not reinterpret a GS-only melody as a main lead.
   if len(ns)>8 or period>7680 or any(n['start']%240 or n['dur']%240 for n in ns):mark(s,'extension_required','GS-only figure exceeds shared short authored-motif time/cardinality contract.');continue
   contexts=ref
   if len(contexts)>2 or any(n['intent']in 'FU'for n in ns):mark(s,'extension_required','Long/source-specific GS context requires a longer shared melodic plan, not an AR sequencer takeover.');continue
   exact=[symbols.get(r[0])for r in contexts]
   if not all(exact):mark(s,'clarification_required','Unresolved source chord symbol.');continue
   motif=dict(id=rid,source=s['id'],xyz=xyz(s),notes=ns,period=period,harmony=[mask(x)for x in exact],melodic=[mask(n['note']for n in ns if r[1]<=n['start']<r[2])for r in contexts],bass=[next((c['bass']%12 for h,t in harmonies for c in h['chords']if c['symbol']==r[0]),0)for r in contexts])
   motifs.append(motif);mark(s,'integrated','Exact short GS source through common authored motif memory, recurrence and foreground coordination.',[rid]);continue
  if category=='melody'and any(n['dur']>15360 for n in ns):mark(s,'extension_required','Lead duration exceeds existing articulation contract.');continue
  v=dict(id=rid,source=s['id'],notes=ns,period=period,domains=domains(s['xyz']),permissions=permissions,outputs=outs)
  {'ostinato':seq,'tupfer':events,'melody':leads}[category].append(v)
  mark(s,'integrated','Unchanged ordered source figure; whole-figure octave placement; per-source/per-harmony-slot authorization. '+('Finite main-lead plan (not a new long-motif memory engine).'if category=='melody'else 'Shared sequencer/Tupfer memory path.'),[rid])
# Rhythm/bass figures use the existing layer adapter; phases remain scene-relative.
for s in D['rhythm']:
 ds=domains(s['xyz']);uses=[]
 for role in ['LF','KF','LB','KB']:
  if not re.search(r'\b'+role+r'\b',s['roles']):continue
  hits=s['ev'];long=role in ('LF','LB')
  if any((duration<960 if long else duration>3840)for at,duration,vel in hits):continue
  rid=91000+int(s['id'][-3:])*10+['LF','KF','LB','KB'].index(role)
  figures.append(dict(id=rid,source=s['id'],part={'LF':'harmonyLong','KF':'harmonyShort','LB':'bassLong','KB':'bassShort'}[role],period=s['period'],events=[dict(at=a,duration=d,pitch=0,velocity=v,reference='chord'if role in ('LF','KF')else 'bass')for a,d,v in hits],y=sum(ds[1])/2,z=sum(ds[2])/2,xLow=ds[0][0],xHigh=ds[0][1]));uses.append(rid)
 if uses:mark(s,'partially_integrated','Exact rhythm, duration and accent mask on the declared eligible harmony/bass articulations; other roles not implicitly duplicated.',uses)
 else:mark(s,'extension_required','No eligible harmony/bass consumer for this rhythm in P1; pitched AR data is imported separately from Q sources.')
for s in D['bass']:
 num=int(s['id'][-3:]);hits=s['notes'];reason=None
 if any(n[3].startswith('P')for n in hits):reason='Pedal is supplied only by explicit harmonic bindings; this separate pedal/raising variant not additionally scheduled.'
 if any(i and n[0]<=hits[i-1][0]for i,n in enumerate(hits)):reason='Simultaneous bass voices exceed monophonic bass articulation.'
 if any(n[3]not in ('R','O','5')for n in hits):reason='Moving non-root bass needs its exact source/local tonal authorization; not blanket-authorized by a chromatic label.'
 if num==26:reason='Contraction/extension trigger and return operation are unspecified; no forced periodic operation.'
 if reason:mark(s,'instrument_deferred'if 'Simultaneous' in reason else 'extension_required',reason);continue
 long=all(d>=960 for a,d,v,p in hits);role='bassLong'if long else 'bassShort';rid=92000+num;ds=domains(s['xyz'])
 figures.append(dict(id=rid,source=s['id'],part=role,period=s['period'],events=[dict(at=a,duration=d,pitch={'R':0,'O':12,'5':7}[p],velocity=v,reference='bass')for a,d,v,p in hits],y=sum(ds[1])/2,z=sum(ds[2])/2,xLow=ds[0][0],xHigh=ds[0][1]));mark(s,'integrated','Complete source rhythm and root/inversion-bass degrees in existing shared layer consumer; no chord-change phase reset.',[rid])
for r in records:
 source=next(t for t in D[r['category']]if t['id']==r['id'])
 r['source_file']='JG_Vokabular.json';r['musical_requirements']={k:source[k]for k in ('roles','kern','rule','harm','func','params','pre','rules','continuations')if k in source}
layer_limits={
1:'Independent harmony/bass/AR consumers coexist where individually valid; no mandatory three-idea rotation or full Patton combination-memory plan.',
2:'H034 plus exact Q022 uses separate scoped permissions; H037 register contradiction and the prescribed TU live echo remain deferred.',
3:'Held harmony and sparse TU exist; H030 limited raising and nonmetric event-field scheduling are not newly activated.',
4:'H002 uses an independent physical pedal and bound common tones; GS remains optional. No obligatory model orchestration.',
5:'Independent periods exist; complete row authorization and pause-triggered long-term transposition drift remain missing.',
6:'H039 preserves the separate F# pedal and base; H059 voicing conflict and globally exclusive one-foreign-element plan remain deferred.',
7:'Common played-note history exists; source-scoped cross-role octave/diminution/third echo chain is not activated from fixed study notes.',
8:'Registered bass/rhythm cells keep their periods; H015 conflict and a guaranteed complete five-role action combination remain deferred.',
9:'Ritual harmony and compatible slow bass/monophonic sources are available; no mandatory bass or imitation choir is introduced.',
10:'H042/H054/H055 preserve explicit upper holds and can play without HM; listed GS/bass sources still require independent suitability.',
11:'H024/H068 and compatible Q019 are available; H005 fractional duration and the optional full layer combination are not forced.',
12:'H047/H048 additive fields exist; remembered freely timed pulse/nonpulse state-block alternation is not implemented.',
13:'Quiet sequence and sparse harmonic sources can coexist; no compulsory pulse or new universal low-intensity timing rule.',
14:'Independent layer and Q periods reuse shared consumers; the full electronic/lyrical combination is not a fixed scene script.',
15:'H031 physical middle hold and explicit independent pedal exist; source-specific TU remains optional and must pass its own context.',
16:'Slow weighted bass/rhythm and choral harmonic sources exist; no rule globally equates intensity with density or imposes the full model.',
17:'H047/H048 add voices without reattacking held tones; H046 nine-voice polyphony and guaranteed model-wide pedal/event distribution remain deferred.',
18:'H032 held upper voice exists; long GS-only M031 exceeds the current short GS motif contract and is not silently moved to HM.'}
operation_limits={
1:'Shared TU/GS material memory and recurrence exist; arbitrary 16-64+ bar cross-role recall is not added.',
2:'Shared harmonic motif adaptation exists; scoped foreign permissions stay attached to the source and do not authorize arbitrary reinterpretation.',
3:'Pause-qualified bounded row transposition and retained drift state are not implemented; no mandatory ascending spiral.',
4:'A finite capped raising/return state is missing; H030 is not substituted by an endlessly repeating rise.',
5:'H047/H048 physical additive harmony exists; general phrase-by-phrase motif/role additive reveal is not a new P1 operation.',
6:'Existing shared motif rhythm/fragment transformations remain; no new universal 1/2 or 2/3 diminution of all Goldsmith sources.',
7:'Independent fixed periods exist; contraction/extension needs explicit valid source and target cycles and an event/return policy.',
8:'Existing shared layer-cycle and motif pauses/reentry remain; no guaranteed global 2-16 bar role gap or forced transposition.',
9:'Free pulse/nonpulse blocks require an explicit remembered state transition; not simulated by mandatory fixed alternation.',
10:'Scoped layers can coexist; a remembered two-idea exposition/fusion operation with minimum historical interval is not implemented.',
11:'Shared played-note echo history exists; Goldsmith-specific authorized cross-role transformations remain deferred, never faked by reference pitches.',
12:'Existing independent layer-cycle admission is reused; no full remembered thematic-role rotation or fixed activity quota.',
13:'No full harmony/role/motif snapshot-return memory; stable XYZ still develops through existing harmony/figure/recurrence selection.',
14:'Existing held harmonies and long independent pedals support stasis; no mandatory jitter/velocity perturbation or whole-state freeze added.',
15:'H034/Q022 can enter/leave using existing complete-cycle admission; no general timed one-foreign-layer contamination state machine.',
16:'Registered compatible periods remain scene-relative across chords; no global reset to force phase convergence.'}
for k in ['layers','development','studies']:
 for source in D[k]:
  n=int(source['id'][-3:])
  if k=='studies':
   refs=sorted(set(re.findall(r'JG-(?:H|R|B|Q|TU|M|P|E)-\d{3}',json.dumps(source,ensure_ascii=False))))
   note='Canonical reference study with '+str(len(refs))+' linked sources; source contracts are assessed individually. The written study timeline is not imported as a compulsory live scene. References: '+', '.join(refs)
  else:note=(layer_limits if k=='layers'else operation_limits)[n]
  mark(source,'reference_study'if k=='studies'else 'reference_operation',note)

for r in records:
 source=next(t for t in D[r['category']]if t['id']==r['id'])
 if r['id']=='JG-B-001':r.update(status='available_shared_not_activated',reason='Independent held pedal is available and used by explicit harmonic bindings; the separate four-bar optional-reattack B001 source is not automatically scheduled.')
 if r['status']in ('integrated','partially_integrated','available_shared_not_activated'):
  direct=r['category']=='harmony'and not source.get('authorized')and not any(c['held_from_previous']for c in source.get('chords',[]))
  r['capability_assessment']='direct'if direct else 'existing_shared_capabilities'
 elif r['status']in ('reference_operation','reference_study'):r['capability_assessment']='reference_or_operation'
 elif r['status']=='instrument_deferred':r['capability_assessment']='instrument_dependent_or_deferred'
 elif r['status']=='clarification_required':r['capability_assessment']='specification_required'
 else:r['capability_assessment']='shared_extension_required'
 r['stage']='registered_projection'if r['runtime']else 'not_activated'
# Stable additive fields H047/H048 use explicitly validated singleton chords.
# No additional pitch or chord colour is inferred.
profile=dict(id=goldsmithProfileId,symbol='jerryGoldsmith',name='Jerry Goldsmith',harmony_selection_only=False,weights=[],score_pool=[t['id']for h,t in harmonies])
prof['profiles'].append(profile)
prof['profiles'].sort(key=lambda p:p['id'])
# Runtime header: only POD/static immutable data. No parser or validation in processBlock.
header='// Generated offline by scripts/build_goldsmith.py. Originals remain immutable.\n#pragma once\n#include "LayerPlan.h"\n#include "AuthoredMotifSource.h"\nnamespace stromscore::composition::goldsmith {\n'
header+='inline constexpr HarmonicLayerBinding harmonies[]={\n'
for b in bindings:header+='{'+str(b['harmony'])+','+str(b['source'])+','+str(b['pedal'])+','+str(b['high'])+',-1,0,{},false,0,{},'+str(b['bass_register'])+',{'+','.join(map(str,b['bass']))+'},'+str(b['bass_mode'])+','+str(b['source']in (47,48)).lower()+'},\n'
header+='};\ninline constexpr FigureHarmonyBinding sequenceHarmonies[]={\n'+''.join('{'+str(b['harmony'])+',false,'+str(b['bass_mode']==1).lower()+',true},\n'for b in bindings)+'};\n'
header+='inline constexpr LayerFigure figures[]={\n'
for f in figures:
 header+='[]{LayerFigure s;s.id='+str(f['id'])+';s.reference='+json.dumps(f['source'])+';s.part=FigurePart::'+f['part']+';s.period=Tick{'+str(f['period'])+'};s.count='+str(len(f['events']))+';s.y='+str(f['y'])+'f;s.z='+str(f['z'])+'f;s.xLow='+str(float(f['xLow']))+'f;s.xHigh='+str(float(f['xHigh']))+'f;'
 for i,e in enumerate(f['events']):header+='s.attacks['+str(i)+']={Tick{'+str(e['at'])+'},Tick{'+str(e['duration'])+'},'+str(e['pitch'])+','+str(e['velocity'])+',PitchReference::'+e['reference']+",{'A',-1}};"
 header+='s.bassDegrees='+str(f['source'].startswith('JG-B-')).lower()+';return s;}(),\n'
header+='};\n'
for v in seq+events+leads:
 header+='inline constexpr FigureToneContext context'+str(v['id'])+'[]={\n'+''.join('{'+str(p['harmony'])+','+str(p['slot'])+',{'+','.join(map(str,p['tones']))+'}},\n'for p in v['permissions'])+'};\n'
for name,values in [('sources',seq),('events',events),('leads',leads)]:
 header+='inline constexpr SequenceSource '+name+'[]={\n'
 for v in values:
  header+='[]{SequenceSource s;s.id='+str(v['id'])+';s.reference='+json.dumps(v['source'])+';s.tones=s.count='+str(len(v['notes']))+';s.period=Tick{'+str(v['period'])+'};s.contexts=context'+str(v['id'])+';s.contextCount='+str(len(v['permissions']))+';s.outputs='+str(v['outputs'])+';'
  for i,n in enumerate(v['notes']):header+='s.pitches['+str(i)+']='+str(n['note']-60)+";s.functions["+str(i)+"]='"+n['intent']+"';s.attacks["+str(i)+']={Tick{'+str(n['start'])+'},Tick{'+str(n['dur'])+'},'+str(n['vel'])+'};'
  for i,(a,b)in enumerate(v['domains']):header+='s.domains['+str(i)+']={'+str(a)+'f,'+str(b)+'f};s.rhythmDomains['+str(i)+']={0.f,1.f};'
  header+='return s;}(),\n'
 header+='};\n'
header+='inline constexpr AuthoredMotifSource motifs[]={\n'
for m in motifs:
 a=lambda x:'{'+','.join(map(str,x))+'}'
 ns=m['notes'];hs=(m['harmony']*2)[:2];ms=(m['melodic']*2)[:2];bs=(m['bass']*2)[:2]
 header+='{'+str(m['id'])+',4,4,'+str(m['period']//240)+','+str(len(ns))+','+','.join(str(v)+'f'for v in m['xyz'])+','+a([n['note']for n in ns])+','+a([n['start']//240 for n in ns])+','+a([n['dur']//240 for n in ns])+','+a(hs)+','+a(ms)+','+a(bs)+',true,false,false,{'+','.join("'"+n['intent']+"'"for n in ns)+'},'+a([ns[i+1]['note']if n['intent']=='V'and i+1<len(ns)else 0 for i,n in enumerate(ns)])+'},\n'
header+='};\n}\n'
for d,key,order,field in original_orders:d[key].sort(key=lambda r:order.get(r[field],len(order)))
outputs={ROOT/'Source/GoldsmithVocabulary.generated.h':header,F/'TECHNICAL_INVENTORY.json':encoded(dict(reference='e6e9ca3',records=records,counts=dict(collections.Counter(r['status']for r in records)))),F/'ERRATA.json':encoded(errata),ROOT/'data/goldsmith/vocabulary.json':encoded(dict(harmonies=[dict(source=h['id'],template=t)for h,t in harmonies],harmonic_bindings=bindings,figures=figures,sequences=seq,events=events,leads=leads,motifs=motifs))}
if '--import'in sys.argv or '--check'in sys.argv:
 for name,d in [('catalog',cat),('chord_types',shapes),('arrangements',arr),('profiles',prof),('notes',notes)]:outputs[ROOT/'data/harmony'/f'{name}.json']=encoded(d)
for p,content in outputs.items():
 if '--check'in sys.argv:assert p.read_text(encoding='utf-8')==content,'Goldsmith drift: '+p.as_posix()
 elif not p.exists() or p.read_text(encoding='utf-8')!=content:p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content,encoding='utf-8')
print('Goldsmith:',len(harmonies),'harmonies,',len(figures),'rhythm/bass consumers,',len(seq),'ordered figures,',len(events),'Tupfer,',len(leads),'leads,',len(motifs),'short memory sources')
