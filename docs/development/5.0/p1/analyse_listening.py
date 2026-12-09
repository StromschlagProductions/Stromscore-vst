"""Summarise actual exported MIDI key gates; no musical acceptance quota."""
from pathlib import Path
import struct,json
ROOT=Path(__file__).parent/'listening'
def vlq(b,p):
 n=0
 while True:
  v=b[p];p+=1;n=(n<<7)|(v&127)
  if v<128:return n,p
def read(path):
 b=path.read_bytes();assert b[:4]==b'MThd' and int.from_bytes(b[12:14],'big')==960;p=14;events=[]
 while p<len(b):
  assert b[p:p+4]==b'MTrk';size=int.from_bytes(b[p+4:p+8],'big');p+=8;end=p+size;t=0
  while p<end:
   delta,p=vlq(b,p);t+=delta;status=b[p];p+=1
   if status==255:p+=1;n,p=vlq(b,p);p+=n;continue
   n=1 if status&240 in (192,208)else 2;data=b[p:p+n];p+=n
   if status&240 in (128,144):events.append((t,(status&15)+1,data[0],status&240==144 and data[1]>0))
 return events
def merge(intervals):
 result=[]
 for lo,hi in sorted(intervals):
  if hi<=lo:continue
  if result and lo<=result[-1][1]:result[-1][1]=max(result[-1][1],hi)
  else:result.append([lo,hi])
 return result
rows=[]
for f in sorted(ROOT.glob('*.mid')):
 open_keys={};by_channel={};ons={}
 for at,ch,key,on in read(f):
  if on:assert(ch,key)not in open_keys;open_keys[ch,key]=at;ons[ch]=ons.get(ch,0)+1
  else:by_channel.setdefault(ch,[]).append((open_keys.pop((ch,key)),at))
 assert not open_keys
 colours=merge([a for ch,values in by_channel.items()if ch>=11 for a in values]);rest=[];previous=0
 for lo,hi in colours:rest.append(max(0,lo-previous));previous=hi
 rest.append(max(0,128*960-previous));bars=set()
 for lo,hi in colours:bars.update(range(lo//3840,(hi-1)//3840+1))
 rows.append(dict(file=f.name,note_ons=sum(ons.values()),colour_ons=sum(n for ch,n in ons.items()if ch>=11),colour_sounding_quarters=sum(hi-lo for lo,hi in colours)/960,colour_active_bars=len(bars),longest_without_colours_bars=max(rest)/3840,channels={ch:dict(attacks=ons.get(ch,0),sounding_quarters=sum(hi-lo for lo,hi in merge(values))/960)for ch,values in by_channel.items()}))
(ROOT/'activity.json').write_text(json.dumps(rows,indent=2)+'\n')
print('Analysed',len(rows),'actual engine MIDI files, balanced keys, union gate times')
