"""Reproducible CC study. Requires mido==1.3.3; never supplies missing controllers.
Input files stay outside git. All CC values are MIDI step-hold observations.
Note analyses conservatively exclude pitch<36 (keyswitch register); raw counts
and every controller event are retained. Tracks are separate patch destinations.
"""
from pathlib import Path
import argparse, bisect, collections, csv, hashlib, json, math, statistics
import mido

def quantiles(items):
    xs=sorted(v for v in items if v is not None)
    if not xs:return None
    def q(p):
        a=(len(xs)-1)*p;i=int(a);return round(xs[i]+(xs[min(i+1,len(xs)-1)]-xs[i])*(a-i),6)
    return dict(n=len(xs),min=xs[0],p05=q(.05),p25=q(.25),median=q(.5),p75=q(.75),p95=q(.95),max=xs[-1])

def weighted(items):
    items=sorted((v,w) for v,w in items if w>0)
    if not items:return None
    total=sum(w for _,w in items)
    def q(p):
        a=0
        for v,w in items:
            a+=w
            if a>=p*total:return v
        return items[-1][0]
    return dict(seconds=round(total,6),mean=round(sum(v*w for v,w in items)/total,6),min=items[0][0],p05=q(.05),p25=q(.25),median=q(.5),p75=q(.75),p95=q(.95),max=items[-1][0])

def pearson(rows):
    if len(rows)<3:return None
    total=sum(w for x,y,w in rows);mx=sum(x*w for x,y,w in rows)/total;my=sum(y*w for x,y,w in rows)/total
    vx=sum((x-mx)**2*w for x,y,w in rows);vy=sum((y-my)**2*w for x,y,w in rows)
    return round(sum((x-mx)*(y-my)*w for x,y,w in rows)/math.sqrt(vx*vy),6) if vx>1e-8 and vy>1e-8 else None

def merge(intervals):
    result=[]
    for a,b in sorted(intervals):
        if b<=a:continue
        if result and a<=result[-1][1]:result[-1]=(result[-1][0],max(result[-1][1],b))
        else:result.append((a,b))
    return result

def analyze(path):
    midi=mido.MidiFile(path);ppq=midi.ticks_per_beat
    if midi.type==2 or ppq<=0:raise ValueError('Only tempo-mapped type 0/1 PPQ files supported')
    tracks=[];tempos=[];end=0
    for ti,track in enumerate(midi.tracks):
        tick=0;events=[]
        for order,msg in enumerate(track):
            tick+=msg.time;events.append((tick,order,msg))
            if msg.type=='set_tempo':tempos.append((tick,ti,order,msg.tempo))
        tracks.append((track.name,events));end=max(end,tick)
    tempo_ticks=[0];tempo_secs=[0.];tempo_values=[500000]
    for tick,_,_,tempo in sorted(tempos):
        if tick==tempo_ticks[-1]:tempo_values[-1]=tempo
        else:
            tempo_secs.append(tempo_secs[-1]+(tick-tempo_ticks[-1])*tempo_values[-1]/ppq/1e6);tempo_ticks.append(tick);tempo_values.append(tempo)
    def sec(tick):
        i=bisect.bisect_right(tempo_ticks,tick)-1
        return tempo_secs[i]+(tick-tempo_ticks[i])*tempo_values[i]/ppq/1e6
    result=dict(file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),format=midi.type,ppq=ppq,container_end_quarters=end/ppq,container_duration_seconds=sec(end),tempo_events=len(tempos),tracks=[])
    note_rows=[];arc_rows=[];phrase_rows=[];traces=[]
    for ti,(name,events) in enumerate(tracks):
        bychannel=collections.defaultdict(list)
        for tick,order,msg in events:
            if not msg.is_meta:bychannel[msg.channel].append((tick,order,msg))
        for channel,es in bychannel.items():
            cc=collections.defaultdict(list);active=collections.defaultdict(collections.deque);notes=[];unmatched=0;raw=0;low=0
            for tick,order,msg in es:
                if msg.type=='control_change':cc[msg.control].append((tick,order,msg.value))
                if msg.type=='note_on' and msg.velocity:
                    raw+=1
                    if msg.note<36:low+=1;continue
                    active[msg.note].append((tick,order,msg.velocity))
                elif msg.type=='note_off' or msg.type=='note_on' and not msg.velocity:
                    if msg.note<36:continue
                    if active[msg.note]:
                        start,ordinal,v=active[msg.note].popleft()
                        if tick>start:notes.append(dict(start=start,end=tick,order=ordinal,end_order=order,pitch=msg.note,velocity=v))
                    else:unmatched+=1
            dangling=sum(map(len,active.values()));notes.sort(key=lambda n:(n['start'],n['order']))
            if not raw and not cc:continue
            row=dict(track=ti,name=name,channel=channel+1,note_ons_raw=raw,note_ons_below36_excluded=low,paired_notes=len(notes),unmatched_offs=unmatched,dangling_ons=dangling,controller_counts={str(k):len(v) for k,v in sorted(cc.items())},controllers={})
            gates=merge((n['start'],n['end']) for n in notes)
            row['note_duration_quarters']=quantiles((n['end']-n['start'])/ppq for n in notes)
            row['sounding_seconds']=sum(sec(b)-sec(a) for a,b in gates)
            # This is an analysis grouping, not a claim about a composer's phrasing.
            phrases=[]
            for a,b in gates:
                if phrases and a-phrases[-1][1]<=ppq*.5:phrases[-1]=(phrases[-1][0],max(phrases[-1][1],b))
                else:phrases.append((a,b))
            for gap in (.25,.5,1.):
                spans=[]
                for a,b in gates:
                    if spans and a-spans[-1][1]<=ppq*gap:spans[-1]=(spans[-1][0],max(spans[-1][1],b))
                    else:spans.append((a,b))
                row.setdefault('gap_group_sensitivity',{})[str(gap)]=dict(count=len(spans),duration_quarters=quantiles((b-a)/ppq for a,b in spans))
            keys={k:[(t,o) for t,o,v in values] for k,values in cc.items()}
            def value(k,tick,order=10**12):
                if k not in cc:return None
                i=bisect.bisect_right(keys[k],(tick,order))-1
                return cc[k][i][2] if i>=0 else None
            overlap=[];poly=[]
            for n in notes:
                earlier=[x for x in notes if x['start']<n['start']<x['end']]
                poly.append(len(earlier)+1)
                if len(earlier)==1 and earlier[0]['pitch']!=n['pitch'] and earlier[0]['end']<n['end']:
                    x=earlier[0];duration=x['end']-n['start']
                    if duration<=ppq*.5:overlap.append((n['start'],x['end']))
                nr=dict(file=path.name,track=ti,name=name,channel=channel+1,on_quarter=n['start']/ppq,off_quarter=n['end']/ppq,pitch=n['pitch'],velocity=n['velocity'])
                for k in (1,11):
                    nr[f'cc{k}_before_on']=value(k,n['start'],n['order']-1)
                    nr[f'cc{k}_quarter_before_on']=value(k,n['start']-ppq/4)
                    nr[f'cc{k}_at_quarter']=value(k,n['start']+(n['end']-n['start'])/4)
                    nr[f'cc{k}_at_mid']=value(k,(n['start']+n['end'])/2)
                    nr[f'cc{k}_at_three_quarters']=value(k,n['start']+3*(n['end']-n['start'])/4)
                    nr[f'cc{k}_before_off']=value(k,n['end'],n['end_order']-1)
                note_rows.append(nr)
            row['overlap_candidates_not_proven_legato']=len(overlap);row['max_concurrent_candidates']=max(poly,default=0)
            for k in (1,11):
                cs=cc.get(k,[])
                if not cs:row['controllers'][str(k)]=dict(status='absent',events=0);continue
                changed=[cs[0]]
                for item in cs[1:]:
                    if item[2]!=changed[-1][2]:changed.append(item)
                timed=[];during=[];lagpairs=[];rates=[];rates_q=[];jumps=0;cadence=[]
                for (a,o,v),(b,_,w) in zip(cs,cs[1:]+[(end,10**12,cs[-1][2])]):
                    if b>a:
                        timed.append((v,sec(b)-sec(a)))
                        for ga,gb in gates:
                            aa,bb=max(a,ga),min(b,gb)
                            if bb>aa:during.append((v,sec(bb)-sec(aa)))
                for (a,o,v),(b,_,w) in zip(changed,changed[1:]):
                    if b>a:
                        rates.append(abs(w-v)/(sec(b)-sec(a)));rates_q.append(abs(w-v)/((b-a)/ppq));cadence.append(sec(b)-sec(a))
                    else:jumps+=1
                inside=[abs(w-v)/(sec(b)-sec(a)) for (a,o,v),(b,_,w) in zip(changed,changed[1:]) if b>a and any(ga<=a and b<=gb for ga,gb in gates)]
                c=dict(status='varying' if len(changed)>1 else 'single_or_constant',events=len(cs),changes=len(changed)-1,first_event_quarter=cs[0][0]/ppq,first_value=cs[0][2],last_value=cs[-1][2],event_weighted_values=quantiles(x[2] for x in cs),time_weighted_values=weighted(timed),sounding_time_weighted_values=weighted(during),change_units_per_second=quantiles(rates),continuous_gate_change_units_per_second=quantiles(inside),change_units_per_quarter=quantiles(rates_q),changed_event_spacing_seconds=quantiles(cadence),same_tick_changes=jumps)
                # Monotone runs of observed value changes; not presumed musical arcs.
                runs=[];start=last=changed[0];direction=0
                for item in changed[1:]:
                    sign=1 if item[2]>last[2] else -1
                    if direction and sign!=direction:runs.append((start,last));start=last
                    direction=sign;last=item
                runs.append((start,last))
                for a,b in runs:
                    if b[0]<=a[0] or abs(b[2]-a[2])<4:continue
                    support=sum(sec(min(b[0],gb))-sec(max(a[0],ga)) for ga,gb in gates if min(b[0],gb)>max(a[0],ga))
                    arc_rows.append(dict(file=path.name,track=ti,name=name,channel=channel+1,controller=k,start_quarter=a[0]/ppq,end_quarter=b[0]/ppq,start_value=a[2],end_value=b[2],amplitude=abs(b[2]-a[2]),duration_quarters=(b[0]-a[0])/ppq,duration_seconds=sec(b[0])-sec(a[0]),gate_supported_seconds=support,gate_supported_fraction=support/(sec(b[0])-sec(a[0]))))
                refs=[r for r in note_rows if r['file']==path.name and r['track']==ti and r['channel']==channel+1]
                c['before_note_on']=quantiles(n[f'cc{k}_before_on'] for n in refs);c['mid_note']=quantiles(n[f'cc{k}_at_mid'] for n in refs);c['before_note_off']=quantiles(n[f'cc{k}_before_off'] for n in refs)
                c['observed_note_starts']=sum(n[f'cc{k}_before_on'] is not None for n in refs)
                c['overlap_candidate_values']=quantiles(value(k,a) for a,b in overlap)
                row['controllers'][str(k)]=c
            corr=[];conditional=collections.defaultdict(list)
            for a,b in gates:
                cuts=sorted({a,b,*[t for k in (1,11) for t,_,v in cc.get(k,[]) if a<t<b]})
                for aa,bb in zip(cuts,cuts[1:]):
                    x,y=value(1,aa),value(11,aa);w=sec(bb)-sec(aa)
                    if x is not None:
                        conditional['low_0_42' if x<=42 else 'high_85_127' if x>=85 else 'middle_43_84'].append((x,w))
                    if x is not None and y is not None:corr.append((x,y,w))
            row['cc1_cc11_sounding_level_correlation']=pearson(corr)
            row['cc1_band_sounding_seconds']={k:round(sum(w for x,w in v),6) for k,v in conditional.items()}
            for a,b in phrases:
                pr=dict(file=path.name,track=ti,name=name,channel=channel+1,start_quarter=a/ppq,end_quarter=b/ppq,duration_quarters=(b-a)/ppq)
                for k in (1,11):
                    vs=[value(k,a),value(k,b)]+[v for t,o,v in cc.get(k,[]) if a<=t<=b];vs=[v for v in vs if v is not None]
                    pr[f'cc{k}_start']=value(k,a);pr[f'cc{k}_end']=value(k,b);pr[f'cc{k}_min']=min(vs) if vs else None;pr[f'cc{k}_max']=max(vs) if vs else None
                phrase_rows.append(pr)
            result['tracks'].append(row)
            traces.append(dict(file=path.name,track=ti,name=name,channel=channel+1,notes=[[n['start']/ppq,n['end']/ppq,n['pitch']] for n in notes],cc={str(k):[[t/ppq,v] for t,o,v in cc.get(k,[])] for k in (1,11)},tempo=[[t/ppq,v] for t,v in zip(tempo_ticks,tempo_values)]))
    allnotes=[n for t in traces for n in t['notes']]
    if allnotes:
        first=min(n[0] for n in allnotes)*ppq;last=max(n[1] for n in allnotes)*ppq
        result['note_span']=dict(first_quarter=first/ppq,last_quarter=last/ppq,first_second=sec(first),last_second=sec(last),seconds=sec(last)-sec(first),trailing_container_seconds=sec(end)-sec(last))
    return result,note_rows,arc_rows,phrase_rows,traces

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    results=[];notes=[];arcs=[];phrases=[];traces=[]
    for file in sorted(a.input.glob('*.mid')):
        result,n,arc,phrase,trace=analyze(file);results.append(result);notes+=n;arcs+=arc;phrases+=phrase;traces+=trace
    meta=dict(parser='mido 1.3.3',controller_reconstruction='zero-order hold, unknown before first event; no fill for absent CC11',unit='quarter notes plus tempo-mapped seconds',routing='track+channel, never global channel merge',note_filter='pitch >=36 for note/gate metrics only; raw counts retained; conservative keyswitch exclusion, low musical notes may be excluded',phrases='inferred gap groups, not annotated phrases: .5q gap with .25/.5/1q sensitivity',arcs='monotone observed-value runs >=4 units; not interpreted musical phrase arcs',overlaps='short pairwise overlap candidates, not proven legato',files=results)
    (a.output/'CORPUS_ANALYSIS.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
    for filename,rows in [('NOTE_CC.csv',notes),('MONOTONE_RUNS.csv',arcs),('GATE_GROUPS.csv',phrases)]:
        with (a.output/filename).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (a.output/'TRACES.json').write_text(json.dumps(traces,separators=(',',':'),ensure_ascii=False)+'\n')
    print(json.dumps(dict(files=len(results),tracks=sum(len(r['tracks']) for r in results),notes=len(notes),monotone_runs=len(arcs),gate_groups=len(phrases))))
if __name__=='__main__':main()
