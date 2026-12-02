"""Extract bounded controller movements from the EXISTING Auftrag11 analysis cache.
No network, no corpus reanalysis, no source note pitches in the output.
Interpretive labels are ours; MIDI sources have no validated phrase annotations.
"""
import argparse,bisect,hashlib,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--traces',type=Path,required=True);p.add_argument('--output',type=Path,default=Path('data/expression/gestures.json'));a=p.parse_args()
root=Path(__file__).resolve().parents[1];traces=json.loads(a.traces.read_text());manifest=json.loads((root/'docs/development/4.0/auftrag11/research/SOURCE_MIDI_MANIFEST.json').read_text())
I='Robin_Hoffmann-Into_the_Light.mid';S='Guillaume_Cochard-Lemoine-Starlight_Over_Riverbend.mid'
selections=[
(12001,'violin-slow-rise','crescendo',I,5,18.81875,27.902083333333334),
(12002,'violin-long-recession','diminuendo',I,5,27.902083333333334,35.885416666666664),
(12003,'violin-compact-rise','crescendo',I,5,57.46458333333333,59.885416666666664),
(12004,'viola-multipart-development','development',I,8,45,68),
(12005,'viola-supported-swell','swell',S,77,64,72.25),
(12006,'cello-legato-development','swell',S,79,30,48),
(12007,'violin-entry-expression','onset',I,5,3,3.75),
(12008,'violin-closing-expression','release',I,5,42.5,43.9125),
(12009,'violin-connected-entry','legato',I,5,3,7.125),
(12010,'violin-early-recession','accentRelease',I,5,72.5,75),
(12011,'viola-held-body','steady',I,8,46.25,47.75),
(12012,'violin-colour-recession','diminuendo',I,5,37,43.9125),
]
def reduce(points,error=1):
 if len(points)<=2:return points
 first,last=points[0],points[-1];dx=last[0]-first[0];maximum=-1;index=0
 for i,(q,vs) in enumerate(points[1:-1],1):
  u=(q-first[0])/dx;err=max(abs(v-(first[1][k]+u*(last[1][k]-first[1][k]))) for k,v in enumerate(vs) if v is not None)
  if err>maximum:maximum=err;index=i
 if maximum<=error:return [first,last]
 return reduce(points[:index+1],error)[:-1]+reduce(points[index:],error)
def seconds(t,q):
 value=0
 for (start,tempo),(end,_) in zip(t['tempo'],t['tempo'][1:]+[[float('inf'),0]]):
  if q<=start:break
  value+=(min(q,end)-start)*tempo/1e6
  if q<=end:break
 return value
out=[]
for identity,name,kind,file,track,start,end in selections:
 t=next(t for t in traces if t['file']==file and t['track']==track)
 def value(k,q):
  cs=t['cc'][str(k)];idx=bisect.bisect_right([v[0] for v in cs],q)-1
  return cs[idx][1] if idx>=0 else None
 known=[value(k,start) is not None for k in (1,11)];assert known[0]
 qs=sorted({start,end,*[q for k in (1,11) for q,v in t['cc'][str(k)] if start<q<end]})
 raw=[(q,[value(1,q),value(11,q)]) for q in qs]
 points=reduce(raw)
 # This is geometric abstraction of measured controller coordinates, not new note material.
 simplified=[{'phase':round((q-start)/(end-start),9),'cc1':vs[0],'cc11':vs[1]} for q,vs in points]
 gates=[[round(max(start,n[0])-start,9),round(min(end,n[1])-start,9)] for n in t['notes'] if n[0]<end and n[1]>start]
 source=next(m for m in manifest if m['file']==file)
 out.append(dict(id=identity,name=name,kind=kind,cc11_scope='articulation' if identity==12001 else 'phrase',cc11_scope_reason='Source CC11 contains a gap/reattack inside the quoted monotone CC1 run; use an actual note-linked entry instead' if identity==12001 else 'Paired measured movement usable as phrase or explicit note-gesture context',interpretation='Movement classification by STROMSCORE, not an annotated source performance instruction',source=dict(file=file,sha256=source['sha256'],track=track,channel=t['channel'],name=t['name'],start_quarter=start,end_quarter=end,duration_seconds=seconds(t,end)-seconds(t,start),gate_windows_relative_quarters=gates,note_count=len(gates)),duration_quarters=end-start,known_controllers=known,maximum_linear_fit_error_midi=1,points=simplified,measured_points=[dict(quarter=round(q-start,9),cc1=vs[0],cc11=vs[1]) for q,vs in raw]))
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps({'version':1,'analysis_trace_sha256':hashlib.sha256(a.traces.read_bytes()).hexdigest(),'basis':'Existing Auftrag11 TRACES / measured CC and gate data, no new research','gestures':out},indent=2,ensure_ascii=False)+'\n')
for g in out:print(g['id'],g['kind'],round(g['duration_quarters'],3),'q',len(g['points']),'points',g['points'][0],g['points'][-1])
