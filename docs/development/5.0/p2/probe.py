#!/usr/bin/env python3
"""P1-exakte MIDI/CC-Kontrollen und P2-Blockmessung am tatsächlichen Prozessor."""
import argparse,gzip,hashlib,json,os,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[4]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('probe',type=Path);p.add_argument('baseline',type=Path);p.add_argument('output',type=Path)
p.add_argument('--suite',choices=['controls','performance'],default='controls');a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
env=os.environ.copy();env['STROMSCORE_RT_CUSTOM_FILE']=str(root/'docs/development/4.0/morph-m62/listening/M62-vorbereitet.stromscore-field')
results=[]
def run(exe,style,path,block,sr,colour,automatic,name,dump=False,bars=8):
 target=a.output/(name+'.csv') if dump else None
 cmd=[str(exe.resolve()),str(style),str(path),str(block),str(sr),str(bars),'23','0',str(target) if target else '-',str(colour),str(automatic)]
 process=subprocess.run(cmd,cwd=root,env=env,capture_output=True,text=True,check=True)
 data=json.loads(process.stdout);data.update(colours=colour,articulations=automatic)
 with gzip.open(a.output/(name+'.json.gz'),'wt') as f:json.dump(data,f)
 return data,target
for style in range(12):
 for path in [0,5]:
  for block in [64,128]:
   for sr in [44100,48000]:
    case=f'{style}-{path}-{block}-{sr}'
    if a.suite=='controls':
     for colour in [0,3]:
      old,oldfile=run(a.baseline,style,path,block,sr,colour,0,case+f'-{colour}-p1',True)
      new,newfile=run(a.probe,style,path,block,sr,colour,0,case+f'-{colour}-p2-off',True)
      left,right=oldfile.read_bytes(),newfile.read_bytes()
      if left!=right:raise SystemExit('P1-MIDI/CC-Abweichung: '+case+f' Farben {colour}')
      results.append(dict(case=case,colours=colour,equal=True,sha256=hashlib.sha256(left).hexdigest()))
      for f in [oldfile,newfile]:
       with gzip.open(str(f)+'.gz','wb') as out:out.write(f.read_bytes())
       f.unlink()
    else:
     for automatic in [1,2]:
      data,_=run(a.probe,style,path,block,sr,3,automatic,case+f'-auto-{automatic}')
      results.append(data)
(a.output/'results.json').write_text(json.dumps(results,indent=2)+'\n')
print(f'P2 {a.suite}: {len(results)} Fälle bestanden; keine musikalische Qualitätsbehauptung aus CPU-Zahlen.')
