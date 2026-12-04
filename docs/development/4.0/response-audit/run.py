"""Bounded reproducible MIDI investigation, no product changes or CI dispatch."""
import argparse,subprocess,csv,io,json,zipfile,time,hashlib,statistics,collections
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('probe');p.add_argument('name');p.add_argument('--cohort',choices=['full','history','ablation'],default='full');p.add_argument('--mode',type=int,default=0);p.add_argument('--scenarios');p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(exist_ok=True,parents=True)
def metrics(raw):
 es=[];ss=[];active={};intervals=[];bad=[]
 for row in csv.reader(io.StringIO(raw.decode())):
  if row[0]=='E':
   at,kind,ch,key,vel,o=map(int,row[1:]);e=(at,kind,ch,key,vel,o);es.append(e)
   if kind:continue
   k=ch,key
   if vel:
    if k in active:bad.append(('double',e))
    active[k]=(at,o,vel)
   else:
    if k not in active:bad.append(('unmatched',e));continue
    begin,output,velocity=active.pop(k);intervals.append((begin,at,key,output,velocity))
  else:
   assert row[0]=='S' and len(row)==26,(len(row),row)
   s=dict(sample=int(row[1]),profile=int(row[2]),x=float(row[3]),y=float(row[4]),z=float(row[5]),harmony=int(row[6]),chord=int(row[7]),root=int(row[8]),type=int(row[9]),mask=int(row[10]),candidates=int(row[11]),fit=float(row[12]),pool_ratio=float(row[13]),still=int(row[14]),gs_id=int(row[15]),gs_count=int(row[16]),gs_active=int(row[17]),gs_begin=int(row[18]),gs_end=int(row[19]),hm_id=int(row[20]),hm_count=int(row[21]),hm_active=int(row[22]),hm_begin=int(row[23]),hm_end=int(row[24]),content=row[25]);ss.append(s)
 assert not active and not bad,(len(active),bad[:3])
 changes=[s for i,s in enumerate(ss) if i and s['harmony']!=ss[i-1]['harmony']]
 chords=[s for i,s in enumerate(ss) if i and (s['root'],s['type'])!=(ss[i-1]['root'],ss[i-1]['type'])]
 role=[]
 for o in range(9):
  ns=[n for n in intervals if n[3]==o];times=sorted((s['sample'] for s in changes));held=[]
  for begin,end,key,output,velocity in ns:
   count=sum(begin<t<end for t in times)
   if count:held.append(dict(note=key,start=begin/48000,end=end/48000,changes=count))
  ordered=sorted(ns);contour=[b[2]-x[2] for x,b in zip(ordered,ordered[1:])]
  pitches=[n[2] for n in ns];lengths=[(n[1]-n[0])/48000 for n in ns]
  role.append(dict(note_ons=len(ns),unique_notes=len(set(pitches)),unique_pcs=len({n%12 for n in pitches}),mean_gate=statistics.mean(lengths) if lengths else 0,max_gate=max(lengths,default=0),min_pitch=min(pitches,default=None),max_pitch=max(pitches,default=None),contour_counts=dict(collections.Counter(contour)),held_material_changes=len(held),held_multiple_changes=sum(x['changes']>1 for x in held),held_examples=sorted(held,key=lambda x:x['end']-x['start'],reverse=True)[:3]))
 result=dict(events_sha256=hashlib.sha256('\n'.join(map(str,es)).encode()).hexdigest(),notes=sum(r['note_ons'] for r in role),ledger_balanced=True,unique_ids=len({s['harmony'] for s in ss}),unique_sequences=len({s['content'] for s in ss}),unique_chords=len({(s['root'],s['type']) for s in ss}),unique_masks=len({s['mask'] for s in ss}),harmony_changes=len(changes),chord_changes=len(chords),minimum_candidates=min(s['candidates'] for s in ss),median_candidates=statistics.median(s['candidates'] for s in ss),mean_fit=statistics.mean(s['fit'] for s in ss),roles=role,selected_ids=dict(collections.Counter(s['harmony'] for s in ss)),harmonic_timeline=[{k:s[k] for k in ('sample','harmony','root','type','mask','content')} for i,s in enumerate(ss) if not i or (s['harmony'],s['root'],s['type'],s['mask'])!=(ss[i-1]['harmony'],ss[i-1]['root'],ss[i-1]['type'],ss[i-1]['mask'])],motifs={voice:[dict(identity=k,count=c) for k,c in sorted({(s[voice+'_id'],s[voice+'_count']) for s in ss if s[voice+'_id']})] for voice in ('gs','hm')})
 if ss:
  request=504000;first=next((s for s in changes if s['sample']>=request),None);result['first_later_harmony_seconds']=None if not first else (first['sample']-request)/48000
 return result,es
cases=[]
for style in range(8):
 for seed in (0,7,23):
  scenarios=tuple(map(int,a.scenarios.split(','))) if a.scenarios else range(11) if a.cohort=='full' else (0,3,4,5,6,9,10)
  if a.cohort=='ablation':
   if style not in (0,1,2,3,5,6):continue
   scenarios=(0,3,4,5,6)
  for scenario in scenarios:cases.append((style,seed,scenario,0,a.mode))
  controls=() if a.scenarios else (101,102,103,104) if a.cohort=='full' else (103,104)
  for scenario in controls:cases.append((style,seed,scenario,0,a.mode))
  if a.cohort=='full' and not a.scenarios:
   for grid in (1,2,3):
    for scenario in (3,4,5,7,103,104):cases.append((style,seed,scenario,grid,a.mode))
results=[];start=time.monotonic()
with zipfile.ZipFile(a.output/(a.name+'_RAW.zip'),'w',zipfile.ZIP_DEFLATED) as z:
 for i,(style,seed,scenario,grid,mode) in enumerate(cases):
  name=f's{style}-r{seed}-c{scenario}-g{grid}-m{mode}'
  raw=subprocess.check_output([a.probe,str(style),str(seed),str(scenario),str(grid),str(mode),'64'])
  data,_=metrics(raw);data.update(case=name,style=style,seed=seed,scenario=scenario,grid=grid,mode=mode,bars=64);results.append(data);z.writestr(name+'.csv',raw)
  if (i+1)%24==0:print(a.name,i+1,'/',len(cases),round(time.monotonic()-start,1),'seconds',flush=True)
(a.output/(a.name+'_SUMMARY.json')).write_text(json.dumps(results,indent=2)+'\n')
print(a.name,'completed',len(results),'balanced renders',round(time.monotonic()-start,1),'seconds',flush=True)
