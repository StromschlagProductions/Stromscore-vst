"""Targeted actual-engine comparisons for Auftrag11; no source MIDI reanalysis."""
import argparse,collections,csv,hashlib,io,json,subprocess,struct,zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
def run(exe,args):return subprocess.check_output([exe,*map(str,args)])
def parse(raw):return [tuple(map(int,l.split(b','))) for l in raw.splitlines()]
def notes(raw):return [r for r in parse(raw) if r[1]==0]
def ledger(rows):
 held=collections.Counter();ons=0
 for sample,kind,ch,n,v,out in rows:
  if kind:continue
  key=ch,n
  if v:assert held[key]==0;held[key]+=1;ons+=1
  else:assert held[key]==1;held[key]-=1
 assert not any(held.values());return ons
regression=[]
for style in range(8):
 for y,z,context in ((.2,.15,0),(.95,.95,0),(.65,.65,5),(.85,.65,1)):
  args=[style,y,z,.45,context,32,512,1,60];b=run(a.before,args);n=run(a.after,args)
  assert notes(b)==notes(n),('note regression',args)
  count=ledger(parse(n));other=run(a.after,[*args[:6],128,*args[7:]])
  rr,oo=parse(n),parse(other)
  assert len(rr)==len(oo) and all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(rr,oo)),('new block dependence',args)
  maximum=max((abs(x[0]-y[0]) for x,y in zip(rr,oo)),default=0)
  if maximum:
   old=run(a.before,[*args[:6],128,*args[7:]]);old512,old128=parse(b),parse(old)
   assert len(old512)==len(old128) and all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(old512,old128)),('unconfirmed baseline rounding',args)
   assert any(x[0]!=y[0] for x,y in zip(old512,old128)),('new rounding without old-rounding example',args)
  assert [(round(r[0]/30),*r[1:]) for r in rr]==[(round(r[0]/30),*r[1:]) for r in oo],('musical tick mismatch',args)
  regression.append(dict(style=style,y=y,z=z,context=context,bars=32,note_ons=count,notes_identical=True,new_128_512_sample_identical=n==other,max_sample_rounding=maximum,new_128_512_musical_ticks_identical=True,before_cc_events=sum(r[1]==1 for r in parse(b)),after_cc_events=sum(r[1]==1 for r in parse(n)),before_sha256=hashlib.sha256(b).hexdigest(),after_sha256=hashlib.sha256(n).hexdigest()))
(a.output/'ENGINE_REGRESSION.json').write_text(json.dumps(dict(reference='74e7db5',cases=regression,passed=True),indent=2)+'\n')
examples=[('neutral-held-quiet',[0,.2,.15,.25,1,24,512,1,60]),('neutral-held-intense',[0,.95,.9,.25,1,24,512,1,60]),('neutral-auto-drive',[0,.8,.65,.45,5,32,512,1,60]),('williams-melodic',[3,.85,.7,.45,2,32,512,1,60]),('neutral-shorts',[0,.85,.7,.45,3,24,512,1,60]),('neutral-pedal',[0,.75,.3,.45,4,32,512,1,60]),('barry-held',[1,.75,.65,.3,1,32,512,1,60]),('dark-synth-auto',[5,.8,.8,.3,0,32,512,1,60])]
def vlq(n):
 assert n>=0
 b=[n&127];n>>=7
 while n:b.insert(0,(n&127)|128);n>>=7
 return bytes(b)
def midi(raw):
 rows=parse(raw);track=bytearray(b'\x00\xff\x51\x03'+(600000).to_bytes(3,'big'));last=0
 for sample,kind,ch,num,value,out in rows:
  tick=round(sample/30);track+=vlq(tick-last)+bytes([(0xb0 if kind else 0x90 if value else 0x80)+ch-1,num,value]);last=tick
 track+=b'\x00\xff\x2f\x00'
 return b'MThd'+struct.pack('>IHHH',6,0,1,960)+b'MTrk'+struct.pack('>I',len(track))+track
stats=[]
with zipfile.ZipFile(a.output/'EXPRESSION11_MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name,args in examples:
  stats.append(dict(name=name,args=args,outputs={}))
  reference_notes=None
  for label,exe in [('before',a.before),('after',a.after)]:
   raw=run(exe,args)
   if label=='before':reference_notes=notes(raw)
   else:assert notes(raw)==reference_notes,('A/B example note regression',name)
   (a.output/(name+'-'+label+'.csv')).write_bytes(b'sample,type,channel,number,value,output\n'+raw);z.writestr(name+'-'+label+'.mid',midi(raw));rows=parse(raw)
   for output in range(9):
    controls={cc:[r[4] for r in rows if r[1]==1 and r[5]==output and r[3]==cc] for cc in (1,11)}
    ons=[r for r in rows if r[1]==0 and r[4]>0 and r[5]==output]
    if ons or any(controls.values()):stats[-1]['outputs'].setdefault(str(output),{})[label]=dict(note_ons=len(ons),cc={str(cc):dict(min=min(vs),max=max(vs),values=len(set(vs)),events=len(vs)) if vs else None for cc,vs in controls.items()})
 z.writestr('README.txt','Actual STROMSCORE engine output. Before: 74e7db5. After: Auftrag11. 100 BPM, C, 4/4, swing60%, configured CC1/CC11 range60..127. Each pair has identical notes/velocity/durations. Route channels1..9 LF/KF/LB/KB/AR/TU/ST/GS/HM to your own instruments. Separate before/after tracks; never play both simultaneously. No audio or claim of matching external patch response.')
(a.output/'EXAMPLE_SUMMARY.json').write_text(json.dumps(stats,indent=2)+'\n')
print('32/32 actual before/after note regressions and 128/512 musical-tick note+CC comparisons passed (separately confirmed pre-existing <=1-sample rounding); 8 MIDI A/B pairs exported.')
