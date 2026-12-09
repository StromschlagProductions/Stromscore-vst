"""Repeat both largest measured contexts and two planning controls; retain all samples."""
from pathlib import Path
import json,subprocess,os,gzip
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());P=R/'docs/development/4.1/musical-painter/validation/performance';D=P/'outlier-repeats';D.mkdir(exist_ok=True)
exes={'baseline':'/workspace/work/painter-perf-baseline/probe','current':'/workspace/work/build-painter/RealtimeRegressionProbe_artefacts/Release/RealtimeRegressionProbe'}
cases=[(7,5,64,44100,0),(4,5,64,44100,0),(2,5,64,48000,1),(8,0,128,44100,0)];records=[]
for style,path,block,sr,z in cases:
 for repeat in range(4):
  for variant in (['baseline','current']if repeat%2==0 else ['current','baseline']):
   c=[exes[variant],str(style),str(path),str(block),str(sr),'8','23',str(z)];run=subprocess.run(c,capture_output=True,text=True,check=True,cwd=R);d=json.loads(run.stdout);d.update(variant=variant,repeat=repeat,command=c);records.append(d)
   with gzip.open(D/f'{style}-{path}-{block}-{sr}-{z}-{repeat}-{variant}.json.gz','wt')as f:json.dump(d,f)
   print(style,repeat,variant,d['cpu']['max'],d['peaks'][0]['q'],flush=True)
(P/'OUTLIER_REPEATS.json').write_text(json.dumps(records,indent=2)+'\n')
