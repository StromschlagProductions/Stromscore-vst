from pathlib import Path
import json,statistics,collections,csv
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';O=D/'measurements-final';a=json.loads((O/'RESULTS.json').read_text());confirm=json.loads((D/'confirmation-final/RESULTS.json').read_text());old=json.loads((D/'measurements/RESULTS.json').read_text())
def stats(v):
 s=sorted(v)
 return dict(n=len(s),mean=statistics.mean(s),median=statistics.median(s),p95=s[int((len(s)-1)*.95)],p99=s[int((len(s)-1)*.99)],p999=s[int((len(s)-1)*.999)],maximum=max(s))
phases=('current','startup-chase','startup-rank');by={(v['phase'],v['case']):v for v in a};summary={};pairs={}
for phase in phases:
 rr=[r for r in a if r['phase']==phase];p={}
 for s in range(12):
  for b in(64,128):
   for sr in(44100,48000):
    rows=[r for r in rr if r['style']==s and r['block']==b and r['sr']==sr];case={}
    for i,first in enumerate(rows[0]['starts']):
     case[first['name']]={k:stats([r['starts'][i][k]for r in rows])for k in('first_cpu_us','first_wall_us','cpu_sum4_us','cpu_sum32_us','cpu_max_next31_us','wall_max32_us')}
    case['whole_run']={k:stats([r['timing']['cpu'][k]for r in rows])for k in('mean','median','p95','p99','p999','max','over_budget')};case['outside_startup_mean_cpu_us']=stats([r['timing']['outside_startup_mean_cpu_us']for r in rows]);case['budget_us']=b*1e6/sr;case['style_name']=rows[0]['style_name'];p[f's{s}-b{b}-sr{sr}']=case
 summary[phase]=p
 if phase!='current':
  pp=[(r,by['current',r['case']])for r in rr];pairs[phase]={name:{k:stats([100*(r['starts'][i][k]/ref['starts'][i][k]-1)for r,ref in pp])for k in('first_cpu_us','cpu_sum4_us','cpu_sum32_us','cpu_max_next31_us')}for i,name in enumerate(v['name']for v in pp[0][0]['starts'])}
(O/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');(O/'PAIRED_COMPARISONS.json').write_text(json.dumps(pairs,indent=2)+'\n')
# Avoid conflating quiet corners, normal point and special 20-start series.
confirm_summary={}
for r in confirm:
 key=f"s{r['style']}-b{r['block']}-sr{r['sr']}-x{r['x']}-y{r['y']}-z{r['z']}";confirm_summary.setdefault(key,{})
for key in confirm_summary:
 for phase in('current','startup-rank'):
  rows=[r for r in confirm if r['phase']==phase and f"s{r['style']}-b{r['block']}-sr{r['sr']}-x{r['x']}-y{r['y']}-z{r['z']}"==key];ss={k:stats([r[k]for r in rows])for k in('first_cpu_us','first_wall_us','cpu_sum32_us','max_next31_cpu_us')};ss['first_cpu_over_budget']=sum(r['first_cpu_us']>r['block']*1e6/r['sr']for r in rows);ss['first_wall_over_budget']=sum(r['first_wall_us']>r['block']*1e6/r['sr']for r in rows);confirm_summary[key][phase]=ss
(D/'confirmation-final/STATISTICS.json').write_text(json.dumps(confirm_summary,indent=2)+'\n')
lines=['| Stil | 11425be | S1+S2 | S1+S2+S3 | Änderung zu 11425be |','|---|---:|---:|---:|---:|']
for s in range(12):
 key=f's{s}-b64-sr48000';vals=[summary[v][key]['loaded-first-play']['first_cpu_us']['median']for v in phases];lines.append('| '+summary['current'][key]['style_name']+' | '+' | '.join(f'{v:.1f}'for v in vals)+f' | {100*(vals[-1]/vals[0]-1):+.1f} % |')
(O/'TABLE.md').write_text('\n'.join(lines)+'\n');print('\n'.join(lines))
# Budget/peak context. Whole-run statistics include transport; use exact sample membership for windows.
context={}
for phase in phases:
 rr=[r for r in a if r['phase']==phase];budget={}
 for b in(64,128):
  rows=[r for r in rr if r['block']==b];cold=[r['starts'][0]for r in rows];total_cpu=sum(r['timing']['cpu']['over_budget']for r in rows);total_wall=sum(r['timing']['wall']['over_budget']for r in rows);window_cpu=window_wall=0;worst=[]
  for r in rows:
   captured=list(csv.DictReader((O/phase/r['case']/'startup.csv').open()));playing={v['index']for v in r['starts']};window_cpu+=sum(float(v['cpu_us'])>r['timing']['budget_us']for v in captured if int(float(v['section']))in playing);window_wall+=sum(float(v['wall_us'])>r['timing']['budget_us']for v in captured if int(float(v['section']))in playing)
   worst.extend(dict(case=r['case'],**p)for p in r['timing']['peaks'])
  budget[b]=dict(runs=len(rows),first_play_cpu=stats([v['first_cpu_us']for v in cold]),first_play_cpu_over_budget=sum(r['starts'][0]['first_cpu_us']>r['timing']['budget_us']for r in rows),whole_cpu_over_budget=total_cpu,whole_wall_over_budget=total_wall,playing_startup_window_cpu_over_budget=window_cpu,playing_startup_window_wall_over_budget=window_wall,largest_peaks=sorted(worst,key=lambda v:v['cpu_us'],reverse=True)[:20])
 context[phase]=budget
(O/'BUDGETS_AND_PEAKS.json').write_text(json.dumps(context,indent=2)+'\n')
print('complete final analysis')
