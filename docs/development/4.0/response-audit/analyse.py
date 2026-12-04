"""Objective MIDI/state measures; never equate a statistic with musical quality."""
import csv,io,json,zipfile,collections,statistics,math,functools,struct
from pathlib import Path
root=Path(__file__).resolve().parent;out=root/'results';names=['Neutral','Barry','Herrmann','Williams','Morricone','Dark Synth','Goldsmith','Pop/Rock']
summaries={p.name[:-13]:json.loads(p.read_text()) for p in out.glob('*_SUMMARY.json') if not p.name.startswith(('custom_','xonly_'))}
archives={name:zipfile.ZipFile(out/(name+'_RAW.zip')) for name in summaries}
@functools.lru_cache(maxsize=12)
def trace(ref,name):
 rows=list(csv.reader(io.StringIO(archives[ref].read(name+'.csv').decode())))
 states=[r for r in rows if r[0]=='S'];events=[tuple(map(int,r[1:])) for r in rows if r[0]=='E'];active={};notes=[]
 for at,kind,ch,key,vel,o in events:
  if kind:continue
  k=ch,key
  if vel:assert k not in active;active[k]=(at,o,vel)
  else:
   begin,output,velocity=active.pop(k);notes.append((begin,at,key,output,velocity))
 assert not active
 return states,events,notes
def extras(ref,name):
 ss,es,ns=trace(ref,name);changes=[int(s[1]) for i,s in enumerate(ss) if i and s[6]!=ss[i-1][6]]
 equal=common=total=0;motions=[]
 for t in changes:
  before={n[2] for n in ns if n[3] in (0,1) and n[0]<t<=n[1]};after={n[2] for n in ns if n[3] in (0,1) and n[0]<=t<n[1]}
  if before and after:total+=1;equal+=before==after;common+=len(before&after)/len(before|after)
  lb=[n[2] for n in ns if n[3] in (2,3) and n[0]<t<=n[1]];nb=[n[2] for n in ns if n[3] in (2,3) and n[0]<=t<n[1]]
  if lb and nb:motions.append(min(abs(a-b) for a in lb for b in nb))
 pc=[0.]*12
 for begin,end,key,o,vel in ns:
  if o in (0,1):pc[key%12]+=end-begin
 scale=sum(pc) or 1
 return dict(slot0=sum(s[7]=='0' for s in ss)/len(ss),root0=sum(s[8]=='0' for s in ss)/len(ss),
  retained_outside_pool=sum(float(s[12])+1e-5<float(s[13]) for s in ss)/len(ss),
  equal_sounding_pad_at_id_change=equal/total if total else None,mean_pad_key_jaccard=common/total if total else None,measured_pad_changes=total,
  median_bass_motion=statistics.median(motions) if motions else None,pad_pc_distribution=[x/scale for x in pc])
tables=[];extra={}
for ref,data in summaries.items():
 for x in data:
  if x['grid'] or x['scenario'] not in (0,3,4,5,6,9,10):continue
  e=extras(ref,x['case']);extra[ref,x['case']]=e
 for style in range(8):
  for scenario in (0,3,4,5,6,9,10):
   cases=[x for x in data if x['style']==style and x['scenario']==scenario and x['grid']==0]
   if not cases:continue
   row=dict(reference=ref,style=style,scenario=scenario,seeds=len(cases))
   for key in ('unique_ids','unique_sequences','unique_chords','unique_masks','harmony_changes','chord_changes','median_candidates'):
    row[key]=statistics.median(x[key] for x in cases)
   for key in ('slot0','root0','retained_outside_pool','equal_sounding_pad_at_id_change','mean_pad_key_jaccard','median_bass_motion'):
    vals=[extra[ref,x['case']][key] for x in cases if extra[ref,x['case']][key] is not None];row[key]=statistics.median(vals) if vals else None
   row['note_ons']=[statistics.median(x['roles'][o]['note_ons'] for x in cases) for o in range(9)]
   row['max_gates']=[max(x['roles'][o]['max_gate'] for x in cases) for o in range(9)]
   tables.append(row)
(out/'COMPARISON_TABLES.json').write_text(json.dumps(tables,indent=2)+'\n')
# Paired unchanged-input controls; exact MIDI payloads, with and without velocity.
reactions=[]
current={x['case']:x for x in summaries['current']}
def eventmap(events,velocity):
 result=collections.defaultdict(list)
 for at,kind,ch,key,vel,o in events:
  if at<504000 or kind:continue
  result[at].append((ch,key,vel if velocity else int(vel>0),o))
 return {t:sorted(es) for t,es in result.items()}
for x in summaries['current']:
 if x['scenario'] not in (1,2,3,4):continue
 name=x['case'];control=name.replace('-c'+str(x['scenario'])+'-','-c'+str(100+x['scenario'])+'-')
 ss,es,ns=trace('current',name);cs,ce,cn=trace('current',control)
 assert [e for e in es if e[0]<504000]==[e for e in ce if e[0]<504000]
 row={k:x[k] for k in ('case','style','seed','scenario','grid')}
 for velocity in (True,False):
  a,b=eventmap(es,velocity),eventmap(ce,velocity);times=sorted(set(a)|set(b));first=next((t for t in times if a.get(t)!=b.get(t)),None)
  row['first_'+('any' if velocity else 'note_gate')+'_difference_seconds']=None if first is None else (first-504000)/48000
 cstate={int(s[1]):s for s in cs}
 for fields,label in [((6,),'id'),((8,9),'chord'),((10,),'mask')]:
  first=next((int(s[1]) for s in ss if int(s[1])>=504000 and int(s[1]) in cstate and tuple(s[i] for i in fields)!=tuple(cstate[int(s[1])][i] for i in fields)),None)
  row['first_'+label+'_difference_seconds']=None if first is None else (first-504000)/48000
 row['old_foreground_gate_after_request']=max(((end-504000)/48000 for begin,end,key,o,vel in ns if o in(7,8) and begin<504000<end),default=0)
 reactions.append(row)
(out/'REACTION_PAIRS.json').write_text(json.dumps(reactions,indent=2)+'\n')
ablations=[]
for ref,data in summaries.items():
 if ref in ('current','v3','preauto','auto06','pre15'):continue
 for x in data:
  baseline=x['case'].rsplit('-m',1)[0]+'-m0';base=current[baseline]
  ablations.append(dict(reference=ref,case=x['case'],style=x['style'],seed=x['seed'],scenario=x['scenario'],
   exact_events_equal=x['events_sha256']==base['events_sha256'],harmonic_timeline_equal=x['harmonic_timeline']==base['harmonic_timeline'],
   harmony_changes_before=base['harmony_changes'],harmony_changes_after=x['harmony_changes'],chords_before=base['unique_chords'],chords_after=x['unique_chords'],
   note_ons_before=[r['note_ons'] for r in base['roles']],note_ons_after=[r['note_ons'] for r in x['roles']]))
(out/'ABLATIONS.json').write_text(json.dumps(ablations,indent=2)+'\n')
cat=list(csv.DictReader((out/'XYZ_CANDIDATES.csv').open()));catalog=[]
for style in range(8):
 rs=[r for r in cat if int(r['style'])==style]
 catalog.append(dict(style=style,points=len(rs),one_candidate=sum(int(r['candidates'])==1 for r in rs),median_candidates=statistics.median(int(r['candidates']) for r in rs),one_first_chord=sum(int(r['distinct_first_chords'])==1 for r in rs),one_first_root=sum(int(r['distinct_roots'])==1 for r in rs),nearest_distance_max=max(float(r['nearest_distance']) for r in rs)))
(out/'CATALOG_COVERAGE.json').write_text(json.dumps(catalog,indent=2)+'\n')
def js(a,b):
 def kl(p,q):return sum(x*math.log2(x/y) for x,y in zip(p,q) if x and y)
 m=[(x+y)/2 for x,y in zip(a,b)];return (kl(a,m)+kl(b,m))/2
similarity=[]
for ref in ('v3','preauto','auto06','pre15','current'):
 if ref not in summaries:continue
 for scenario in (0,3,4,5,6,9,10):
  scores=[]
  for seed in (0,7,23):
   a=extra[ref,f's1-r{seed}-c{scenario}-g0-m0']['pad_pc_distribution'];b=extra[ref,f's3-r{seed}-c{scenario}-g0-m0']['pad_pc_distribution'];scores.append(js(a,b))
  similarity.append(dict(reference=ref,scenario=scenario,pad_pc_js_median=statistics.median(scores)))
(out/'BARRY_WILLIAMS.json').write_text(json.dumps(similarity,indent=2)+'\n')
print('Static/fast selected measures:')
for x in tables:
 if x['reference'] in ('v3','preauto','auto06','pre15','current') and x['style'] in (1,3) and x['scenario'] in (0,6):print(x['reference'],names[x['style']],x['scenario'],'ids/chords',x['unique_ids'],x['unique_chords'],'slot0/root0',round(x['slot0'],3),round(x['root0'],3),'same_pad',x['equal_sounding_pad_at_id_change'])
print('Candidate cover:',catalog)
print('Ablations:',{ref:dict(cases=len(rs),events_equal=sum(x['exact_events_equal'] for x in rs),harmony_equal=sum(x['harmonic_timeline_equal'] for x in rs)) for ref in sorted({x['reference'] for x in ablations}) if (rs:=[x for x in ablations if x['reference']==ref])})
print('All outputs:',len(tables),'rows;',len(reactions),'paired reactions;',len(ablations),'ablations')
