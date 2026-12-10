from pathlib import Path
import json,statistics,collections
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';O=D/'measurements';rows=json.loads((O/'RESULTS.json').read_text());variants=sorted({v['phase']for v in rows})
def pct(a,q):
 a=sorted(a);return a[int((len(a)-1)*q)]
def stats(a):return dict(n=len(a),mean=statistics.mean(a),median=statistics.median(a),p95=pct(a,.95),p99=pct(a,.99),p999=pct(a,.999),maximum=max(a))
summary={};by={(r['phase'],r['style'],r['block'],r['sr'],r['rep']):r for r in rows}
for phase in variants:
 rr=[r for r in rows if r['phase']==phase];p={}
 for style in sorted({r['style']for r in rr}):
  for b in(64,128):
   for sr in(44100,48000):
    a=[r for r in rr if r['style']==style and r['block']==b and r['sr']==sr];case={}
    for i,first in enumerate(a[0]['starts']):
     case[first['name']]={k:stats([r['starts'][i][k]for r in a])for k in('first_cpu_us','first_wall_us','cpu_sum4_us','cpu_sum32_us','cpu_max_next31_us','wall_max32_us')}
    case['whole_run']={k:stats([r['timing']['cpu'][k]for r in a])for k in('mean','median','p95','p99','p999','max','over_budget')};case['budget_us']=b*1e6/sr;case['style_name']=a[0]['style_name'];p[f's{style}-b{b}-sr{sr}']=case
 summary[phase]=p
(O/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
# Paired per-configuration/repetition deltas, with per-style/case medians in SUMMARY.
comparisons={}
for phase in variants:
 if phase=='current':continue
 pairs=[(r,by['current',r['style'],r['block'],r['sr'],r['rep']])for r in rows if r['phase']==phase];comparison={}
 for i,name in enumerate([s['name']for s in pairs[0][0]['starts']]):
  comparison[name]={}
  for key in('first_cpu_us','cpu_sum4_us','cpu_sum32_us','cpu_max_next31_us'):
   deltas=[100*(r['starts'][i][key]/old['starts'][i][key]-1)for r,old in pairs];comparison[name][key]=stats(deltas)
 comparison['ordered_hash_differences']=sum(r['timing']['hash']!=old['timing']['hash']for r,old in pairs);comparisons[phase]=comparison
(O/'PAIRED_COMPARISONS.json').write_text(json.dumps(comparisons,indent=2)+'\n')
# Reduced report table: the most demanding sample budget, 64 samples/48 kHz.
lines=['| Stil | 600748d | vor A2 | 11425be | Motiv-Kürzung | beide Kürzungen |','|---|---:|---:|---:|---:|---:|']
for s in range(12):
 key=f's{s}-b64-sr48000';vals=[summary[v][key]['loaded-first-play']['first_cpu_us']['median']for v in('history600','preA2','current','startup-short','startup-chase')];lines.append('| '+summary['current'][key]['style_name']+' | '+' | '.join(f'{v:.1f}'for v in vals)+' |')
(O/'TABLE.md').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines))
for phase in('startup-short','startup-chase','history600','preA2'):
 print(phase,'first',comparisons[phase]['loaded-first-play']['first_cpu_us'],'sum32',comparisons[phase]['loaded-first-play']['cpu_sum32_us'])
