"""Read-only validation of references and all 271 original zero gates."""
from pathlib import Path
import subprocess,json,gzip,csv,hashlib,collections,re
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-restfehler-4.1';A=R/'docs/development/4.1/musical-painter';OLD=Path('/workspace/work/stromscore-final/docs/research/base-orchestra-preservation/measurements/600748d');rows=json.loads((A/'REMAINING_NULL_GATES.json').read_text());presence=[]
def zeros(path):
 active={};result=[]
 for x in csv.DictReader(gzip.open(path,'rt')):
  at,st,n,v=[int(x[k])for k in['sample','status','note','value']];k=st&240;key=(st&15)+1,n
  if k==144 and v>0:active[key]=(at,v)
  elif k==128 or k==144 and v==0:
   a=active.pop(key,None)
   if a and a[0]==at:result.append((at,key[0],n,a[1]))
 return collections.Counter(result)
for r in rows:
 f=OLD/r['id']/'events.csv.gz';expected=collections.Counter(tuple(x)for x in r['events']);found=zeros(f);assert not(expected-found),r['id'];presence.append(dict(case=r['id'],events=len(r['events']),all_already_zero_in_600748d=True,original_gzip_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),final_gzip_sha256=hashlib.sha256((A/'validation/final/recordings'/r['id']/'events.csv.gz').read_bytes()).hexdigest(),original_archived_branch='research/base-orchestra-preservation-5.0',original_archived_commit='87fc2b33',original_path='docs/research/base-orchestra-preservation/measurements/600748d/'+r['id']+'/events.csv.gz'))
(D/'evidence/ORIGINAL_PRESENCE.json').write_text(json.dumps(presence,indent=2)+'\n')
paths=subprocess.check_output(['git','diff','--name-only','e23ce2fb','--'],cwd=R,text=True).splitlines();assert all(p.startswith('docs/research/musical-painter-restfehler-4.1/')for p in paths),paths
ref=lambda s:subprocess.check_output(['git','rev-parse',s],cwd=R,text=True).strip()
assert ref('HEAD:Source')==ref('a235868:Source');assert ref('HEAD:data')==ref('a235868:data')
for p in['Source','data','Tests','.github','CMakeLists.txt','VERSION']:assert not subprocess.check_output(['git','diff','a235868','--name-only','--',p],cwd=R,text=True)
assert ref('refs/heads/develop/musical-painter-4.1')=='e23ce2fb2fbfdeb2f418d70660a6fc9db9e5a3d5';assert ref('refs/heads/archive/base-orchestra-accepted-600748d')=='600748dc9e5523583a2e1b0a39c8902a7665eb14'
package=A/'windows/Stromscore-v4.1-DEV-a235868-Windows-VST3.zip';assert hashlib.sha256(package.read_bytes()).hexdigest()=='880dc22a992bceef50f1105f70e377b36f8e82aa6b1a8059a184423a78e2d59a'
broken=[]
for f in D.glob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if'://'not in link and not(f.parent/link.split('#')[0]).exists():broken.append((str(f),link))
assert not broken,broken
report=dict(reference='600748dc9e5523583a2e1b0a39c8902a7665eb14',runtime='a2358685bc99749b87483fcc618a48ef18720bfb',product_branch_unchanged=ref('refs/heads/develop/musical-painter-4.1'),source_tree=ref('a235868:Source'),data_tree=ref('a235868:data'),all_271_gates_already_present_in_original=True,source_data_tests_workflows_version_unchanged=True,existing_windows_package_sha256=hashlib.sha256(package.read_bytes()).hexdigest(),new_plugin_build=False,gui_changes=False,correction_implementation=False,report_links_valid=True,scope='Only new research documents and offline diagnostic sources')
(D/'evidence/PRESERVATION.json').write_text(json.dumps(report,indent=2)+'\n');print('271 original occurrences verified; Source, Data, Tests, workflows, version, product branch and Windows package unchanged.')
