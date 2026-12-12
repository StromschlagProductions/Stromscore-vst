"""Summarise repeated release measurements without hiding individual outliers."""
import argparse,csv,json,statistics
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('results');p.add_argument('output');a=p.parse_args()
d=json.loads(Path(a.results).read_text());assert d['complete'] and d['all_ordered_bytes_equal']
groups={}
for case in d['comparisons']:
    if case['path']!=0 or case['bars']!=1:continue
    for r in case['results']:
        q0=next((x for x in r['peaks'] if x['q']==0),None)
        key=(case['style'],case['sr'],case['block'],r['mode'])
        groups.setdefault(key,[]).append(dict(start_wall=q0['wall'] if q0 else None,start_cycles=q0['cycles'] if q0 else None,first16_cpu=r['first16_cpu_us'],mean_wall=r['wall']['mean'],median_wall=r['wall']['median'],p95_wall=r['wall']['p95'],p99_wall=r['wall']['p99'],p999_wall=r['wall']['p999'],max_wall=r['wall']['max'],over_wall=r['wall']['over_budget'],mean_cycles=r['cpu_cycles']['mean'],max_cpu=r['cpu']['max'],over_cpu=r['cpu']['over_budget']))
rows=[]
for key,runs in sorted(groups.items()):
    row=dict(zip(('style','sample_rate','block','mode'),key));row['repeats']=len(runs)
    for name in runs[0]:
        values=[x[name] for x in runs if x[name] is not None]
        row[name+('_sum' if name.startswith('over_') else '_worst' if name.startswith('max_') else '_median')]=(sum(values) if name.startswith('over_') else max(values) if name.startswith('max_') else statistics.median(values)) if values else None
    rows.append(row)
out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
with (out/'PERFORMANCE.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
summary={}
for mode in ('4.1','4.2-off','4.2-rec'):
    r=[x for x in rows if x['mode']==mode]
    summary[mode]={n:statistics.median([x[n] for x in r if x[n] is not None]) for n in ('start_wall_median','start_cycles_median','first16_cpu_median','mean_wall_median','p99_wall_median','p999_wall_median','mean_cycles_median')}
    summary[mode].update(max_wall_worst=max(x['max_wall_worst'] for x in r),over_wall_sum=sum(x['over_wall_sum'] for x in r),over_cpu_sum=sum(x['over_cpu_sum'] for x in r))
(out/'PERFORMANCE_SUMMARY.json').write_text(json.dumps(dict(contexts=len(rows)//3,modes=summary,method='Median across repeated runs per context; then median across contexts. Maxima never averaged. q0 startup from recorded peak only if present. Windows GetThreadTimes may be quantised; cycles and wall reported separately.'),indent=2)+'\n')
print(json.dumps(summary,indent=2))
