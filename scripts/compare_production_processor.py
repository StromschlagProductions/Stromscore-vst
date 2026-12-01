"""Actual processor regression against the frozen 5ed30a1 executable.
Old executable has only the original 48 kHz CLI and a six-style profile-cycle
benchmark. Exclude that benchmark; compare all seven fixed styles + Pop/Rock.
"""
from pathlib import Path
import itertools,json,subprocess,sys
before,after=map(Path,sys.argv[1:3]);records=[]
for(p,g),b,s in itertools.product([(p,0)for p in range(7)]+[(0,1)],(64,128,256,512,1024),(0,1,2,3,4,6)):
 args=[p,g,b,s,32,1,0,0];pair=[]
 for binary in(before,after):
  result=subprocess.run([str(binary),*map(str,args)],check=True,capture_output=True,text=True)
  pair.append(json.loads(result.stdout)['digest'])
 assert pair[0]==pair[1],(args,pair)
 records.append(dict(args=args,digest=pair[0]))
 if len(records)%40==0:print(len(records),flush=True)
Path(sys.argv[3]).write_text(json.dumps(dict(reference=sys.argv[4] if len(sys.argv)>4 else '5ed30a1',passed=len(records),comparison='Complete actual-processor event-stream deterministic hashes (not just note counts); 48 kHz, aligned render end',cases=records),indent=2)+'\n')
