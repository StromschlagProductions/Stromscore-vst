"""Verify the final M6.2 installer and explicitly pinned predecessor performance evidence."""
from pathlib import Path
import sys,json,subprocess,zipfile,hashlib,re,xml.etree.ElementTree as ET,importlib.util
runid,artifactid=sys.argv[1:3];work=Path(sys.argv[3]);out=Path(__file__).resolve().parent/'windows';out.mkdir(exist_ok=True)
expected=subprocess.check_output(['git','rev-parse',sys.argv[4]],text=True).strip()
for tree in ('Source','data','Tests','scripts','tools','.github/workflows'):
 assert subprocess.check_output(['git','rev-parse',expected+':'+tree],text=True)==subprocess.check_output(['git','rev-parse','HEAD:'+tree],text=True)
for file in ('CMakeLists.txt','VERSION'):
 assert subprocess.check_output(['git','show',expected+':'+file])==subprocess.check_output(['git','show','HEAD:'+file])
for file in ('ProcessorProbe.cpp','PlanningQueryTests.cpp'):
 name='docs/development/4.0/realtime-regression/'+file
 assert subprocess.check_output(['git','show',expected+':'+name])==Path(name).read_bytes()
performance=[json.loads(line) for line in (out.parent/'results/windows/PERFORMANCE_PAIRED.jsonl').read_text().splitlines()]
assert len(performance)==84 and all(p['midi_cc_equal'] and p['before']['digest']==p['after']['digest'] for p in performance)
assert all(p['after']['cpu_cycles']['mean']>0 for p in performance)
meta=json.loads(subprocess.check_output(['gh','run','view',runid,'--json','status,conclusion,headSha,jobs'],text=True))
assert meta['status']=='completed' and meta['conclusion']=='success' and meta['headSha']==expected
steps=[s for j in meta['jobs'] for s in j['steps']]
for name in ['Gezielte DEV-Funktionspruefung und harmonische Reaktionsfaehigkeit','LIVE bidirektional mit zwei echten Plugininstanzen pruefen','Stabilitaetstest (pluginval)','Release-Pruefer testen','Installations-ZIP pruefen und Pruefsumme erzeugen','Geprueften Testbuild bereitstellen']:
 assert next(s for s in steps if s['name']==name)['conclusion']=='success',name
assert next(s for s in steps if s['name']=='Release mit ZIP erstellen')['conclusion']=='skipped'
with zipfile.ZipFile(work/'checks.zip') as archive:
 for suffix in ['results.xml','live-results.json','source-trees.txt','tests.json']:
  hits=[n for n in archive.namelist() if n.endswith('/'+suffix) or n==suffix];assert len(hits)==1;(out/suffix).write_bytes(archive.read(hits[0]))
results=ET.parse(out/'results.xml').getroot();assert int(results.get('tests'))==70 and results.get('failures')=='0' and results.get('skipped')=='0'
assert {'RissVelocity','CustomHarmonicMorph','PlanningQueryNeutrality','CustomCaptureRecency','MusicalMorphM6','ProcessorMusicalMorphM6','CarrierHandovers','MusicalMorphM5','MusicalMorphM5WarmSeek','ProcessorMusicalMorphM5','Goldsmith','HarmonicLayers','MusicalMorphM4','ProcessorMusicalMorphM4','MorriconeTransitions','DarkSynth','IndependentSequences','ProcessorRevision11Gui','MusicalExpression','ExecutionReleaseBoundary'}.issubset({c.get('name')for c in results.findall('.//testcase')})
assert all(c.get('status')=='run' and c.find('failure') is None and c.find('skipped') is None for c in results.findall('.//testcase'))
live=json.loads((out/'live-results.json').read_text(encoding='utf-8-sig'));assert live['passed'] and len(live['groups'])==9
actual=(out/'source-trees.txt').read_text(encoding='utf-8-sig').splitlines()
assert actual==[expected,subprocess.check_output(['git','rev-parse',expected+':Source'],text=True).strip(),subprocess.check_output(['git','rev-parse',expected+':data'],text=True).strip()]
assert not subprocess.check_output(['git','diff','--name-only','121671b',expected,'--','data'],text=True).strip()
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
perf_run=sys.argv[5];perf_artifact=sys.argv[6]
perfmeta=json.loads(subprocess.check_output(['gh','run','view',perf_run,'--json','status,conclusion,headSha,jobs'],text=True))
assert perfmeta['status']=='completed' and perfmeta['conclusion']=='success' and perfmeta['headSha']==subprocess.check_output(['git','rev-parse','b6accd5'],text=True).strip()
assert next(s for j in perfmeta['jobs'] for s in j['steps'] if s['name']=='Gezielte Echtzeitmessung gegen 121671b')['conclusion']=='success'
# The sole runtime delta after this valid performance batch corrects captured
# coordinates, not the musical engine, its caches, selection or execution.
assert subprocess.check_output(['git','diff','--name-only','b6accd5',expected,'--','Source'],text=True).splitlines()==['Source/CustomIdentityAdapter.h']
for name in ('ScoreEngine.h','MusicalMorphAdapter.h','CustomMorphPlan.h','HarmonyBindingLookup.h'):
 assert subprocess.check_output(['git','show','b6accd5:Source/'+name])==subprocess.check_output(['git','show',expected+':Source/'+name])
perf_log=subprocess.check_output(['gh','run','view',perf_run,'--log'],text=True)
baseline_tree=subprocess.check_output(['git','rev-parse','121671b:Source'],text=True).strip()
assert baseline_tree in '\n'.join(line for line in perf_log.splitlines() if '\tEingefrorene Performance-Referenz vorbereiten\t' in line)
(out/'package-workflow.log').write_text('\n'.join(s for s in runlog.splitlines() if '\tRelease-Pruefer testen\t' in s or '\tInstallations-ZIP pruefen und Pruefsumme erzeugen\t' in s)+'\n')
record={'build_commit':expected,'run_id':int(runid),'conclusion':'success','source_tree':actual[1],'data_tree':actual[2],'all_musical_data_unchanged_from_M5':True,'ctests':70,'ctests_failed':0,'ctests_skipped':0,'live_groups_passed':9,'package_checker_tests_passed':7,'pluginval_strictness':8,'pluginval':'SUCCESS','package':path.name,'sha256':digest,'downloaded_package_crc_layout_amd64_version_checksum_verified':True,'artifact_id':int(artifactid),'download':f'https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/{runid}/artifacts/{artifactid}','release':'skipped'}
record['reference']='121671b';record['baseline_source_tree']=subprocess.check_output(['git','rev-parse','121671b:Source'],text=True).strip();record['paired_performance_cases']=len(performance);record['midi_cc_mismatches']=0;record['timing_warning']='GetThreadTimes quantized; use wall and raw thread cycles';record['performance_download']='https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/'+perf_run+'/artifacts/'+perf_artifact
record['performance_runtime']='b6accd5';record['final_runtime']='f8bb321';record['performance_run_id']=int(perf_run)
harmonic=[json.loads(s)for s in(out.parent/'results/windows/HARMONIC_PERFORMANCE.jsonl').read_text().splitlines()];assert len(harmonic)==18
riss=json.loads((out.parent/'results/windows/EXACT_RISS_ONLY.json').read_text());assert len(riss)==9 and sum(r['intentional_riss_velocity_changes']for r in riss)>0
record['new_harmonic_performance_pairs']=18;record['complete_riss_only_trace_pairs']=9
final_linux=[json.loads(s)for s in(out.parent/'results/FINAL_SOURCE_PAIRED.jsonl').read_text().splitlines()];assert len(final_linux)==18 and all(r['midi_cc_equal']for r in final_linux)
record['final_runtime_additional_linux_pairs']=18
(out/path.name).write_bytes(path.read_bytes());(out/(path.name+'.sha256')).write_text(digest+'  '+path.name+'\n',encoding='ascii')
(out/'run.json').write_text(json.dumps(meta,indent=2)+'\n');(out/'VERIFICATION.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
