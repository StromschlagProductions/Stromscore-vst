"""Keep a feature's original scientific contract AND exact current ordered output.

No assertions in the original comparison are removed or relaxed. Each invocation
of its feature-side probe also checks the same inputs against frozen a331219d
and current headers. This file is test infrastructure, never plugin runtime.
"""
from pathlib import Path
from forward_comparison import assert_forward_equal,write_git_reference
import argparse,hashlib,json,os,re,runpy,shutil,subprocess,sys,tempfile
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--case',required=True);p.add_argument('command',nargs=argparse.REMAINDER);a=p.parse_args()
cmd=a.command;cmd=cmd[1:]if cmd and cmd[0]=='--'else cmd
assert cmd and cmd[0].endswith('.py'),cmd
contract=json.loads((R/'Tests/HistoricalContracts.json').read_text())[a.case]
epoch,target,fixture=contract
out=Path(cmd[cmd.index('--output')+1]).resolve();out.mkdir(parents=True,exist_ok=True);cmd[cmd.index('--output')+1]=str(out)
compiler=cmd[cmd.index('--compiler')+1]
orig_popen=subprocess.Popen;internal=False;active={};pending={};rows=[];after_dirs={};builds={}
def git(*args):return subprocess.check_output(['git',*args],cwd=R)
def snapshot(ref):
 return {n:git('show',ref+':Source/'+n)for n in git('ls-tree','--name-only',ref+':Source').decode().splitlines()if n.endswith('.h')}
def execute(command,**kw):
 global internal
 old=internal;internal=True
 try:return subprocess.run(command,**kw)
 finally:internal=old
with tempfile.TemporaryDirectory(prefix='stromscore-contract-')as tmp:
 T=Path(tmp);S=T/'study';S.mkdir()
 for name in ('scripts','Tests','tools'):
  shutil.copytree(R/name,S/name,ignore=shutil.ignore_patterns('__pycache__','*.zip','*.mid','*.log'))
 (S/'docs').symlink_to(R/'docs',target_is_directory=True)
 write_git_reference(R,S/'.git')
 (S/'Source').mkdir()
 for n,b in snapshot(epoch).items():(S/'Source'/n).write_bytes(b)
 (S/'data/harmony').mkdir(parents=True)
 has_data=subprocess.run(['git','cat-file','-e',epoch+':data/harmony'],cwd=R,capture_output=True).returncode==0
 if has_data:
  for n in git('ls-tree','--name-only',epoch+':data/harmony').decode().splitlines():
   if n.endswith('.json'):(S/'data/harmony'/n).write_bytes(git('show',epoch+':data/harmony/'+n))
 sys.path[:0]=[str(S/'scripts'),str(S/'Tests')]
 # An already-imported module from another test must not leak its root.
 for n in ('reference_headers','HarmonyImportFixtures'):sys.modules.pop(n,None)
 import HarmonyImportFixtures as fixtures
 original_prepare=fixtures.prepare
 def prepare(dest,revision=None,**kw):
  effective=dict(kw)
  if effective.get('historical') and 'HarmonyStrategies.generated.h'not in (snapshot(revision)if revision else {p.name:None for p in (S/'Source').glob('*.h')}):effective.pop('historical')
  original_prepare(dest,revision=revision,**effective)
  if revision is None:after_dirs[str(Path(dest).resolve())]=kw
 fixtures.prepare=prepare
 after_dirs[str(S/'Source')]=None
 def files(args):
  result={}
  for x in args:
   v=Path(str(x))
   if v.is_absolute()and str(v).startswith(str(out)):
    for f in v.parent.glob(v.name+'*'):
     if f.is_file()and f.suffix in ('.csv','.mid','.json','.jsonl'):
      result[str(f.relative_to(out))]=f.read_bytes()
  return result
 def pair_for(command,header):
  global internal
  key=tuple(command)
  if key in builds:return builds[key]
  build=T/('forward-'+str(len(builds)));build.mkdir();opts=after_dirs.get(str(header))
  # Direct source copies in activity studies have an explicit friend seam.
  primary=(header/'ScoreEngine.h').read_text();executables=[]
  for label,revision in [('reference','a331219d'),('current','HEAD')]:
   d=build/label;d.mkdir()
   if opts is None:
    for n,b in snapshot(revision).items():(d/n).write_bytes(b)
   else:original_prepare(d,revision=revision,**opts)
   h=d/'ScoreEngine.h';data=h.read_text()
   for friend in ('ActivityAccess','ExecutionTestAccess'):
    if 'friend struct '+friend+';'in primary and 'friend struct '+friend+';'not in data:
     data=data.replace('class Generator\n{\npublic:','class Generator\n{\nfriend struct '+friend+';\npublic:',1)
   if 'composition::EventDensity{1.f}'in primary and 'composition::EventDensity{dens}'not in primary:
    data=data.replace('composition::EventDensity{dens}','composition::EventDensity{1.f}')
   h.write_text(data)
   c=list(command);exe=build/(label+'-probe');c[c.index('-o')+1]=str(exe)
   if os.environ.get('UBSAN_OPTIONS'):c[1:1]=['-fsanitize=address,undefined','-fno-sanitize-recover=undefined','-fno-omit-frame-pointer']
   # Use the same probe and feature defines. Replace only the header snapshot.
   c=[str(d)if v==str(header)else '-I'+str(d)if v=='-I'+str(header)else v for v in c]
   if not any(str(d)in v for v in c):raise AssertionError(('header argument missing',c,header))
   r=execute(c,cwd=S,capture_output=True)
   if r.returncode:raise RuntimeError(('current comparison compilation',r.stderr.decode()[-4000:]))
   executables.append(str(exe))
  builds[key]=executables;return executables
 def write_progress(complete):
  (out/'CURRENT_FORWARD_COMPARISON.json').write_text(json.dumps({'contract':a.case,'feature_after':epoch,'original_comparison_sha256':hashlib.sha256((R/'scripts'/Path(cmd[0]).name).read_bytes()).hexdigest(),'current_source_tree':git('rev-parse','HEAD:Source').decode().strip(),'current_reference':'a331219d','current_revision':git('rev-parse','HEAD').decode().strip(),'comparisons':len(rows),'complete':complete,'all_ordered_bytes_equal':True,'results':rows},indent=2)+'\n')
 def check_forward(exe,args):
  left,right=active[exe];results=[]
  for binary in (left,right):
   r=execute([binary,*args],capture_output=True,cwd=S)
   if r.returncode:raise AssertionError(('current probe failed',args,r.returncode,r.stderr[-1000:]))
   results.append((r.stdout,r.stderr,files(args)))
  x,y=results
  if x!=y:
   for label,result in zip(('before','after'),results):
    (out/(label+'-forward.stdout')).write_bytes(result[0]);(out/(label+'-forward.stderr')).write_bytes(result[1])
   (out/'forward-failure.json').write_text(json.dumps({'contract':a.case,'args':args},indent=2)+'\n')
  assert_forward_equal(x,y,(a.case,args))
  rows.append({'args':args,'stdout_sha256':hashlib.sha256(x[0]).hexdigest(),'stderr_sha256':hashlib.sha256(x[1]).hexdigest(),'files':{n:hashlib.sha256(b).hexdigest()for n,b in x[2].items()}})
  if len(rows)%100==0:write_progress(False)
 def registered(command):
  if '-o'not in command or not any(str(x).endswith('.cpp')for x in command):return
  c=list(map(str,command));headers=[]
  for i,v in enumerate(c):
   if v=='-I'and i+1<len(c):headers.append(Path(c[i+1]).resolve())
   elif v.startswith('-I')and len(v)>2:headers.append(Path(v[2:]).resolve())
  for h in headers:
   if (h/'ScoreEngine.h').exists()and(str(h)in after_dirs or h.name in ('working','after','control')):
    active[str(Path(c[c.index('-o')+1]).resolve())]=pair_for(c,h);return
 class CheckedPopen(orig_popen):
  def __init__(self,args,*pargs,**kw):
   self._child_created=False;self.compile_command=None;self.registered=False
   if not internal and isinstance(args,(list,tuple)):
    c=list(map(str,args));exe=str(Path(c[0]).resolve())
    if exe in active:check_forward(exe,c[1:])
    if '-o'in c and any(v.endswith('.cpp')for v in c):self.compile_command=c
   super().__init__(args,*pargs,**kw)
  def wait(self,*args,**kw):
   result=super().wait(*args,**kw)
   if result==0 and self.compile_command and not self.registered:
    self.registered=True;registered(self.compile_command)
   return result
  def communicate(self,*args,**kw):
   result=super().communicate(*args,**kw)
   if self.returncode==0 and self.compile_command and not self.registered:
    self.registered=True;registered(self.compile_command)
   return result
 subprocess.Popen=CheckedPopen
 try:
  if target:
   cmake=(R/'CMakeLists.txt').read_text();match=re.search(r'add_executable\('+target+r'\s+([^\s\)]+)',cmake);assert match,target
   defines=[]
   for values in re.findall(r'target_compile_definitions\('+target+r'\s+PRIVATE\s+([^\)]+)\)',cmake):defines+=['-D'+v for v in values.split()]
   d=T/'feature-headers'
   if fixture=='raw':
    d.mkdir()
    for n,b in snapshot(epoch).items():(d/n).write_bytes(b)
    after_dirs[str(d)]=None
   else:prepare(d,**({'explicit':True}if fixture=='import'else{'historical':True}))
   c=[compiler,'-std=c++17','-O2',*defines,'-I',str(d),str(S/match[1]),'-o',str(T/'feature-probe')]
   execute(c,cwd=S,check=True);registered(c)
   cmd[cmd.index('--probe')+1]=str(T/'feature-probe')
  script=S/'scripts'/Path(cmd[0]).name
  sys.argv=[str(script),*cmd[1:]]
  runpy.run_path(str(script),run_name='__main__')
  assert rows,('no current comparison cases were executed',a.case)
  write_progress(True)
  print('Historical contract AND',len(rows),'exact current forward comparisons passed',a.case,flush=True)
 finally:subprocess.Popen=orig_popen
