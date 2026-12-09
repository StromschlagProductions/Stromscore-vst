#!/usr/bin/env python3
"""Offline paired real-processor measurements and SMF listening exports (stdlib only)."""
import argparse, csv, gzip, hashlib, json, os, struct, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
p = argparse.ArgumentParser()
p.add_argument('probe', type=Path)
p.add_argument('baseline', type=Path)
p.add_argument('output', type=Path)
p.add_argument('--suite', choices=['controls','performance','listening'], default='controls')
a = p.parse_args(); a.output.mkdir(parents=True, exist_ok=True)
env = os.environ.copy(); env['STROMSCORE_RT_CUSTOM_FILE'] = str(ROOT/'docs/development/4.0/morph-m62/listening/M62-vorbereitet.stromscore-field')
styles = [0,1,2,3,4,5,6,7,8,9,10,11]
results=[]
def run(exe, style, path, block, sr, bars, z, mode, name, dump=False):
    target=a.output/(name+'.csv') if dump else None
    args=[str(exe.resolve()),str(style),str(path),str(block),str(sr),str(bars),'23',str(z),str(target) if target else '-',str(mode)]
    done=subprocess.run(args,env=env,cwd=ROOT,text=True,capture_output=True,check=True)
    data=json.loads(done.stdout); data.update(mode=mode,executable=str(exe.name))
    with gzip.open(a.output/(name+'.json.gz'),'wt',encoding='utf-8') as f:json.dump(data,f)
    return data,target

def vlq(n):
    out=[n&127];n>>=7
    while n:out.insert(0,(n&127)|128);n>>=7
    return bytes(out)
def midi(source, destination, sr):
    tracks={}; held={}; stats={}
    for row in csv.reader(source.open()):
        sample=int(row[0]);message=bytes(map(int,row[1:]));ch=(message[0]&15)+1;tick=round(sample*960/(sr*.6))
        tracks.setdefault(ch,[]).append((tick,message))
        if message[0]&240 in (128,144):
            st=stats.setdefault(ch,dict(attacks=0,held_ticks=0,min_note=128,max_note=-1));key=(ch,message[1]);on=message[0]&240==144 and message[2]>0
            if on:
                if key in held:raise ValueError('duplicate physical MIDI key')
                held[key]=tick;st['attacks']+=1;st['min_note']=min(st['min_note'],message[1]);st['max_note']=max(st['max_note'],message[1])
            else:
                if key not in held:raise ValueError('unowned MIDI note-off')
                st['held_ticks']+=tick-held.pop(key)
    if held:raise ValueError('hanging notes in actual output')
    chunks=[]
    for ch,events in sorted(tracks.items()):
        body=b'\0\xff\x51\x03\x09\x27\xc0';name=f'MIDI {ch}'.encode();body+=b'\0\xff\x03'+vlq(len(name))+name;last=0
        for tick,message in events:body+=vlq(tick-last)+message;last=tick
        body+=b'\0\xff\x2f\0';chunks.append(b'MTrk'+struct.pack('>I',len(body))+body)
    destination.write_bytes(b'MThd'+struct.pack('>IHHH',6,1,len(chunks),960)+b''.join(chunks));return stats

if a.suite=='controls':
    for style in styles:
      for path in (0,5):
       for block,sr in ((64,44100),(64,48000),(128,48000)):
        name=f'{style}-{path}-{block}-{sr}'
        old,of=run(a.baseline,style,path,block,sr,16,0,0,name+'-600748d',True)
        new,nf=run(a.probe,style,path,block,sr,16,0,0,name+'-p1-off',True)
        ob,nb=of.read_bytes(),nf.read_bytes()
        if ob!=nb:raise ValueError(name+' MIDI/CC differs from 600748d')
        results.append(dict(case=name,equal=True,sha256=hashlib.sha256(ob).hexdigest()));of.unlink();nf.unlink()
elif a.suite=='performance':
    # Sequential: avoid contaminating block maxima with a competing probe.
    for style in styles:
     for path in (0,5):
      for block,sr in ((64,44100),(64,48000),(128,44100),(128,48000)):
       for mode in range(4):
        name=f'{style}-{path}-{block}-{sr}-{mode}'
        data,_=run(a.probe,style,path,block,sr,8,0,mode,name)
        results.append({k:data[k] for k in ('style','path','block','sr','mode','digest','cpu','wall','cpu_cycles','budget_us')})
    # Repeat known expensive contexts at high UNRUHE; do not discard outliers.
    for repeat in range(2):
     for style in (2,3,10):
      for mode in (0,3):
       data,_=run(a.probe,style,5,64,48000,32,1,mode,f'repeat-{repeat}-{style}-{mode}')
       results.append(dict(repeat=repeat,**{k:data[k] for k in ('style','path','block','sr','mode','digest','cpu','wall','cpu_cycles','budget_us')}))
else:
    for style in styles:
     for path in (0,5):
      for mode in (0,3):
       name=f'style-{style}-path-{path}-palette-{mode}'
       data,source=run(a.probe,style,path,128,48000,32,0,mode,name,True)
       stats=midi(source,a.output/(name+'.mid'),48000)
       results.append(dict(name=name,digest=data['digest'],channels=stats));source.unlink()
    for style,z in ((2,.65),(3,.3),(6,.15),(11,.5)):
      for mode in (0,3):
       name=f'style-{style}-path-5-unrest-{z}-palette-{mode}'
       data,source=run(a.probe,style,5,128,48000,32,z,mode,name,True)
       stats=midi(source,a.output/(name+'.mid'),48000)
       results.append(dict(name=name,digest=data['digest'],channels=stats));source.unlink()
(a.output/'results.json').write_text(json.dumps(results,indent=2)+'\n')
print(f'PASS {a.suite}: {len(results)} actual processor runs/pairs')
