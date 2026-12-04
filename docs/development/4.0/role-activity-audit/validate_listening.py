"""Read back generated SMF tracks and verify physical note ownership."""
from pathlib import Path
import struct,zipfile,collections,json
out=Path(__file__).resolve().parent/'results';results=[]
with zipfile.ZipFile(out/'MIDI_LISTENING.zip') as archive:
 for name in archive.namelist():
  if not name.endswith('.mid'):continue
  data=archive.read(name);assert data[:4]==b'MThd';size,format,tracks,ppq=struct.unpack('>IHHH',data[4:14]);assert (size,format,tracks,ppq)==(6,1,9,960);pos=14;events=[]
  for track in range(tracks):
   assert data[pos:pos+4]==b'MTrk';length=struct.unpack('>I',data[pos+4:pos+8])[0];pos+=8;end=pos+length;tick=0;ended=False
   def vlq():
    global pos
    n=0
    for _ in range(4):
     b=data[pos];pos+=1;n=(n<<7)|(b&127)
     if b<128:return n
    raise AssertionError('overlong VLQ')
   while pos<end:
    tick+=vlq();status=data[pos];pos+=1
    if status==255:
     kind=data[pos];pos+=1;n=vlq();pos+=n
     if kind==47:assert n==0;ended=True
    else:
     assert status&0xf0 in (0x80,0x90,0xb0);key,value=data[pos:pos+2];pos+=2;assert key<128 and value<128
     events.append((tick,len(events),status,key,value))
   assert pos==end and ended
  assert pos==len(data);ledger=collections.Counter();ons=0;ccs=0
  for tick,order,status,key,value in sorted(events):
   ch=status&15;kind=status&0xf0
   if kind==0xb0:ccs+=1;continue
   pair=ch,key
   if kind==0x90 and value:ledger[pair]+=1;ons+=1;assert ledger[pair]==1
   else:ledger[pair]-=1;assert ledger[pair]==0
  assert not any(ledger.values());results.append(dict(file=name,ppq=ppq,note_ons=ons,ccs=ccs,balanced=True))
(out/'MIDI_READBACK.json').write_text(json.dumps(results,indent=2)+'\n');print('SMF readback:',len(results),'files passed')
