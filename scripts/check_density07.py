"""Targeted production MIDI tests for the DICHTE control, not a full CI cycle."""
import argparse,subprocess,json,collections,zipfile,struct
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--output',required=True);a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
names=['Neutral','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Dark Synth','Jerry Goldsmith','80s Pop-Rock']
def vlq(n):
 b=[n&127];n>>=7
 while n:b.insert(0,(n&127)|128);n>>=7
 return bytes(b)
def midi(raw):
 rows=[tuple(map(int,l.split(b',')))for l in raw.splitlines()];streams=[[(0,b'\xff\x51\x03'+(600000).to_bytes(3,'big')),(0,b'\xff\x58\x04\x04\x02\x18\x08')]]
 for ch in range(1,17):
  track=[(round(v[0]/30),bytes([(0xb0 if v[5]else 0x90 if v[4]else 0x80)+ch-1,v[3],v[4]]))for v in rows if v[2]==ch]
  if track:streams.append(track)
 data=b'MThd'+struct.pack('>IHHH',6,1,len(streams),960)
 for st in streams:
  track=b'';previous=0
  for tick,event in sorted(st,key=lambda e:e[0]):track+=vlq(tick-previous)+event;previous=tick
  track+=b'\x00\xff\x2f\x00';data+=b'MTrk'+struct.pack('>I',len(track))+track
 return data
records=[];regressions=0
with zipfile.ZipFile(out/'DENSITY_RAW.zip','w',zipfile.ZIP_DEFLATED)as rawzip,zipfile.ZipFile(out/'DENSITY_MIDI.zip','w',zipfile.ZIP_DEFLATED)as midzip:
 for style in range(8):
  for path in [0,1,2,5]:
   args=[str(style),str(path),'16','1','480','1','.1','0','0','0'];baseline=subprocess.run([a.before]+args,capture_output=True,check=True)
   for density in [0,.25,.6,1]:
    r=subprocess.run([a.after]+args+[str(density)],capture_output=True,check=True);name=f'{style}_{names[style].replace(" ","_")}_P{path}_D{density}'
    if density==1:assert r.stdout==baseline.stdout,(style,path,'100 percent changed');regressions+=1
    rawzip.writestr(name+'.csv',r.stdout);rawzip.writestr(name+'.jsonl',r.stderr)
    if path in [1,2]and density in [0,1]:midzip.writestr(name+'.mid',midi(r.stdout))
    rows=[tuple(map(int,l.split(b',')))for l in r.stdout.splitlines()];notes=[x for x in rows if not x[5]and x[4]];counts=collections.Counter(x[1]for x in notes);held={};times=[0]*9;active=[0]*9;last=0;concurrency=0;weighted=0;peak=0;gaps=[];silence=0;performed=[]
    for row in rows:
     at,o,ch,n,velocity,kind=row
     if kind:continue
     duration=at-last
     for role,value in enumerate(active):
      if value:times[role]+=duration
     if concurrency:weighted+=concurrency*duration
     elif duration:silence+=duration
     last=at;key=(ch,n)
     if velocity:assert key not in held;held[key]=row;active[o]+=1
     else:
      assert key in held;start=held.pop(key);active[start[1]]-=1;performed.append((start[1],start[3],start[0],at-start[0],start[4]))
     concurrency=sum(value>0 for value in active);peak=max(peak,concurrency)
    assert not held
    frames=[json.loads(l)for l in r.stderr.splitlines()if not json.loads(l).get('performance')];plans=[]
    for f in frames:
     if not plans or plans[-1][1]!=f['content']:plans.append([f['bar'],f['content'],f['harmony']])
    assert notes,(style,path,density,'silent')
    records.append({'style':style,'name':names[style],'path':path,'density':density,'note_ons':dict(counts),'role_sounding_percent':[round(t/(16*115200)*100,3)for t in times],'mean_concurrent_outputs':round(weighted/(16*115200),3),'peak_concurrent_outputs':peak,'total_silence_percent':round(silence/(16*115200)*100,3),'harmony':plans,'first_notes':performed[:24]})
  print(names[style],'four positions/paths and four densities passed',flush=True)
(out/'SUMMARY.json').write_text(json.dumps({'bars':16,'sample_rate':48000,'bpm':100,'key':'D','meter':'4/4','100_percent_byte_exact_cases':regressions,'records':records},ensure_ascii=False,indent=2)+'\n')
print('32 byte-exact reference regressions; 128 density production renderings; balanced note ownership')
