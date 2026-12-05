"""Lower 20% actual automatic production output, existing 16-bar baseline map."""
from pathlib import Path
import sys,json,gzip,zipfile,subprocess,concurrent.futures,csv,time
here=Path(__file__).resolve().parent;out=here/'results';base=here.parent/'field-distribution'/'results'
sys.path.insert(0,str(base.parent));from metrics import metrics
binary=sys.argv[1];points=(0,.02,.05,.08,.1,.12,.15,.2)
for style in range(8):
 values=[];begin=time.monotonic()
 cases=[]
 for z in (0,1):
  for r in json.load(gzip.open(base/f'map-s{style}-z{z}.json.gz','rt')):
   if r['x'] in points and r['y'] in points:cases.append(dict(style=style,x=r['x'],y=r['y'],z=z,case=r['case'],before=r))
 def run(c):
  raw=subprocess.check_output([binary,'render',str(style),'0','0','0',str(c['z']),'16','0',str(c['x']),str(c['y'])]);return c,raw,metrics(raw)
 with zipfile.ZipFile(out/f'fine-s{style}_RAW.zip','w',zipfile.ZIP_DEFLATED) as archive,concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  for c,raw,m in pool.map(run,cases):archive.writestr(c['case'],raw);values.append(dict(**c,after=m))
 with gzip.open(out/f'fine-s{style}.json.gz','wt') as f:json.dump(values,f)
 print(style,len(values),round(time.monotonic()-begin,1),'s',flush=True)
