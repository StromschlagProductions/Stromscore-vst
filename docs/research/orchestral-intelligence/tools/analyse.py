"""MIDI evidence, not acoustic judgement. All thresholds below are analysis windows, never engine rules."""
from pathlib import Path
import gzip,csv,json,collections,statistics,bisect,itertools,hashlib
ROOT=Path(__file__).resolve().parents[4];OUT=ROOT/'docs/research/orchestral-intelligence';M=OUT/'measurements'
roles={1:'LF',2:'KF',3:'LB',4:'KB',5:'AR',6:'TU',7:'ST',8:'GS',9:'HM',11:'PIANO',12:'HORNS',13:'TRUMPETS',14:'LOW_BRASS'}
def union(a):
 r=[]
 for lo,hi in sorted(a):
  if hi<=lo:continue
  if r and lo<=r[-1][1]:r[-1][1]=max(r[-1][1],hi)
  else:r.append([lo,hi])
 return r
def summarize(notes,total):
 result={}
 for ch,role in roles.items():
  n=[x for x in notes if x['ch']==ch];active=union([(v['at'],v['end'])for v in n]);last=0;silences=[]
  for lo,hi in active:silences.append(lo-last);last=hi
  silences.append(total-last)
  onset=collections.Counter(v['at']for v in n);mono=[(at,next(v['pitch']for v in n if v['at']==at))for at,k in sorted(onset.items())if k==1];leaps=[b[1]-a[1]for a,b in zip(mono,mono[1:])]
  result[role]={'attacks':len(n),'onsets':len(onset),'pitch_min':min((x['pitch']for x in n),default=None),'pitch_max':max((x['pitch']for x in n),default=None),'unique_pitches':len({v['pitch']for v in n}),'velocity_min':min((v['velocity']for v in n),default=None),'velocity_max':max((v['velocity']for v in n),default=None),'max_gate_quarters':max(((v['end']-v['at'])/28800 for v in n),default=0),'median_gate_quarters':statistics.median((v['end']-v['at'])/28800 for v in n)if n else None,'sounding_fraction':sum(hi-lo for lo,hi in active)/total,'longest_silence_bars':max(silences)/115200,'max_single_onset_leap':max(map(abs,leaps),default=0),'repeated_single_onsets':sum(x==0 for x in leaps),'single_onset_intervals':len(leaps),'zero_gates':sum(v['end']<=v['at']for v in n)}
 return result
allresults=[];candidates=[];episodes=[];ccsummaries=[];excerpts=[]
for index,name in enumerate(json.loads((M/'cases.json').read_text())):
 d=M/name;meta=json.loads((d/'meta.json').read_text());states=[json.loads(line)for line in gzip.open(d/'states.jsonl.gz','rt')];ticks=[s['q']*28800 for s in states];open_notes={};notes=[];technical=[];cc=collections.defaultdict(list);errors=[]
 with gzip.open(d/'events.csv.gz','rt')as f:
  for e in csv.DictReader(f):
   at,status,key,value=map(int,[e['sample'],e['status'],e['note'],e['value']]);ch=(status&15)+1;kind=status&240
   if kind==176:cc[ch,key].append((at,value));continue
   if kind not in[128,144]:continue
   on=kind==144 and value>0;is_technical=ch in[12,13,14]and key<=6
   if is_technical:
    if on:technical.append({'at':at,'ch':ch,'key':key,'velocity':value})
    # Technical ownership is checked separately in the common ledger below.
   k=ch,key
   if on:
    if k in open_notes:errors.append(['duplicate',at,ch,key])
    open_notes[k]={'at':at,'ch':ch,'pitch':key,'velocity':value,'technical':is_technical}
   else:
    n=open_notes.pop(k,None)
    if n is None:errors.append(['orphan_off',at,ch,key]);continue
    n['end']=at
    if not n['technical']:notes.append(n)
 errors.extend(['dangling',v['at'],v['ch'],v['pitch']]for v in open_notes.values());notes.sort(key=lambda n:(n['at'],n['ch'],n['pitch']));total=meta['bars']*115200
 material=collections.defaultdict(set);planned=collections.defaultdict(set);harmonies=set();source_styles=set()
 for s in states:
  h=s['harmony'];
  if h['valid']:harmonies.add((h['templateId'],h['chordIndex']));
  source_styles.add(s['performed']['sourceStyle'])
  for r in s['roles']+s['colours']:
   if r['attacks']and r['heard']['kind']:material[r['output']].add((r['heard']['kind'],r['heard']['id']))
   if r['planned']['kind']:planned[r['output']].add((r['planned']['kind'],r['planned']['id']))
 stats=summarize(notes,total)
 # Actual simultaneous exact-pitch role doubling at quarter snapshots.
 snapshots=[]
 for q in range(meta['bars']*4):
  at=q*28800;sounding=[n for n in notes if n['at']<=at<n['end']and n['ch']!=7];by_pitch=collections.defaultdict(list)
  for n in sounding:by_pitch[n['pitch']].append(roles.get(n['ch'],str(n['ch'])))
  duplicates=[{'pitch':p,'roles':sorted(set(r))}for p,r in by_pitch.items()if len(set(r))>=3]
  if duplicates:snapshots.append({'q':q,'duplicates':duplicates,'harmony':states[min(q,len(states)-1)]['harmony']})
 if snapshots:
  candidates.append({'case':name,'style':meta['style'],'type':'three-role exact-pitch doubling (musical assessment required)','snapshots':snapshots[:8]})
 # Note episodes separated by at least two quarters of silence; not asserted to be semantic motifs.
 for ch in [8,9]:
  lane=sorted([n for n in notes if n['ch']==ch],key=lambda n:n['at']);parts=[]
  for n in lane:
   if not parts or n['at']-max(v['end']for v in parts[-1])>=2*28800:parts.append([])
   parts[-1].append(n)
  for part in parts:
   start=part[0]['at'];origin=part[0]['pitch'];position=max(0,bisect.bisect_right(ticks,start)-1);st=states[position];ref=next(r['heard']for r in st['roles']if r['output']==roles[ch])
   signature=[(round((n['at']-start)/30),n['pitch']-origin,round((n['end']-n['at'])/30))for n in part]
   episodes.append({'case':name,'style':meta['style'],'role':roles[ch],'q':start/28800,'notes':len(part),'pitches':[n['pitch']for n in part],'at_q':[round((n['at']-start)/28800,5)for n in part],'gates_q':[round((n['end']-n['at'])/28800,5)for n in part],'heard_snapshot_before_start':ref,'signature':hashlib.sha256(json.dumps(signature).encode()).hexdigest()[:16]})
 for (ch,controller),events in cc.items():
  if controller not in[1,11]:continue
  speeds=[abs(b[1]-a[1])/((b[0]-a[0])/48000)for a,b in zip(events,events[1:])if b[0]>a[0]]
  ccsummaries.append({'case':name,'role':roles.get(ch,str(ch)),'cc':controller,'events':len(events),'min':min(v for _,v in events),'max':max(v for _,v in events),'first':events[0][1],'last':events[-1][1],'median_speed_per_second':statistics.median(speeds)if speeds else 0,'max_speed_per_second':max(speeds,default=0)})
 # Save complete explicit sequences for the central static and long-form examples.
 if meta['path']==2 and meta['z']==.5 and meta['seed']==23:
  for ch in [1,3,5,8,9,11,12,13,14]:
   lane=[n for n in notes if n['ch']==ch][:16]
   if lane:excerpts.append({'case':name,'style':meta['style'],'role':roles[ch],'notes':[{'q':n['at']/28800,'pitch':n['pitch'],'velocity':n['velocity'],'gate_q':(n['end']-n['at'])/28800,'harmony':states[max(0,bisect.bisect_right(ticks,n['at'])-1)]['harmony']}for n in lane]})
 allresults.append({**meta,'roles':stats,'technical':dict(collections.Counter(f"{v['ch']}:{v['key']}"for v in technical)),'errors':errors,'harmonies':sorted(harmonies),'source_styles':sorted(source_styles),'heard_material':{k:sorted(v)for k,v in material.items()},'planned_material':{k:sorted(v)for k,v in planned.items()}})
 if index%48==0:print(index+1,'analysed',flush=True)
for name,data in [('CASE_RESULTS.json',allresults),('NOTE_EXAMPLES.json',excerpts),('EPISODES.json',episodes),('CC_SUMMARY.json',ccsummaries),('DOUBLING_EXAMPLES.json',candidates)]:
 (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
fields=['case','style','path','z','seed','bars','jam','role','attacks','onsets','pitch_min','pitch_max','velocity_min','velocity_max','max_gate_quarters','median_gate_quarters','sounding_fraction','longest_silence_bars','max_single_onset_leap','zero_gates']
with(OUT/'ROLE_METRICS.csv').open('w',newline='',encoding='utf-8')as f:
 w=csv.DictWriter(f,fields);w.writeheader()
 for r in allresults:
  for role,s in r['roles'].items():w.writerow({**{k:r[k]for k in ['case','style','path','z','seed','bars','jam']},'role':role,**{k:s[k]for k in fields if k in s}})
print('cases',len(allresults),'ledger errors',sum(len(r['errors'])for r in allresults),'episodes',len(episodes),'CC summaries',len(ccsummaries))
