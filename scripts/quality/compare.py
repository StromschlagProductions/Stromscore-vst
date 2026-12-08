#!/usr/bin/env python3
from pathlib import Path
import subprocess,csv,json,sys,collections,statistics
exe,out=sys.argv[1:];out=Path(out);out.mkdir(parents=True,exist_ok=True);summary=[]
for profile in [1,3,6,8,9,11]:
 for path in [0,1,2,3,5]:
  for seed in [7,23]:
   for mode in ([0,1,2]if profile in [8,9,11]and path==1 and seed==23 else[0]):
    p=out/f'p{profile}-w{path}-s{seed}-m{mode}';subprocess.run([exe,str(profile),str(path),str(seed),str(mode),'64',str(p)],check=True,stdout=subprocess.DEVNULL)
    st=list(csv.DictReader(open(str(p)+'-state.csv')));ev=list(csv.DictReader(open(str(p)+'-events.csv')));notes=[e for e in ev if e['type']=='0'and int(e['velocity'])>0];ons=collections.Counter(int(e['out'])for e in notes)
    thoughts=[];last=None;resets=0;later=0;families=[];swaps=0
    for s in st:
     h=int(s['harmony']);slot=int(s['slot']);o=int(s['origin']);key=(h,o)
     if key!=last:
      if thoughts:thoughts[-1]['end']=float(s['q'])
      thoughts.append(dict(at=float(s['q']),h=h,slot=slot,end=256));resets+=slot==0;last=key
     later+=slot>0
     sources=tuple(int(s[f'source{i}']) for i in [0,1,2,3,4,5]);fam=set((a//10)%100 for a in sources if a and a<123000)
     families.append(len(fam));swaps+=bool(len(families)>1 and sources!=previous);previous=sources
    jumps=[]
    for o in [2,3]:
     pitches=[int(e['note'])for e in notes if int(e['out'])==o];jumps.extend(abs(a-b)for a,b in zip(pitches,pitches[1:]))
    row=dict(profile=profile,path=path,seed=seed,mode=mode,note_ons=dict(ons),harmonies=len({t['h']for t in thoughts}),entries=len(thoughts),first_slot_entries=resets,later_slot_fraction=later/len(st),mean_thought_q=statistics.mean(t['end']-t['at']for t in thoughts),min_thought_q=min(t['end']-t['at']for t in thoughts),mean_simultaneous_rhythm_families=statistics.mean(families),max_rhythm_families=max(families),figure_changes=swaps,bass_leaps_gt_octave=sum(d>12 for d in jumps),max_bass_leap=max(jumps,default=0),thoughts=thoughts)
    summary.append(row);(out/'SUMMARY.json').write_text(json.dumps(summary,indent=2));print(profile,path,seed,mode,row['entries'],row['first_slot_entries'],ons,flush=True)
