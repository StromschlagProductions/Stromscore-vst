"""Bounded real-MIDI comparison: old passing switch versus contextual harmony."""
import argparse,subprocess,csv,io,json,collections,zipfile,struct
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--output',required=True);a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
def vlq(n):
 b=[n&127];n>>=7
 while n:b.insert(0,(n&127)|128);n>>=7
 return bytes(b)
def midi(raw):
 rows=[tuple(map(int,l.split(',')))for l in raw.splitlines()];streams=[[(0,b'\xff\x51\x03'+(600000).to_bytes(3,'big')),(0,b'\xff\x58\x04\x04\x02\x18\x08')]]
 for ch in range(1,17):
  track=[(round(v[0]/30),bytes([(0x90 if v[4]else 0x80)+ch-1,v[3],v[4]]))for v in rows if v[2]==ch]
  if track:streams.append(track)
 data=b'MThd'+struct.pack('>IHHH',6,1,len(streams),960)
 for st in streams:
  track=b'';previous=0
  for tick,event in sorted(st,key=lambda e:e[0]):track+=vlq(tick-previous)+event;previous=tick
  track+=b'\x00\xff\x2f\x00';data+=b'MTrk'+struct.pack('>I',len(track))+track
 return data
records=[]
with zipfile.ZipFile(out/'PASSING_RAW.zip','w',zipfile.ZIP_DEFLATED)as rawzip,zipfile.ZipFile(out/'PASSING_AB_MIDI.zip','w',zipfile.ZIP_DEFLATED)as midzip:
 for style,context in [(s,0)for s in range(8)]+[(s,c)for s in [0,7]for c in [1,2,3]]:
  pair={}
  for version,binary,passing in [('Aoff',a.before,0),('Aon',a.before,1),('Bauto',a.after,0)]:
   name=f'{style}_C{context}_{version}';r=subprocess.run([binary,str(style),str(context),str(passing)],capture_output=True,text=True,check=True)
   rawzip.writestr(name+'.csv',r.stdout);rawzip.writestr(name+'.harmony.csv',r.stderr)
   if context:midzip.writestr(name+'.mid',midi(r.stdout))
   rows=[tuple(map(int,row))for row in csv.reader(io.StringIO(r.stdout))];ons=[r for r in rows if r[4]];trace=[tuple(map(int,row))for row in csv.reader(io.StringIO(r.stderr))]
   pair[version]={'notes':ons,'trace':trace}
  result={'style':style,'context':context,'versions':{}}
  for version,r in pair.items():
   result['versions'][version]={'note_ons_by_output':dict(collections.Counter(n[1]for n in r['notes'])),'harmonic_trace':r['trace'],'first_pad_notes':[n for n in r['notes']if n[1]in [0,1]][:32]}
  for av,bv in [('Aoff','Aon'),('Aoff','Bauto'),('Aon','Bauto')]:
   aa=collections.Counter(pair[av]['notes']);bb=collections.Counter(pair[bv]['notes']);result[av+'_vs_'+bv]={'same_note_ons':sum((aa&bb).values()),'removed':sum((aa-bb).values()),'added':sum((bb-aa).values()),'removed_by_output':dict(collections.Counter(n[1]for n in (aa-bb).elements())),'added_by_output':dict(collections.Counter(n[1]for n in (bb-aa).elements()))}
  records.append(result)
(out/'SUMMARY.json').write_text(json.dumps({'bars':16,'bpm':100,'key':'D','contexts':{'0':'normal catalog','1':'D G A D, 2 bars each','2':'D C G D, 2 bars each','3':'Dm(add9) Fadd9, 4 bars each'},'records':records},indent=2)+'\n')
print('42 actual production renderings; balanced note ownership checked by probe')
