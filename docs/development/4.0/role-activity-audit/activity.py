"""Physical MIDI activity, gaps and transition windows; no quality target quotas."""
import csv,io,json,zipfile,collections,bisect,argparse,gzip,re
from pathlib import Path
here=Path(__file__).resolve().parent
outputs=('LF','KF','LB','KB','AR','TU','ST','GS','HM')
groups=((0,),(1,),(2,),(3,),(4,),(5,),(6,),(7,),(8,),(0,1),(2,3),(5,6),(7,8))
names=outputs+('Harmonie','Bass','Akzente','Melodische_Rollen')
rate=48000;quarter=28800;total=64*4*quarter
def read(data):
    notes=[];events=[];states=[];requests=[];adoptions=[];active={}
    for r in csv.reader(io.StringIO(data.decode())):
        if r[0]=='E':
            at,kind,ch,key,vel,o=map(int,r[1:]);events.append((at,kind,ch,key,vel,o))
            if kind:continue
            pair=ch,key
            if vel:
                assert pair not in active,(r,active.get(pair));active[pair]=(at,o,vel)
            else:
                begin,output,velocity=active.pop(pair);notes.append((begin,at,key,output,velocity))
        elif r[0]=='S':states.append(r)
        elif r[0]=='R':requests.append(tuple(map(int,r[1:])))
        elif r[0]=='C':adoptions.append(tuple(map(int,r[1:])))
    assert not active
    notes.sort()
    return notes,events,states,requests,adoptions
def union(ns,parts):
    spans=[]
    for begin,end,key,o,vel in ns:
        if o not in parts or end<=begin:continue
        if spans and begin<=spans[-1][1]:spans[-1][1]=max(spans[-1][1],end)
        else:spans.append([begin,end])
    return spans
def occupied(spans,lo,hi):return sum(max(0,min(hi,b)-max(lo,a)) for a,b in spans)
def metrics(data):
    ns,es,ss,requests,adopt=read(data)
    # Both existing probes observe every quarter/4, also during silence. Use
    # their actual rendered extent, never invent a 64-bar tail for shorter runs.
    observed=max([int(r[1]) for r in ss]+[r[0] for r in adopt],default=-1)
    end=max(max((e[0] for e in es),default=0),observed+7200 if observed>=0 else total)
    changes=[]
    if adopt:
        changes=[r[0] for i,r in enumerate(adopt) if i and r[2]!=adopt[i-1][2]]
    else:changes=[int(r[1]) for i,r in enumerate(ss) if i and r[6]!=ss[i-1][6]]
    result=[]
    for name,parts in zip(names,groups):
        spans=union(ns,parts);ons=sorted(n[0] for n in ns if n[3] in parts)
        gaps=[];cursor=0
        for a,b in spans:
            if a>cursor:gaps.append([cursor,a])
            cursor=max(cursor,b)
        if cursor<end:gaps.append([cursor,end])
        windows=[]
        for at in changes:
            pos=bisect.bisect_left(ons,at);last=ons[pos-1] if pos else None;next_=ons[pos] if pos<len(ons) else None
            covering=next(([a,b] for a,b in gaps if a<=at<b),None)
            near=[(a,b) for a,b in gaps if at<=a<at+4*quarter]
            windows.append(dict(sample=at,quarter=at/quarter,last_attack=None if last is None else last/rate,
                next_attack=None if next_ is None else next_/rate,
                next_attack_delay=None if next_ is None else (next_-at)/rate,
                pre_gate=occupied(spans,max(0,at-4*quarter),at)/min(4*quarter,at) if at else 0,
                post_gate=occupied(spans,at,min(end,at+4*quarter))/min(4*quarter,end-at) if at<end else 0,
                silence_at_entry=None if not covering else [x/rate for x in covering],
                next_gaps=[[a/rate,b/rate] for a,b in near[:3]]))
        result.append(dict(role=name,attacks=len(ons),gate=occupied(spans,0,end)/end,
            initial_silence=(spans[0][0]/rate if spans else end/rate),
            maximum_gap=max(((b-a)/rate for a,b in gaps),default=0),
            maximum_internal_gap=max(((b-a)/rate for a,b in gaps if a and b<end),default=0),
            gaps_at_least_bar=sum(b-a>=4*quarter for a,b in gaps),
            gaps_at_least_four_bars=sum(b-a>=16*quarter for a,b in gaps),
            largest_gaps=sorted(([a/rate,b/rate,(b-a)/rate] for a,b in gaps),key=lambda x:x[2],reverse=True)[:5],
            transitions=windows))
    marks=collections.defaultdict(list)
    for a,b,key,o,v in ns:
        marks[a].append((o,1));marks[b].append((o,-1))
    counts=[0]*9;last=0;textures=collections.Counter();thin=0
    for t in sorted(marks):
        mask=sum(1<<o for o in range(9) if counts[o]);textures[mask]+=t-last
        if sum(counts)==1:thin+=t-last
        for o,delta in marks[t]:counts[o]+=delta;assert counts[o]>=0
        last=t
    return dict(ledger_balanced=True,adoptions=len(changes),requests=max(0,len(requests)-1),
        one_sounding_note_fraction=thin/end,
        textures=[dict(mask=k,roles=[outputs[o] for o in range(9) if k&(1<<o)],fraction=v/end) for k,v in textures.most_common(8)],roles=result)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('output',type=Path);p.add_argument('--cases',default='.*');a=p.parse_args()
    results=[]
    with zipfile.ZipFile(a.archive) as z:
        for name in z.namelist():
            if name.endswith('.csv') and re.search(a.cases,name):results.append(dict(case=name,**metrics(z.read(name))))
    a.output.parent.mkdir(exist_ok=True,parents=True)
    if a.output.suffix=='.gz':
        with gzip.open(a.output,'wt') as f:json.dump(results,f,indent=2)
    else:a.output.write_text(json.dumps(results,indent=2)+'\n')
    print(a.archive.name,len(results),'physical activity traces')
