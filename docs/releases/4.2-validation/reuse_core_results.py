"""Reuse the completed 4.2 core qualification only for identical compiled inputs.

This never reuses ProcessorTests: the changed native-desktop fixture is not
compiled in ENGINE_ONLY. A declined proof runs the original complete shard.
"""
import hashlib,json,os,pathlib,subprocess,sys,zipfile,xml.etree.ElementTree as ET
REFERENCE='8fa85a51fa3372832c34f10fd344eb2167fd6eae'
DIGESTS={
1:'31ba9f59d6642e5f8528bf47d34e227c91a676a46f0386571bc2e4ce16774f43',
2:'27b249e1ee561c7ee83980ef94949bae970efde3980dcfcc889233b1a3767672',
3:'14d0e93f8b23e470023e7b2a65de338e0dbf101d7e026f376818720801e0b319',
4:'a214c97f2b01edd61d83e07f1a88835e5be11e9596db5656df1ed724a46e493d',
5:'b71ee86554bfb84d1e9976cee64a569d9fee7475b39302a2db39dc21b2ed36a5',
6:'8bf31e3521e96860e1366818f8b68c7d469c1f59b895fd6584bcfe45f0340408',
7:'9a769a6060847660bef6368f453414fd6aefc2d26f404b3b7484cdbf57a213ac',
8:'282eb01237d9a00087d5d2cbb79ea61baad53c7d2456e534c74e6344b852909a'}

def checked_archive(path,shard,assigned):
 assert hashlib.sha256(path.read_bytes()).hexdigest()==DIGESTS[shard], 'Changed evidence bytes'
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None
  original=[v['name'] for v in json.loads(z.read('shard-tests.json'))['tests']]
  assert assigned==original, 'Changed assigned case inventory'
  root=ET.fromstring(z.read('build/sanitizer-results.xml'))
  actual=[t.attrib['name'] for t in root.findall('.//testcase')]
  assert len(actual)==len(set(actual))==len(assigned)==int(root.attrib['tests'])
  assert set(actual)==set(assigned)
  assert all(int(root.attrib.get(n,0))==0 for n in ('failures','errors','disabled','skipped'))
  assert all(t.find(n) is None for t in root.findall('.//testcase') for n in ('failure','error','skipped'))
  return {n:z.read(n) for n in z.namelist() if n.startswith('build/') and '..' not in pathlib.PurePosixPath(n).parts}

def main(shard):
 reused=False
 try:
  # This is a one-time qualification proof, not a future general result cache.
  assert subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()=='afef77ccd21ae537d2552ee79de70a8bebae0bb6', 'One-time reviewed release qualification only'
  assert subprocess.run(['git','diff','--quiet',REFERENCE,'HEAD','--','Source','data','tools','Tests','scripts','CMakeLists.txt','VERSION',':(exclude)Tests/TooltipPreferenceTests.h']).returncode==0, 'Changed compiled inputs'
  # The build job restores these only after matching the compiler and exact flags.
  assert pathlib.Path('build/ORIGINAL_BUILD_COMPILER.txt').read_bytes()==pathlib.Path('build/SANITIZER_COMPILER.txt').read_bytes(), 'Changed compiler'
  old=subprocess.check_output(['git','show',REFERENCE+':.github/workflows/tests.yml'],text=True)
  new=pathlib.Path('.github/workflows/tests.yml').read_text()
  flags=lambda s:[l.strip() for l in s.splitlines() if l.strip().startswith('run: cmake -S . -B build -DENGINE_ONLY=ON')]
  assert flags(old)==flags(new) and len(flags(old))==1, 'Changed instrumentation flags'
  assert os.environ.get('ASAN_OPTIONS')=='detect_leaks=1:halt_on_error=1'
  assert os.environ.get('UBSAN_OPTIONS')=='halt_on_error=1:print_stacktrace=1'
  assigned=[v['name'] for v in json.loads(pathlib.Path('shard-tests.json').read_text())['tests']]
  archive=pathlib.Path(__file__).parent/'current'/f'Sanitizer-results-{shard}-{REFERENCE}.zip'
  data=checked_archive(archive,shard,assigned)
  for name,content in data.items():
   path=pathlib.Path(name);path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(content)
  proof={'reference':REFERENCE,'run':49028910566,'shard':shard,'sha256':DIGESTS[shard],'cases':assigned,'compiled_inputs_identical':True,'executed_again':False}
  pathlib.Path('build/CORE_RESULT_REUSE.json').write_text(json.dumps(proof,indent=2)+'\n')
  print('Verified successful identical-input sanitizer evidence:',json.dumps(proof))
  reused=True
 except (AssertionError,OSError,KeyError,ValueError,zipfile.BadZipFile) as error:
  print('Core-result reuse declined; execute the original full assigned shard:',error)
 if os.environ.get('GITHUB_OUTPUT'):
  with open(os.environ['GITHUB_OUTPUT'],'a') as f:f.write('reused='+str(reused).lower()+'\n')
 return reused

if __name__=='__main__':main(int(sys.argv[1]))
