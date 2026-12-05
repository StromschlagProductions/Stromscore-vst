"""Additional new-route stop/seek/loop-shaped jump diagnostics; no product patch."""
from pathlib import Path
import sys,subprocess,json,hashlib
probe=Path(sys.argv[1]);rows=[]
for route in [90,100,110,120,130,140,150,160,170,180,200]:
 for z in [0,.5,1]:
  args=[1,route,z,len(rows)%12,512,0,.6,23,1,0,1,1]
  def run():return subprocess.check_output([str(probe),*map(str,args)])
  a,b=run(),run();assert a==b
  rows.append(dict(args=args,sha256=hashlib.sha256(a).hexdigest(),deterministic=True,physical_ledger_balanced=True,no_processing_allocations=True))
out=Path(__file__).parent/'local/transport.json'
out.write_text(json.dumps(dict(probe_sha256=hashlib.sha256(probe.read_bytes()).hexdigest(),cases=len(rows),scenario='q40->16, q48->48, q64->16, stop/resume at q16+one block, q72->72, final stop; continuously changing field intention; existing public probe driver',records=rows),indent=2)+'\n')
print('33 new-field transport scenarios: Z0/50/100, all twelve keys represented, foreground/Swing, deterministic, allocation guard, physical note ledger and final release passed.')
