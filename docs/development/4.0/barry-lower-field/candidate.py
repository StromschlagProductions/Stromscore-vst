"""Prepare/validate a Barry-only data candidate OUTSIDE production data."""
from pathlib import Path
import sys,json,shutil,subprocess
here=Path(__file__).resolve().parent;repo=here.parents[3];work=Path(sys.argv[1]);work.mkdir(parents=True,exist_ok=True)
v=json.loads((here/'variants.json').read_text());data=work/'data';shutil.copytree(repo/'data/harmony',data,dirs_exist_ok=True)
profiles=json.loads((data/'profiles.json').read_text());p=next(x for x in profiles['profiles'] if x['id']==1);catalog=json.loads((data/'catalog.json').read_text());ts={x['id']:x for x in catalog['templates']}
for id,xyz in v['balanced_anchors'].items():
 t=ts[int(id)];p.setdefault('score_overrides',[]).append({'template_id':int(id),'xyz':xyz,'coloration':t['coloration'],'source_ref':t['source_ref'],'name':t['name']})
for id,factor in v['balanced_weights'].items():
 found=next((x for x in p['weights'] if x['template_id']==int(id)),None)
 if found:found['factor']=factor
 else:p['weights'].append({'template_id':int(id),'factor':factor})
(data/'profiles.json').write_text(json.dumps(profiles,ensure_ascii=False,indent=2)+'\n');(here/'CANDIDATE_PROFILE_9.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
subprocess.run([sys.executable,str(repo/'scripts/generate_harmony_catalog.py'),'--source',str(data),'--output-root',str(work/'generated')],check=True)
# Build via generated immutable data and unmodified production algorithms.
headers=work/'headers';subprocess.run([sys.executable,str(repo/'Tests/ExecutionFixtures.py'),str(headers)],check=True)
for name in ['HarmonyProfilePools.generated.h','HarmonyPreferences.generated.h']:
 shutil.copyfile(work/'generated/Source'/name,headers/name)
s=(here/'probe.cpp').read_text();a=s.index('static void configure');b=s.index('static void applyRetention');s=s[:a]+'static void configure(int){}\n'+s[b:];(work/'candidate.cpp').write_text(s)
subprocess.run(['/usr/bin/c++','-std=c++17','-O2','-I'+str(headers),str(work/'candidate.cpp'),'-o',str(work/'candidate')],check=True)
print(work/'candidate')
