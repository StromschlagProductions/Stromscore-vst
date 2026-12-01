"""Bounded production comparisons for06B, not a full historical test cycle.
Uses the existing probe's real MIDI/material observations, never catalog forcing.
"""
import argparse,subprocess,json,zipfile,collections,struct
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--output',required=True);a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
def vlq(n):
 b=[n&127];n>>=7
 while n:b.insert(0,(n&127)|128);n>>=7
 return bytes(b)
def midi(raw,path):
 rows=[tuple(map(int,l.split(b',')))for l in raw.splitlines()];streams=[[(0,b'\xff\x51\x03'+(600000).to_bytes(3,'big')),(0,b'\xff\x58\x04\x04\x02\x18\x08')]]
 for ch in range(1,17):
  track=[(round(v[0]/30),bytes([(0xb0 if v[5]else 0x90 if v[4]else 0x80)+ch-1,v[3],v[4]]))for v in rows if v[2]==ch]
  if track:streams.append(track)
 data=b'MThd'+struct.pack('>IHHH',6,1,len(streams),960)
 for st in streams:
  track=b'';previous=0
  for tick,event in sorted(st,key=lambda e:e[0]):track+=vlq(tick-previous)+event;previous=tick
  track+=b'\x00\xff\x2f\x00';data+=b'MTrk'+struct.pack('>I',len(track))+track
 path.write_bytes(data)
records=[]
with zipfile.ZipFile(out/'MATERIAL_RAW.zip','w',zipfile.ZIP_DEFLATED)as archive:
 for style in range(8):
  for path in [1,5,6]:
   for version,binary in [('A06A',a.before),('B06B',a.after)]:
    name=f'{style}_P{path}_{version}';r=subprocess.run([binary,str(style),str(path),'32','1','480','1','.1','0','0'],capture_output=True,check=True)
    archive.writestr(name+'.csv',r.stdout);archive.writestr(name+'.jsonl',r.stderr)
    if path in [1,5]:midi(r.stdout,out/(name+'.mid'))
    frames=[json.loads(l)for l in r.stderr.splitlines() if not json.loads(l).get('performance')];rows=[tuple(map(int,l.split(b',')))for l in r.stdout.splitlines()];counts=collections.Counter(v[1]for v in rows if not v[5]and v[4]);plans=[];refs=[set()for _ in range(9)];last=[0]*9;motifs=set();held={};performed=[]
    for v in rows:
     if v[5]:continue
     key=v[2:4]
     if v[4]:assert key not in held;held[key]=v
     else:
      assert key in held;b=held.pop(key);performed.append((b[1],b[3],b[0],v[0]-b[0]))
    assert not held
    for f in frames:
     if not plans or plans[-1][1]!=f['content']:plans.append([f['bar'],f['content'],f['harmony']])
     for role,(kind,identity,content,count,hk,hi,hc) in enumerate(f['sources']):
      if count>last[role]:refs[role].add((hk,hi,hc))
      last[role]=count
     for m in f['motifs']:
      if m[1]!='0':motifs.add(tuple(m))
    figures=[set()for _ in range(9)]
    for role in range(9):
     for bar in range(0,32,2):
      cell=sorted((n for n in performed if n[0]==role and bar*115200<=n[2]<(bar+2)*115200),key=lambda n:(n[2],n[1]))
      if cell:figures[role].add(tuple((n[2]-bar*115200,n[1]-cell[0][1],n[3])for n in cell))
    records.append({'style':style,'path':path,'version':version,'notes':dict(counts),'plans':plans,'physical_source_refs':[sorted(x)for x in refs],'performed_figures':[len(x)for x in figures],'motifs':list(motifs)})
  print('style',style,'production comparison complete',flush=True)
(out/'SUMMARY.json').write_text(json.dumps({'bars':32,'styles':8,'paths':['static','slow','fast'],'reference':'06A musicalcore110c378=1182adf','diagnostic_old_variety_only_reference':.1,'06B_ignores_old_controls':True,'records':records},indent=2)+'\n')
with zipfile.ZipFile(out/'MATERIAL_AB_MIDI.zip','w',zipfile.ZIP_DEFLATED)as z:
 for f in out.glob('*.mid'):z.write(f,f.name)
for f in out.glob('*.mid'):f.unlink()
print('48 actual production renderings complete')
