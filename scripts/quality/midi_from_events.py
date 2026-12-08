"""Serialize real processor MIDI bytes into a 960-PPQ multi-track hearing file."""
from pathlib import Path
import csv,struct,sys

def var(v):
 a=[v&127];v>>=7
 while v:a.insert(0,(v&127)|128);v>>=7
 return bytes(a)
def smf(rows,path,rate=48000,bpm=100):
 tracks={};order=0
 for row in rows:
  sample,*message=map(int,row);status=message[0];assert 0x80<=status<=0xef and len(message)==(2 if status>>4 in [0xc,0xd]else 3)
  tick=round(sample*960*bpm/(60*rate));tracks.setdefault(status&15,[]).append((tick,order,bytes(message)));order+=1
 chunks=[];meta=b'\0\xff\x51\x03'+round(60000000/bpm).to_bytes(3,'big')+b'\0\xff\x58\x04\x04\x02\x18\x08\0\xff\x2f\0';chunks.append(meta)
 for ch,events in sorted(tracks.items()):
  data=b'';last=0;ledger={}
  for t,o,m in sorted(events):
   if m[0]>>4 in [8,9]:
    n=m[1];on=(m[0]>>4)==9 and m[2]>0
    if on:assert not ledger.get(n);ledger[n]=True
    else:assert ledger.get(n);ledger[n]=False
   data+=var(t-last)+m;last=t
  assert not any(ledger.values());chunks.append(data+b'\0\xff\x2f\0')
 raw=b'MThd'+struct.pack('>IHHH',6,1,len(chunks),960)
 for c in chunks:raw+=b'MTrk'+struct.pack('>I',len(c))+c
 Path(path).write_bytes(raw)
if __name__=='__main__':smf(csv.reader(open(sys.argv[1])),sys.argv[2])
