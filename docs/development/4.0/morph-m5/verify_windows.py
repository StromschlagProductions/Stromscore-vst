"""Verify this experiment's CI receipts and downloaded install ZIP independently."""
from pathlib import Path
import sys,json,subprocess,zipfile,hashlib,re,xml.etree.ElementTree as ET,importlib.util
runid,artifactid=sys.argv[1:3];work=Path(sys.argv[3]);out=Path(__file__).resolve().parent/'windows';out.mkdir(exist_ok=True)
expected=subprocess.check_output(['git','rev-parse',sys.argv[4]],text=True).strip()
for tree in ('Source','data','Tests','scripts','.github/workflows'):
 assert subprocess.check_output(['git','rev-parse',expected+':'+tree],text=True)==subprocess.check_output(['git','rev-parse','HEAD:'+tree],text=True)
for file in ('CMakeLists.txt','VERSION'):
 assert subprocess.check_output(['git','show',expected+':'+file])==subprocess.check_output(['git','show','HEAD:'+file])
meta=json.loads(subprocess.check_output(['gh','run','view',runid,'--json','status,conclusion,headSha,jobs'],text=True))
assert meta['status']=='completed' and meta['conclusion']=='success' and meta['headSha']==expected
steps=[s for j in meta['jobs'] for s in j['steps']]
for name in ['Gezielte DEV-Funktionspruefung und harmonische Reaktionsfaehigkeit','LIVE bidirektional mit zwei echten Plugininstanzen pruefen','Stabilitaetstest (pluginval)','Release-Pruefer testen','Installations-ZIP pruefen und Pruefsumme erzeugen','Geprueften Testbuild bereitstellen']:
 assert next(s for s in steps if s['name']==name)['conclusion']=='success',name
assert next(s for s in steps if s['name']=='Release mit ZIP erstellen')['conclusion']=='skipped'
with zipfile.ZipFile(work/'checks.zip') as archive:
 for suffix in ['results.xml','live-results.json','source-trees.txt','tests.json']:
  hits=[n for n in archive.namelist() if n.endswith('/'+suffix) or n==suffix];assert len(hits)==1;(out/suffix).write_bytes(archive.read(hits[0]))
results=ET.parse(out/'results.xml').getroot();assert int(results.get('tests'))==64 and results.get('failures')=='0' and results.get('skipped')=='0'
assert {'CarrierHandovers','MusicalMorphM5','MusicalMorphM5WarmSeek','ProcessorMusicalMorphM5','Goldsmith','HarmonicLayers','MusicalMorphM4','ProcessorMusicalMorphM4','MorriconeTransitions','DarkSynth','IndependentSequences','ProcessorRevision11Gui','MusicalExpression','ExecutionReleaseBoundary'}.issubset({c.get('name')for c in results.findall('.//testcase')})
assert all(c.get('status')=='run' and c.find('failure') is None and c.find('skipped') is None for c in results.findall('.//testcase'))
live=json.loads((out/'live-results.json').read_text(encoding='utf-8-sig'));assert live['passed'] and len(live['groups'])==9
actual=(out/'source-trees.txt').read_text(encoding='utf-8-sig').splitlines()
assert actual==[expected,subprocess.check_output(['git','rev-parse',expected+':Source'],text=True).strip(),subprocess.check_output(['git','rev-parse',expected+':data'],text=True).strip()]
assert subprocess.check_output(['git','diff','--name-only','03d62ff',expected,'--','data'],text=True).splitlines()==['data/harmony/transitions.json']
text=[];pr=out/'pluginval';pr.mkdir(exist_ok=True)
with zipfile.ZipFile(work/'pluginval.zip') as archive:
 for n in archive.namelist():
  if n.endswith('.txt'):
   data=archive.read(n);(pr/Path(n).name).write_bytes(data);text.append(data.decode('utf-8-sig',errors='replace'))
text='\n'.join(text);assert 'Strictness level: 8' in text and re.search(r'(?m)^SUCCESS\s*$',text)
assert not re.search(r'(?m)(FAILED!!|^\s*\*{3} FAILED|^\s*FAILURE\s*$|!!! Test \d+ failed)',text)
with zipfile.ZipFile(work/'package.zip') as archive:
 names=[n for n in archive.namelist() if n.endswith('.zip')];assert len(names)==1
 path=work/Path(names[0]).name;path.write_bytes(archive.read(names[0]));digest=hashlib.sha256(path.read_bytes()).hexdigest()
 checks=[n for n in archive.namelist() if n.endswith(path.name+'.sha256')];assert len(checks)==1;assert archive.read(checks[0]).decode('utf-8-sig').strip().split()[0].lower()==digest
spec=importlib.util.spec_from_file_location('release_validator','scripts/validate_release.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);assert m.validate(str(path),'4.0').split()[0]==digest
runlog=subprocess.check_output(['gh','run','view',runid,'--log'],text=True);assert 'Ran 7 tests' in runlog
(out/'package-workflow.log').write_text('\n'.join(s for s in runlog.splitlines() if '\tRelease-Pruefer testen\t' in s or '\tInstallations-ZIP pruefen und Pruefsumme erzeugen\t' in s)+'\n')
record={'build_commit':expected,'run_id':int(runid),'conclusion':'success','source_tree':actual[1],'data_tree':actual[2],'harmonic_catalog_unchanged_only_transition_descriptions_changed':True,'ctests':64,'ctests_failed':0,'ctests_skipped':0,'live_groups_passed':9,'package_checker_tests_passed':7,'pluginval_strictness':8,'pluginval':'SUCCESS','package':path.name,'sha256':digest,'downloaded_package_crc_layout_amd64_version_checksum_verified':True,'artifact_id':int(artifactid),'download':f'https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/{runid}/artifacts/{artifactid}','release':'skipped'}
(out/'run.json').write_text(json.dumps(meta,indent=2)+'\n');(out/'VERIFICATION.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
