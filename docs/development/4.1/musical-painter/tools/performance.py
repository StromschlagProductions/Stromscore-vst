"""Paired actual-processor CPU/wall timing; run only without local compilers/render jobs."""
from pathlib import Path
import argparse,subprocess,json,gzip,os,statistics,hashlib
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'Source').is_dir());p=argparse.ArgumentParser(description=__doc__);p.add_argument('current',type=Path);p.add_argument('baseline',type=Path);a=p.parse_args();OUT=ROOT/'docs/development/4.1/musical-painter/validation/performance';OUT.mkdir(exist_ok=True)
env=os.environ.copy();env['STROMSCORE_RT_CUSTOM_FILE']=str(ROOT/'docs/development/4.1/musical-painter/comparison-inputs/CUSTOM-Referenz.stromscore-field');cases=[(s,path,block,sr,0)for s in range(12)for path in[0,5]for block in[64,128]for sr in[44100,48000]]+[(s,5,64,48000,1)for s in[0,1,2,3,8,11]]
results=[]
for i,(style,path,block,sr,z)in enumerate(cases):
 for repeat in range(2):
  # Alternate pair order to avoid giving one version every first/warm run.
  for variant in (['baseline','current']if repeat==0 else['current','baseline']):
   name=f'{style}-{path}-{block}-{sr}-z{z}-r{repeat}-{variant}';file=OUT/(name+'.json.gz');exe=a.current if variant=='current'else a.baseline
   if file.exists():d=json.load(gzip.open(file,'rt'))
   else:
    cmd=[str(exe.resolve()),str(style),str(path),str(block),str(sr),'8','23',str(z)];r=subprocess.run(cmd,cwd=ROOT,env=env,capture_output=True,text=True,check=True);d=json.loads(r.stdout);d.update(variant=variant,repeat=repeat,command=cmd)
    d['startup_cpu_us']=next((x['cpu']for x in d['peaks']if x['q']==0),None);d['max_after_start_cpu_us']=max((x['cpu']for x in d['peaks']if x['q']>0),default=0)
    with gzip.open(file,'wt')as f:json.dump(d,f)
   results.append(d)
 if i%12==0:print(i+1,'/',len(cases),flush=True)
(OUT/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n')
summaries={}
for variant in ['baseline','current']:
 d=[x for x in results if x['variant']==variant];summaries[variant]={'runs':len(d),'median_of_case_cpu_statistics':{k:statistics.median(x['cpu'][k]for x in d)for k in ['mean','median','p95','p99','p999','max']},'highest_cpu_us':max(x['cpu']['max']for x in d),'highest_wall_us':max(x['wall']['max']for x in d),'cpu_over_budget':sum(x['cpu']['over_budget']for x in d),'wall_over_budget':sum(x['wall']['over_budget']for x in d),'startup_cpu_over_budget_in_top_peaks':sum(1 for x in d for p in x['peaks']if p['q']==0 and p['cpu']>x['budget_us']),'runs_with_running_cpu_over_budget':sum(any(p['q']>0 and p['cpu']>x['budget_us']for p in x['peaks'])for x in d)}
(OUT/'SUMMARY.json').write_text(json.dumps({'method':'102 paired contexts, each twice; alternating order; 48/44.1kHz64/128samples;102contexts×2repeats×2versions. Medians are across case statistics, not pooled percentiles. No concurrent local builds or other rendering. Musical output need not be equal for intended fixes; full1649comparison is separate.','executables':{k:hashlib.sha256(v.read_bytes()).hexdigest()for k,v in [('current',a.current),('baseline',a.baseline)]},'summaries':summaries},indent=2)+'\n');print(summaries)
