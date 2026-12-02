"""Actual stationary full-engine CC/note proofs; no source MIDI reanalysis."""
import argparse,csv,io,json,subprocess,struct,zipfile,collections,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();d=a.output;d.mkdir(parents=True,exist_ok=True)
fields=['sample','type','channel','number','value','output']
tracefields=['sample','output','phrase_begin','phrase_end','shape','contour','held','anchors','pedals','reference','reason','generation','curve_begin','curve_end','articulation_reference','articulation_begin','articulation_end','note_begin','note_end']
def run(exe,args):
 r=subprocess.run([exe,*map(str,args)],capture_output=True,check=True);return r.stdout,r.stderr
def rows(raw):return [tuple(map(int,line.split(b','))) for line in raw.splitlines()]
def notes(raw):return [r for r in rows(raw) if not r[1]]
def sound(rows):
 held={};gates=[]
 for sample,kind,ch,n,v,o in rows:
  if kind:continue
  key=ch,n
  if v:assert key not in held;held[key]=(sample,o,v)
  else:
   start,out,vel=held.pop(key);gates.append(dict(start=start,end=sample,output=out,note=n,velocity=vel))
 assert not held;return gates
reg=[]
for style in range(8):
 for y,z,context in ((.2,.15,0),(.95,.95,0),(.65,.65,5),(.85,.65,1)):
  args=[style,y,z,.45,context,32,512,1,60];b,_=run(a.before,args);n,_=run(a.after,args);assert notes(b)==notes(n),('note regression',args);sound(rows(n))
  other,_=run(a.after,[*args[:6],128,*args[7:]]);rs,os=rows(n),rows(other)
  assert len(rs)==len(os) and all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(rs,os)),('block dependence',args)
  delta=max((abs(x[0]-y[0]) for x,y in zip(rs,os)),default=0)
  if delta:
   old,_=run(a.before,[*args[:6],128,*args[7:]]);bs,bo=rows(b),rows(old)
   assert len(bs)==len(bo) and all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(bs,bo)) and any(x[0]!=y[0] for x,y in zip(bs,bo)),('unconfirmed preexisting rounding',args)
  assert [(round(r[0]/30),*r[1:]) for r in rs]==[(round(r[0]/30),*r[1:]) for r in os]
  reg.append(dict(args=args,bars=32,notes_identical=True,musical_ticks_and_cc_block_identical=True,preexisting_sample_rounding=delta,note_events=len(notes(n))))
(d/'ENGINE_REGRESSION.json').write_text(json.dumps(dict(reference='49cb06e',passed=True,cases=reg),indent=2)+'\n')
examples=[
 ('neutral-held-low',[0,.35,.2,.3,1,32,512,1,60]),('neutral-held-high',[0,.85,.8,.65,1,32,512,1,60]),
 ('williams-held-low',[3,.35,.2,.3,1,32,512,1,60]),('williams-held-high',[3,.85,.8,.65,1,32,512,1,60]),
 ('herrmann-anchor-auto',[2,.8,.65,.45,0,32,512,1,60]),('neutral-lines',[0,.8,.65,.45,2,32,512,1,60]),
 ('neutral-pedal',[0,.75,.3,.45,4,32,512,1,60]),('neutral-shorts',[0,.85,.7,.45,3,32,512,1,60]),
 ('neutral-auto',[0,.35,.2,.3,0,32,512,1,60]),('williams-auto',[3,.5,.45,.45,0,32,512,1,60])]
def vlq(n):
 assert n>=0;b=[n&127];n>>=7
 while n:b.insert(0,(n&127)|128);n>>=7
 return bytes(b)
def midi(raw):
 track=bytearray(b'\0\xff\x51\x03'+(600000).to_bytes(3,'big'));last=0
 for sample,kind,ch,n,v,o in sorted(rows(raw),key=lambda r:r[0]):
  tick=round(sample/30);track+=vlq(tick-last)+bytes([(0xb0 if kind else 0x90 if v else 0x80)+ch-1,n,v]);last=tick
 track+=b'\0\xff\x2f\0';return b'MThd'+struct.pack('>IHHH',6,0,1,960)+b'MTrk'+struct.pack('>I',len(track))+track
summary=[]
with zipfile.ZipFile(d/'EXPRESSION12_MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name,args in examples:
  entry=dict(name=name,args=args,xyz_stationary=True,scene=False,drive=False,unlimited=True,bars=32,versions={});saved={}
  for label,exe in [('before',a.before),('after',a.after)]:
   raw,trace=run(exe,args);saved[label]=raw
   (d/(name+'-'+label+'.csv')).write_bytes((','.join(fields)+'\n').encode()+raw)
   # Baseline trace has the older 14 columns; it contains no invented note-articulation state.
   columns=tracefields if label=='after' else tracefields[:14]
   (d/(name+'-'+label+'-trace.csv')).write_bytes((','.join(columns)+'\n').encode()+trace)
   z.writestr(name+'-'+label+'.mid',midi(raw));rr=rows(raw);gates=sound(rr);entry['versions'][label]={'notes':len(gates),'outputs':{}}
   for output in range(9):
    gs=[g for g in gates if g['output']==output];cs=[r for r in rr if r[1] and r[5]==output]
    if not gs and not cs:continue
    windows=[]
    for gate in gs:
     values={}
     for cc in (1,11):
      known=[r[4] for r in cs if r[3]==cc and r[0]<=gate['start']];inside=[r[4] for r in cs if r[3]==cc and gate['start']<r[0]<gate['end']];vs=([known[-1]] if known else [])+inside
      samples=[]
      for phase in (0,.1,.25,.5,.75,.98):
       history=[r[4] for r in cs if r[3]==cc and r[0]<=gate['start']+(gate['end']-gate['start'])*phase]
       samples.append(history[-1] if history else None)
      values[str(cc)]={'range':max(vs)-min(vs) if vs else None,'at_relative_positions_0_10_25_50_75_98':samples}
     windows.append({**gate,'seconds':(gate['end']-gate['start'])/48000,'quarters':(gate['end']-gate['start'])/28800,'cc':values})
    entry['versions'][label]['outputs'][str(output)]={'note_windows':windows,'cc_events':len(cs)}
  assert notes(saved['before'])==notes(saved['after']),name
  entry['notes_identical']=True;summary.append(entry)
 z.writestr('README.txt','Actual STROMSCORE output: before49cb06e, afterAuftrag12. Each pair has identical notes/velocity/lengths. 32bars,100BPM,C,4/4,swing60%,CC1/CC11range60..127. No scene, no build/drive/endfade, unlimited. Channels1..9=LF,KF,LB,KB,AR,TU,ST,GS,HM. Play one version at a time with your own instruments. This is no acoustic approval.')
(d/'STATIONARY_PROOF.json').write_text(json.dumps(summary,indent=2)+'\n')
print('32/32 before/after note regressions and full note+CC block comparisons passed; 10 actual 32-bar A/B performances with gesture traces exported.')
