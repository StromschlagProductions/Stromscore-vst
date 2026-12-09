"""Validate complete direct inputs, raw hashes, final classifications and document links."""
from pathlib import Path
import json,gzip,hashlib,collections,re,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());O=R/'docs/research/base-orchestra-preservation';errors=[];checked=0
cases=[c for name in ['CASES.json','SUPPLEMENTAL_CASES.json','SPECIAL_CASES.json']for c in json.loads((O/name).read_text())];results=json.loads((O/'ANALYSIS.json').read_text());index={r['id']:r for r in results}
assert len(cases)==len(results)==1649
for c in cases:
 id=c['id'];r=index[id];input=O/'inputs'/(id+'.json');digest=hashlib.sha256(input.read_bytes()).hexdigest()
 if json.loads(input.read_text())!=c:errors.append([id,'plan_input_mismatch'])
 for ref,sha in [('600748d',r['before_sha256']),('056b185',r['after_sha256'])]+([('97f5f0f',r['before_sha256'])]if r['causal']else[]):
  f=O/'measurements'/ref/id;done=json.loads((f/'DONE.json').read_text())
  if done['input_sha256']!=digest:errors.append([id,ref,'input_sha_mismatch'])
  if hashlib.sha256(gzip.open(f/'events.csv.gz','rb').read()).hexdigest()!=sha:errors.append([id,ref,'output_sha_mismatch'])
  checked+=1
native_inputs={c['id']:c for c in json.loads((O/'NATIVE_DYNAMIC_CASES.json').read_text())}
native_checked=0
for ref in ['600748d','97f5f0f','056b185']:
 for id,c in native_inputs.items():
  p=O/'inputs'/(id+'.json');done=json.loads((O/'native-dynamic'/ref/id/'DONE.json').read_text())
  if json.loads(p.read_text())!=c or done['input_sha256']!=hashlib.sha256(p.read_bytes()).hexdigest():errors.append([ref,id,'native_input_mismatch'])
  native_checked+=1
classification=json.loads((O/'CLASSIFICATION.json').read_text());assert len(classification)==1649
for r in classification:
 if r['equal']and r['categories']:errors.append([r['id'],'equal_classified_as_changed'])
 if not r['equal']and not r['categories']:errors.append([r['id'],'unclassified_change'])
 for name in ['raw_before','raw_after']:
  if not(O/r[name]).exists():errors.append([r['id'],'missing_raw_directory'])
 if r['details']and not(O/r['details']).exists():errors.append([r['id'],'missing_event_delta'])
for m in O.rglob('*.md'):
 for link in re.findall(r'\]\(([^)#]+)',m.read_text()):
  if '://'not in link and not(m.parent/link).exists():errors.append([str(m.relative_to(O)),link,'broken_local_link'])
out=dict(valid=not errors,direct_pairs=len(cases),checked_source_outputs=checked,native_recordings_checked=native_checked,classification_count=len(classification),errors=errors)
(O/'validation/EVIDENCE_CHECK.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));sys.exit(bool(errors))
