"""CC supplement: measure note parity rather than assume it in old engines."""
import subprocess,csv,io,zipfile,json
from pathlib import Path
root=Path(__file__).resolve().parent;v=root/'results';results=[]
for ref in ('v3','auto06','current'):
 binary='/tmp/response-audit/'+ref+'-cc'
 if not Path(binary).exists():subprocess.run(['c++','-std=c++17','-O2','-I/tmp/response-audit/'+ref,str(root/'probe.cpp'),'-o',binary],check=True)
 old=zipfile.ZipFile(v/(ref+'_RAW.zip'));existing={}
 if (v/(ref+'_CC_RAW.zip')).exists():
  with zipfile.ZipFile(v/(ref+'_CC_RAW.zip')) as z:existing={n:z.read(n) for n in z.namelist()}
 with zipfile.ZipFile(v/(ref+'_CC_RAW.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for style in(1,3):
   for seed in(0,7,23):
    for scenario in(0,4,6):
     name=f's{style}-r{seed}-c{scenario}-g0-m0';raw=existing.get(name+'.csv')
     if raw is None:raw=subprocess.check_output([binary,str(style),str(seed),str(scenario),'0','0','64','1'])
     z.writestr(name+'.csv',raw);rs=list(csv.reader(io.StringIO(raw.decode())))
     es=[r for r in rs if r[0]=='E'];base=list(csv.reader(io.StringIO(old.read(name+'.csv').decode())))
     a=[r for r in es if r[2]=='0'];b=[r for r in base if r[0]=='E' and r[2]=='0'];same=a==b
     controllers=[]
     for output in(0,2,7,8):
      for cc in(1,11):
       points=[(int(r[1])/48000,int(r[5])) for r in es if r[2]=='1' and int(r[4])==cc and int(r[6])==output]
       controllers.append(dict(output=output,cc=cc,count=len(points),minimum=min((p[1] for p in points),default=None),maximum=max((p[1] for p in points),default=None)))
     results.append(dict(reference=ref,case=name,note_events_unchanged=same,first_difference=next(([x,y] for x,y in zip(a,b) if x!=y),None),controllers=controllers))
(v/'CC_SUMMARY.json').write_text(json.dumps(results,indent=2)+'\n')
print({ref:sum(x['note_events_unchanged'] for x in results if x['reference']==ref) for ref in ('v3','auto06','current')})
