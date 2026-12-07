"""Read back actual production-exported SMF notes/CC; no MIDI synthesis."""
from pathlib import Path
import struct,json,hashlib,zipfile
root=Path(__file__).parent/'listening'
def read(path):
 data=path.read_bytes();assert data[:4]==b'MThd';length=struct.unpack('>I',data[4:8])[0];fmt,tracks,ppq=struct.unpack('>HHH',data[8:14]);assert ppq==960;p=8+length;events=[]
 for tr in range(tracks):
  assert data[p:p+4]==b'MTrk';length=struct.unpack('>I',data[p+4:p+8])[0];buf=data[p+8:p+8+length];p+=8+length;i=0;tick=0;running=0
  def variable():
   nonlocal i
   n=0
   while True:
    b=buf[i];i+=1;n=(n<<7)|(b&127)
    if b<128:return n
  while i<len(buf):
   tick+=variable();status=buf[i]
   if status>=128:i+=1
   else:status=running
   if status==255:
    i+=1;n=variable();i+=n;continue
   if status in (240,247):n=variable();i+=n;continue
   running=status;kind=status>>4;ch=(status&15)+1;n=1 if kind in (12,13) else 2;payload=buf[i:i+n];i+=n
   if kind in (8,9):events.append((tick,1 if kind==9 and payload[1] else 0,ch,*payload))
   elif kind==11:events.append((tick,2,ch,*payload))
 assert p==len(data);events.sort(key=lambda e:(e[0],e[1]));open_notes={};notes=[];cc=[]
 for t,kind,ch,key,v in events:
  if kind==2:cc.append([t,ch,key,v]);continue
  pair=ch,key
  if kind==1:assert pair not in open_notes,(path,pair,t);open_notes[pair]=(t,v)
  else:
   assert pair in open_notes,(path,pair,t);begin,velocity=open_notes.pop(pair);assert t>begin,(path,pair,begin,t);notes.append([begin,t,ch,key,velocity])
 assert not open_notes
 return {'file':path.name,'sha256':hashlib.sha256(data).hexdigest(),'notes':notes,'cc':cc,'ppq':ppq}

records=[read(p)for p in sorted(root.glob('*.mid'))];assert len(records)==4
(root/'EVENTS.json').write_text(json.dumps(records,separators=(',',':'))+'\n')
comparisons=[]
for a,b in zip(records[::2],records[1::2]):
 common=[]
 entries=sorted({n[0]//960 for n in b["notes"]if n[2]==1 and n[3]%12 in (11,0,1) and n[0]>0})
 for q in sorted(set(entries+[25])):
  held=[n for n in b['notes']if n[2]==1 and n[0]<q*960<n[1]]
  attacks=[n for n in b['notes']if n[2]==1 and n[0]==q*960]
  releases=[n for n in b['notes']if n[2]==1 and n[1]==q*960]
  assert {n[3]%12 for n in held if n[3]%12 in (2,5,9)}=={2,5,9}
  common.append({'quarter':q,'physically_held_lf_midi':[n[3]for n in held],'new_lf_midi':[n[3]for n in attacks],'released_lf_midi':[n[3]for n in releases]})
 roles=[]
 for ch,name in enumerate(['LF','KF','LB','KB','AR','TU','ST','GS','HM'],1):
  def summary(r):
   ns=[n for n in r['notes']if n[2]==ch];return {'ons':len(ns),'summed_gate_ticks':sum(n[1]-n[0]for n in ns)}
  roles.append({'role':name,'A':summary(a),'B':summary(b)})
 comparisons.append({'path':a['file'].split('-A-')[0],'identical_notes':a['notes']==b['notes'],'identical_cc':a['cc']==b['cc'],'colour_entries':common,'roles':roles})
(root/'COMPARISON.json').write_text(json.dumps(comparisons,indent=2)+'\n')
for pair in comparisons:print(pair['path'],pair['colour_entries'])
with zipfile.ZipFile(root/'M62_LISTENING.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in sorted(root.iterdir()):
  if p.suffix in ('.mid','.stromscore-field')or p.name=='HOERANLEITUNG.txt':z.write(p,p.name)
print('Actual exported MIDI notes/CC parsed, balanced and archived.')
