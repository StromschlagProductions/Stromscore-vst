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
records=[read(p)for p in sorted(root.glob('*.mid'))];assert len(records)==12
pairs=[]
for a,b in zip(records[::2],records[1::2]):
 assert a['file'].replace('-A-regulaer','')==b['file'].replace('-B-M6','')
 assert [n for n in a['notes']if n[2]>=5]==[n for n in b['notes']if n[2]>=5]
 if a['file'].startswith('06-'):assert a['notes']==b['notes'] and a['cc']==b['cc']
 rows=[]
 for ch,name in enumerate(['LF','KF','LB','KB','AR','TU','ST','GS','HM'],1):
  def summary(r):
   ns=[n for n in r['notes']if n[2]==ch];return {'ons':len(ns),'gate_ticks':sum(n[1]-n[0]for n in ns),'first_16_onsets_q':[n[0]/960 for n in sorted(ns)[:16]]}
  rows.append({'role':name,'A':summary(a),'B':summary(b)})
 pairs.append({'path':a['file'].split('-A-')[0],'identical_notes':a['notes']==b['notes'],'identical_cc':a['cc']==b['cc'],'roles':rows})
(root/'EVENTS.json').write_text(json.dumps(records,separators=(',',':'))+'\n');(root/'COMPARISON.json').write_text(json.dumps(pairs,indent=2)+'\n')
for p in pairs:
 print(p['path'],'sameNotes',p['identical_notes'],'ons A/B',[(r['role'],r['A']['ons'],r['B']['ons'])for r in p['roles']])
