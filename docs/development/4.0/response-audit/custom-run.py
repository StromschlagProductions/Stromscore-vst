import subprocess,zipfile,json,csv,io,time
from pathlib import Path
root=Path(__file__).resolve().parent;start=time.monotonic()
for revision in ('pre15','current'):
 binary='/tmp/response-audit/'+revision+'-custom';subprocess.run(['c++','-std=c++17','-O2','-I/tmp/response-audit/'+revision,str(root/'custom.cpp'),'-o',binary],check=True)
 manifest=[]
 with zipfile.ZipFile(root/'results'/('custom_'+revision+'_RAW.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for bank in (1,3,8):
   for seed in (0,7,23):
    for scenario in range(5):
     for grid in range(4):
      name=f'b{bank}-r{seed}-c{scenario}-g{grid}';raw=subprocess.check_output([binary,str(bank),str(seed),str(scenario),str(grid)])
      ledger=set();ons=0
      for r in csv.reader(io.StringIO(raw.decode())):
       if r[0]!='E' or int(r[2]):continue
       key=int(r[3]),int(r[4])
       if int(r[5]):assert key not in ledger;ledger.add(key);ons+=1
       else:assert key in ledger;ledger.remove(key)
      assert not ledger;z.writestr(name+'.csv',raw);manifest.append(dict(case=name,bank=bank,seed=seed,scenario=scenario,grid=grid,note_ons=ons,ledger_balanced=True))
   print(revision,bank,len(manifest),round(time.monotonic()-start,1),flush=True)
 (root/'results'/('custom_'+revision+'_SUMMARY.json')).write_text(json.dumps(manifest,indent=2)+'\n')
