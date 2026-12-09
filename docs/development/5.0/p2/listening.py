"""Tatsächlichen Live-Prozessorstrom mit/ohne Auto als A/B-SMF sichern (keine erfundenen Musiknoten)."""
import argparse, csv, gzip, hashlib, json, os, struct, subprocess
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('probe',type=Path);p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
def vlq(n):
 b=[n&127];n>>=7
 while n:b.insert(0,(n&127)|128);n>>=7
 return bytes(b)
def smf(rows):
 data=bytearray(b'\x00\xff\x51\x03\x09\x27\xc0\x00\xff\x58\x04\x04\x02\x18\x08');previous=0
 for row in rows:
  tick=round(row[0]*960/(48000*.6));data.extend(vlq(tick-previous)+bytes(row[1:]));previous=tick
 data.extend(b'\x00\xff\x2f\x00');return b'MThd'+struct.pack('>IHHH',6,0,1,960)+b'MTrk'+struct.pack('>I',len(data))+data
results=[]
for style,name in [(0,'Neutral'),(1,'Barry'),(3,'Williams'),(11,'Americana')]:
 pair=[]
 for auto in [0,1]:
  stem=f'{name}-XY-{ "AUTO" if auto else "FEST" }';dest=a.out/(stem+'.csv')
  cmd=[str(a.probe.resolve()),str(style),'5','64','48000','32','23','0',str(dest),'3',str(auto)]
  r=subprocess.run(cmd,capture_output=True,text=True,check=True);metrics=json.loads(r.stdout)
  rows=[list(map(int,row))for row in csv.reader(dest.read_text().splitlines())];pair.append(rows)
  held={};switches={}
  for row in rows:
   status=row[1]&240;channel=(row[1]&15)+1
   if status not in [128,144]:continue
   key=(channel,row[2]);on=status==144 and row[3]>0
   if on:
    assert key not in held,('doppelter physischer Besitz',key);held[key]=1
    if channel in [12,13,14]and row[2]<=6:switches[f'{channel}:{row[2]}']=switches.get(f'{channel}:{row[2]}',0)+1
   else:assert held.pop(key,None)==1,('verwaistes Off',key)
  assert not held,held
  midi=smf(rows);(a.out/(stem+'.mid')).write_bytes(midi)
  with gzip.open(str(dest)+'.gz','wb')as f:f.write(dest.read_bytes())
  dest.unlink();results.append(dict(file=stem+'.mid',sha256=hashlib.sha256(midi).hexdigest(),technical_attacks=switches,probe_digest=metrics['digest'],command=cmd))
 def music(rows):return [r for r in rows if not((r[1]&240)in[128,144]and(r[1]&15)+1 in[12,13,14]and r[2]<=6)]
 # Technical serialization deliberately orders same-sample offs before keyswitches.
 assert sorted(music(pair[0]))==sorted(music(pair[1])),('Musik/CC-Abweichung in A/B',name)
(a.out/'results.json').write_text(json.dumps(results,indent=2)+'\n')
print('8 actual 32-bar processor MIDI files, 4 exact musical/CC A/B pairs, all keys balanced')
