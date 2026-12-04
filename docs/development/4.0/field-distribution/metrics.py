"""Physical MIDI intervals and harmonic state observations, no planner invocation."""
import csv,io,collections,hashlib,math
roles=('LF','KF','LB','KB','AR','TU','ST','GS','HM')
def metrics(data):
 states=[];events=[];notes=[];open_notes={};by_time=collections.defaultdict(list)
 for r in csv.reader(io.StringIO(data.decode())):
  if r[0]=='E':
   at,kind,ch,key,v,o=map(int,r[1:]);events.append((at,kind,ch,key,v,o))
   if kind:continue
   pair=ch,key
   if v:assert pair not in open_notes;open_notes[pair]=(at,o,v)
   else:
    begin,output,velocity=open_notes.pop(pair);notes.append((begin,at,key,output,velocity))
   by_time[at].append((ch,key,v,o))
  elif r[0] in ('D','A','F'):continue
  else:
   assert r[0]=='S' and len(r)==24,(len(r),r)
   names=('sample','x','y','z','id','slot','root','type','mask','still','origin','first','chord_begin','chord_end','candidates','fit','ratio')
   integer={'sample','id','slot','root','type','mask','still','origin','first','chord_begin','chord_end','candidates'}
   s={k:(int(v) if k in integer else float(v)) for k,v in zip(names,r[1:18])};s['on']=list(map(int,r[18:24]));states.append(s)
 assert not open_notes and states
 notes.sort();end=states[-1]['sample'];total=end/48000;groups=[(i,) for i in range(9)]+[(0,1),(2,3)];result=[]
 for name,parts in zip(roles+('Harmonie','Bass'),groups):
  ns=[n for n in notes if n[3] in parts];spans=[]
  for a,b,key,o,v in ns:
   if b<=a:continue
   if spans and a<=spans[-1][1]:spans[-1][1]=max(spans[-1][1],b)
   else:spans.append([a,b])
  cursor=0;gaps=[]
  for a,b in spans:
   if a>cursor:gaps.append(a-cursor)
   cursor=max(cursor,b)
  if cursor<end:gaps.append(end-cursor)
  result.append(dict(role=name,ons=len(ns),gate=sum(b-a for a,b in spans)/end,max_silence=max(gaps,default=0)/48000,unique_notes=len({n[2] for n in ns}),pcs=sorted({n[2]%12 for n in ns})))
 def duration_if(pred):
  last=0;value=0
  for s in states:
   if pred(s):value+=s['sample']-last
   last=s['sample']
  return value/end
 changes=[s for a,s in zip(states,states[1:]) if s['id']!=a['id']];chords=[s for a,s in zip(states,states[1:]) if (s['root'],s['type'])!=(a['root'],a['type'])]
 timeline=[s for i,s in enumerate(states) if not i or (s['id'],s['slot'],s['root'],s['type'],s['still'])!=(states[i-1]['id'],states[i-1]['slot'],states[i-1]['root'],states[i-1]['type'],states[i-1]['still'])]
 selected=collections.Counter();last=0
 for s in states:selected[s['id']]+=s['sample']-last;last=s['sample']
 # Simultaneously sounding harmonic carrier pitch classes after all events at a sample.
 active={};masks=collections.Counter();current_mask=0;previous=0;mask_changes=0;mask_segments=[]
 for at,es in sorted(by_time.items()):
  masks[current_mask]+=at-previous
  if at>previous:mask_segments.append((previous,at,current_mask))
  for ch,key,v,o in es:
   if v:active[ch,key]=o
   else:active.pop((ch,key))
  new=0
  for (ch,key),o in active.items():
   if o in (0,1):new|=1<<(key%12)
  mask_changes+=new!=current_mask and bool(new) and bool(current_mask);current_mask=new;previous=at
 if previous<end:masks[current_mask]+=end-previous
 audible={m:d/48000 for m,d in masks.items() if m and d>=7200}
 longest=0;run=0;previous_mask=None
 for a,b,m in mask_segments:
  if m==previous_mask:run+=b-a
  else:previous_mask=m;run=b-a
  if m:longest=max(longest,run)
 return dict(seconds=total,ledger_balanced=True,event_sha256=hashlib.sha256(str(events).encode()).hexdigest(),notes=sum(x['ons'] for x in result[:9]),ids=len(selected),selected_seconds={str(k):v/48000 for k,v in selected.items()},harmony_changes=len(changes),chord_changes=len(chords),defined_chords=len({(s['root'],s['type']) for s in states}),defined_masks=len({s['mask'] for s in states}),still_fraction=duration_if(lambda s:s['still']),slot0_fraction=duration_if(lambda s:s['slot']==0),fit_below_pool_fraction=duration_if(lambda s:s['fit']+1e-8<s['ratio']),harmonic_carrier_masks=audible,distinct_carrier_masks=len(audible),carrier_mask_changes=mask_changes,longest_same_carrier_mask=longest/48000,first_id_change_seconds=None if not changes else changes[0]['sample']/48000,first_chord_change_seconds=None if not chords else chords[0]['sample']/48000,timeline=timeline,roles=result)
