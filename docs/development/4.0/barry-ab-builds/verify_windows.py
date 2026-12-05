import sys,json,zipfile,re,hashlib,subprocess,shutil,xml.etree.ElementTree as ET,importlib.util
from pathlib import Path
variant,runid,artifactid=sys.argv[1:4];root=Path('docs/development/4.0/barry-ab-builds/windows')/variant;root.mkdir(parents=True,exist_ok=True)
expected={'A':'f1c9ba6d1333ef1073b66ad192cf02d5fd43e335','B':'9bb7550cabb9756e12c07b218c5fa6142d69df32'}[variant]
meta=json.loads(subprocess.check_output(['gh','run','view',runid,'--json','status,conclusion,headSha,jobs'],text=True));assert meta['status']=='completed' and meta['conclusion']=='success' and meta['headSha']==expected
steps=[s for j in meta['jobs'] for s in j['steps']]
for name in ['Gezielte DEV-Funktionspruefung und harmonische Reaktionsfaehigkeit','LIVE bidirektional mit zwei echten Plugininstanzen pruefen','Stabilitaetstest (pluginval)','Release-Pruefer testen','Installations-ZIP pruefen und Pruefsumme erzeugen','Geprueften Testbuild bereitstellen']:
 assert next(s for s in steps if s['name']==name)['conclusion']=='success',name
assert next(s for s in steps if s['name']=='Release mit ZIP erstellen')['conclusion']=='skipped'
with zipfile.ZipFile('/tmp/barry-'+variant+'-checks.zip') as archive:
 for suffix in ['results.xml','live-results.json','source-trees.txt','tests.json']:
  hits=[n for n in archive.namelist() if n.endswith('/'+suffix) or n==suffix];assert len(hits)==1;(root/suffix).write_bytes(archive.read(hits[0]))
results=ET.parse(root/'results.xml').getroot();assert int(results.get('tests'))==45 and results.get('failures')=='0' and results.get('skipped')=='0'
assert all(c.get('status')=='run' and c.find('failure') is None and c.find('skipped') is None for c in results.findall('.//testcase'))
live=json.loads((root/'live-results.json').read_text(encoding='utf-8-sig'));assert live['passed'] and len(live['groups'])==9
trees=(root/'source-trees.txt').read_text(encoding='utf-8-sig').splitlines();original=json.load(open('docs/development/4.0/barry-ab-builds/comparison/RESULTS.json'))[variant];assert trees==[expected,original['source'],original['data']]
log=[];pr=root/'pluginval';pr.mkdir(exist_ok=True)
with zipfile.ZipFile('/tmp/barry-'+variant+'-pluginval.zip') as archive:
 for n in archive.namelist():
  if n.endswith('.txt'):
   data=archive.read(n);(pr/Path(n).name).write_bytes(data);log.append(data.decode('utf-8-sig',errors='replace'))
text='\n'.join(log);assert 'Strictness level: 8' in text and re.search(r'(?m)^SUCCESS\s*$',text)
assert not re.search(r'(?m)(FAILED!!|^\s*\*{3} FAILED|^\s*FAILURE\s*$|!!! Test \d+ failed)',text)
with zipfile.ZipFile('/tmp/barry-'+variant+'-package.zip') as archive:
 packages=[n for n in archive.namelist() if n.endswith('.zip')];assert len(packages)==1
 name=Path(packages[0]).name;path=Path('/tmp')/name;path.write_bytes(archive.read(packages[0]));digest=hashlib.sha256(path.read_bytes()).hexdigest()
 checks=[n for n in archive.namelist() if n.endswith(name+'.sha256')];assert len(checks)==1;assert archive.read(checks[0]).decode('utf-8-sig').strip().split()[0].lower()==digest
spec=importlib.util.spec_from_file_location('release_validator','scripts/validate_release.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);assert m.validate(str(path),'4.0').split()[0]==digest
runlog=subprocess.check_output(['gh','run','view',runid,'--log'],text=True);assert 'Ran 7 tests' in runlog
(root/'package-workflow.log').write_text('\n'.join(s for s in runlog.splitlines() if '\tRelease-Pruefer testen\t' in s or '\tInstallations-ZIP pruefen und Pruefsumme erzeugen\t' in s)+'\n')
record={'variant':variant,'build_commit':expected,'run_id':int(runid),'conclusion':'success','source_tree':trees[1],'data_tree':trees[2],'ctests':45,'ctests_failed':0,'ctests_skipped':0,'live_groups_passed':9,'package_checker_tests_passed':7,'pluginval_strictness':8,'pluginval':'SUCCESS','package':name,'sha256':digest,'downloaded_package_crc_layout_amd64_version_checksum_verified':True,'artifact_id':int(artifactid),'download':f'https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/{runid}/artifacts/{artifactid}','release':'skipped'}
(root/'run.json').write_text(json.dumps(meta,indent=2)+'\n');(root/'VERIFICATION.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
