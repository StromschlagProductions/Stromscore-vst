"""Compare complete physical note/CC text streams; no timing rounding or tolerance."""
from pathlib import Path
import concurrent.futures,hashlib,json,os,subprocess,sys,struct
old,new,field=sys.argv[1:4]
output=Path(__file__).parent/'results/EXACT_MIDI_CC.json'
jobs=[(p,path,grid,z,0)for p in range(9)for path in range(15)for grid in [0,1,3]for z in [0,.5,1]]
jobs += [(p,path,grid,z,.37)for p in range(9)for path in [0,6,8]for grid in [0,1,3]for z in [0,.5,1]]
jobs=[(*j,None)for j in jobs]
bits=struct.unpack("I",struct.pack("f",.6))[0]
boundaries=[struct.unpack("f",struct.pack("I",bits+i))[0]for i in [-1,0,1]]
jobs += [(p,8,0,z,swing,y)for p in range(9)for z in [0,.5,1]for swing in [0,.37]for y in boundaries]
def compare(args):
 p,path,grid,z,swing,y=args;env=dict(os.environ,STROMSCORE_AUDIT_CC='1',STROMSCORE_AUDIT_SWING=str(swing))
 if y is not None:env["STROMSCORE_AUDIT_Y"]=str(y)
 more=[field]if p==8 else []
 streams=[subprocess.check_output([exe,*map(str,[p,path,grid,z]),*more],env=env)for exe in [old,new]]
 streams=[b'\n'.join(l for l in s.splitlines()if l.startswith((b'E,',b'C,')))for s in streams]
 assert streams[0]==streams[1],('MIDI/CC mismatch',args)
 return dict(input=args,sha256=hashlib.sha256(streams[0]).hexdigest(),events=streams[0].count(b'\n')+bool(streams[0]))
with concurrent.futures.ThreadPoolExecutor(2)as pool:results=list(pool.map(compare,jobs))
output.write_text(json.dumps({'reference':'71d9673','cases':len(results),'exact_event_clock_precision':17,'compared_before_hashing':True,'swing':[0,.37],'intensity_boundaries':boundaries,'results':results},indent=2)+'\n')
print(len(results),'exact complete note/CC streams matched, including swing and the same frozen remembered CUSTOM input')
