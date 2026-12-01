"""Compare old genre switches with the new explicit style-identity switches."""
from pathlib import Path
import subprocess,tempfile,json,collections,hashlib
from reference_headers import header_snapshot
root=Path(__file__).resolve().parents[1];out=root/'docs/development/4.0/STYLE_SWITCH_AUDIT.json';rows=[]
with tempfile.TemporaryDirectory()as tmp:
 tmp=Path(tmp)
 for n,d in header_snapshot(root,'v3.0').items():(tmp/n).write_bytes(d)
 binaries=[]
 for name,headers,flags in [('before',tmp,[]),('after',root/'Source',['-DSTROMSCORE_UNIFIED_STYLES'])]:
  binary=tmp/name;subprocess.run(['c++','-std=c++17','-O2',*flags,'-I',str(headers),str(root/'tools/style_transition_probe.cpp'),'-o',str(binary)],check=True);binaries.append(binary)
 for profile in range(7):
  raw=[subprocess.check_output([str(b),str(profile)])for b in binaries];events=[[tuple(map(int,l.split(b',')))for l in r.splitlines()]for r in raw]
  assert [e for e in events[0]if e[0]<921600]==[e for e in events[1]if e[0]<921600],('before first switch',profile)
  for es in events:
   ledger=collections.Counter()
   for at,output,ch,n,value,kind in es:
    if kind:continue
    ledger[(output,ch,n)]+=1 if value else -1
    assert ledger[(output,ch,n)]>=0,('orphan',profile,at)
   assert all(v==0 for v in ledger.values()),('stuck',profile)
  c=[collections.Counter(es)for es in events];removed=list((c[0]-c[1]).elements());added=list((c[1]-c[0]).elements())
  rows.append({'score_profile':profile,'bars':32,'switch_bars':[8,16,24],'before_first_switch_byte_identical':True,'all_events_equal':raw[0]==raw[1],'before_events':len(events[0]),'after_events':len(events[1]),'removed_count':len(removed),'added_count':len(added),'removed_examples':removed[:10],'added_examples':added[:10],'before_sha256':hashlib.sha256(raw[0]).hexdigest(),'after_sha256':hashlib.sha256(raw[1]).hexdigest(),'balanced_notes':True})
  print('Style switch',profile,'removed',len(removed),'added',len(added),flush=True)
out.write_text(json.dumps({'reference':'v3.0','new_semantics':'Explicit style changes use existing full profile reset, including voicing and motif history. Old genre-only switches did not reset the profile identity.','cases':rows},indent=2)+'\n')
