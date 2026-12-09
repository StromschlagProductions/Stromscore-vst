"""Prüft Forschungsartefakte; kein Produktbuild, keine neue Runtime-Abnahme."""
from pathlib import Path
import json,gzip,csv,hashlib,struct,zipfile,subprocess,re
P=Path(__file__).resolve().parents[1];ROOT=P.parents[2]
results={}
r=json.loads((P/'CASE_RESULTS.json').read_text());names=json.loads((P/'measurements/cases.json').read_text());assert len(r)==len(names)==393 and len(set(names))==393
assert all(not x['errors']for x in r);assert sum(v['zero_gates']for x in r for v in x['roles'].values())==746
results['natural_cases']=393;results['bars']=sum(x['bars']for x in r);results['stored_ledger_errors']=0;results['zero_gate_events']=746
# Independent generic SMF reader against complete CSV sequence, including equal-time order.
def read_vlq(b,i):
 value=0
 for _ in range(4):
  q=b[i];i+=1;value=(value<<7)|(q&127)
  if not q&128:return value,i
 raise AssertionError('VLQ')
checks=[]
for m in json.loads((P/'listening/MANIFEST.json').read_text()):
 f=P/'listening'/m['file'];b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==m['sha256'];assert b[:4]==b'MThd';length,fmt,tracks,ppq=struct.unpack('>IHHH',b[4:14]);assert (length,fmt,tracks,ppq)==(6,0,1,960);assert b[14:18]==b'MTrk';end=22+int.from_bytes(b[18:22],'big');assert end==len(b);i=22;tick=0;events=[];tempo=None;ledger={}
 while i<end:
  delta,i=read_vlq(b,i);tick+=delta;status=b[i];i+=1
  if status==255:
   kind=b[i];i+=1;n,i=read_vlq(b,i);data=b[i:i+n];i+=n
   if kind==81:tempo=int.from_bytes(data,'big')
   continue
  assert 128<=status<240;n=1 if status>>4 in[12,13]else 2;data=b[i:i+n];i+=n;assert n==2;events.append((tick,status,*data))
  if status>>4 in[8,9]:
   key=status&15,data[0];on=status>>4==9 and data[1]>0
   if on:assert key not in ledger;ledger[key]=tick
   else:assert key in ledger;ledger.pop(key)
 assert not ledger and tempo==600000
 with gzip.open(P/'measurements'/m['case']/'events.csv.gz','rt')as f:
  raw=[tuple(map(int,[e['sample'],e['status'],e['note'],e['value']]))for e in csv.DictReader(f)]
 assert events==[(round(sample/30),status,note,value)for sample,status,note,value in raw]
 checks.append({'file':m['file'],'events':len(events),'complete_csv_sequence_and_order':True,'ledger_closed':True})
results['SMF']=checks
with zipfile.ZipFile(P/'QUALITY_AUDIT_MIDI.zip')as z:assert z.testzip()is None;assert any(n.endswith('HOERANLEITUNG.md')for n in z.namelist())
# Local relative links in final research documents. Uploaded instructions retained verbatim are exempt.
links=[]
for f in P.rglob('*.md'):
 if f.name in ['AUFTRAG.md','SCHWERPUNKT_QUALITY_AUDIT.md']:continue
 for target in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if target.startswith(('https:','http:','#','mailto:')):continue
  q=f.parent/target.split('#')[0];assert q.exists() or q==P/'EVIDENCE_VERIFICATION.json',(str(f),target);links.append(target)
results['relative_links_checked']=len(links)
integrity=json.loads((P/'RUNTIME_INTEGRITY.json').read_text())
for file,digest in integrity['hashes'].items():assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest()==digest,file
paths=['Source','data','Tests','CMakeLists.txt','VERSION'];diff=subprocess.check_output(['git','diff','7cc193a','--',*paths],cwd=ROOT,text=True);assert not diff
results['runtime_diff_against_7cc193a']='empty';results['source_tree']=subprocess.check_output(['git','rev-parse','HEAD:Source'],cwd=ROOT,text=True).strip();results['data_tree']=subprocess.check_output(['git','rev-parse','HEAD:data'],cwd=ROOT,text=True).strip()
assert results['source_tree']==integrity['source_tree'] and results['data_tree']==integrity['data_tree']
results['new_product_tests_or_builds']=False;results['meaning']='artifact consistency only; no acoustic or exhaustive runtime approval'
(P/'EVIDENCE_VERIFICATION.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n');print(json.dumps(results,ensure_ascii=False,indent=2))
