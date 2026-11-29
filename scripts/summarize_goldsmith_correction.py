"""Summarize the native before/after production audit without a musical quota."""
from pathlib import Path
import json,collections
R=Path(__file__).resolve().parents[1];D=R/'docs/research/jerry-goldsmith/P1_CORRECTION';data=json.loads((D/'PRODUCTION.json').read_text());cases=data['cases']
inv=json.loads((D.parent/'TECHNICAL_INVENTORY.json').read_text());names={str(v):r['id']for r in inv['records']for v in r['runtime']}
def stats(rows):
 result={}
 for role in ('LB','KB','TU'):
  result[role]={}
  for label in ('before','after'):
   values=[r[label]['note_ons'].get(role,0)for r in rows];first=[r[label]['first_quarters'][role]for r in rows if role in r[label]['first_quarters']]
   result[role][label]={'cases':len(rows),'active_cases':sum(v>0 for v in values),'note_ons':sum(values),'mean_gate':sum(r[label]['gate'][role]for r in rows)/len(rows),'mean_first_quarters_active_cases':sum(first)/len(first)if first else None}
 return result
summary={'reference':'6e49982','case_count':len(cases),'bass':stats([r for r in cases if r['kind']=='bass']),'tupfer':stats([r for r in cases if r['kind']=='tupfer']),'dynamic':stats([r for r in cases if r['kind']=='dynamic']),'low_y':{str(y):stats([r for r in cases if r['kind']=='bass'and r['args'][21]==y])for y in(0,.05,.1,.15,.2,.25,.3)},'sources':{}}
for label in('before','after'):
 played=collections.Counter();admitted=set();reasons=collections.Counter()
 for r in cases:
  played.update(r[label]['played']);admitted.update(r[label]['admitted']);reasons.update(r[label]['rejections'])
 summary['sources'][label]={'played':{names.get(k,k):v for k,v in played.items()},'admitted_at_observation_points':sorted(names.get(k,k)for k in admitted),'eligibility_snapshot_reasons':dict(reasons)}
summary['protected_changes']=data.get('changed_protected',[]);summary['simultaneous_order_differences']=sum(not r.get('other_role_order_identical',True)for r in cases)
(D/'SUMMARY.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n');print(json.dumps(summary,indent=2,ensure_ascii=False))
