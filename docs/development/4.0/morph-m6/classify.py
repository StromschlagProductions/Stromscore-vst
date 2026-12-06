from pathlib import Path
import json,subprocess,zipfile,sys
p=Path(__file__).parent/'handover';cases=json.loads((p/'CANDIDATES.json').read_text());result=[]
with zipfile.ZipFile(p/'DETAILS.zip','w',zipfile.ZIP_DEFLATED)as archive:
 for c in cases:
  raw=subprocess.check_output([sys.argv[1],*map(str,c['args'])]);archive.writestr('-'.join(map(str,c['args']))+'.csv',raw)
  last_source=0;entry=0
  for l in raw.decode().splitlines():
   x=l.split(',')
   if x[0]!='S':continue
   t,o,claims,source,gate,on,reason,remaining,minimum,due,retire,complete=map(float,x[1:])
   if o!=c['output']:continue
   if source!=last_source:entry=t-.125;last_source=source
   if not gate or claims or not on:continue
   why='old complete cell retired before agreed adoption'if retire>=0 and t*960>=retire else 'newly selected gate remainder shorter than instrument minimum'if remaining<minimum and t-entry<=.125+1e-8 else 'UNRESOLVED'
   result.append(dict(args=c['args'],output=int(o),quarter=t,source=int(source),source_selected_after=entry,remaining_ticks=remaining,min_ticks=minimum,adopt_at=due/960,retire_at=retire/960,complete_cell=bool(complete),classification=why))
(p/'CLASSIFICATION.json').write_text(json.dumps(result,indent=2)+'\n');print({r['classification']:sum(v['classification']==r['classification']for v in result)for r in result})
