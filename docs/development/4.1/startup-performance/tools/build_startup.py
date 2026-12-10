"""Frozen-source real-processor tools; no changes to the protected build directory."""
from pathlib import Path
import subprocess,json,hashlib,sys,concurrent.futures,gzip,os
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/performance-refinement';W=Path('/workspace/work/performance-refinement-lab');phase,ref=sys.argv[1:3];D=Path(sys.argv[3]).resolve()if len(sys.argv)>3 else D;W=Path(sys.argv[4])if len(sys.argv)>4 else W;V=W/phase;S=V/'Source';S.mkdir(exist_ok=True,parents=True);B=Path('/workspace/work/build-painter');T=D/'tools';T.mkdir(exist_ok=True,parents=True);(D/'evidence').mkdir(exist_ok=True)
old=json.loads(Path('/workspace/work/base-preservation/600748d/BUILD.json').read_text());original={n:subprocess.check_output(['git','show',ref+':Source/'+n],cwd=R)for n in subprocess.check_output(['git','ls-tree','--name-only',ref+':Source'],cwd=R,text=True).splitlines()}
for n,data in original.items():(S/n).write_bytes(data)
overlay=None
if len(sys.argv)>5:
 overlay=Path(sys.argv[5]).resolve();spec=json.loads(overlay.read_text());p=S/'ShoreVocabulary.generated.h';text=p.read_text()
 for id,target in spec.get('roles',{}).items():
  start=text.index('s.id='+id+';');end=text.index('return s;',start);line=text[start:end];import re
  line,n=re.subn(r's.part=FigurePart::[A-Za-z]+;', 's.part=FigurePart::'+target+';',line,count=1);assert n==1;text=text[:start]+line+text[end:]
 p.write_text(text)
 p=S/'MusicalTransitions.generated.h';text=p.read_text()
 for id,target in spec.get('roles',{}).items():
  old_output=int(spec['old_outputs'][id]);new=0 if target=='harmonyLong'else 2
  def remap(m):
   values=[int(v.strip())for v in m.group(1).split(',')if v.strip()]
   if len(values)!=9 or int(id)not in values:return m.group(0)
   if len(values)==9 and int(id)in values:
    assert values[old_output]==int(id)and values[new]==0,(id,values);values[new]=values[old_output];values[old_output]=0
   return '{{'+','.join(map(str,values))+'}}'
  text=re.sub(r'\{\{([0-9, ]+)\}\}',remap,text)
 p.write_text(text)
 for change in spec.get('replacements',[]):
  p=S/change['file'];text=p.read_text();assert text.count(change['old'])==change.get('count',1),change['file'];p.write_text(text.replace(change['old'],change['new'],change.get('count',1)))

# Read-only diagnostic access has no layout or runtime code; all product TUs use the same definition.
p=S/'ScoreEngine.h';s=p.read_text();assert 'class Generator\n{\npublic:'in s;s=s.replace('class Generator\n{\npublic:','class Generator\n{\nfriend struct ::AuditAccess;\npublic:',1);p.write_text(s)
p=S/'PluginProcessor.h';s=p.read_text();pos=s.index('public:');p.write_text(s[:pos]+'friend struct AuditAccess;\n'+s[pos:])
(T/'AuditForward.h').write_text('struct AuditAccess;\n')
for src,name in [(Path('/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/tools/ActualProcessor.cpp'),'ActualProcessor.cpp'),(Path('/workspace/work/stromscore-performance-deep/docs/research/performance-deep-audit-4.1/tools/AuditRunner.cpp'),'AuditRunner.cpp')]:
 p=T/name
 if not p.exists():p.write_bytes(src.read_bytes())
p=T/'AuditRunner.cpp';s=p.read_text();s=s.replace(' state.open(out.getChildFile("states.jsonl").getFullPathName().toStdString());juce::String last;', ' if(bool(cfg.getProperty("inspect",true)))state.open(out.getChildFile("states.jsonl").getFullPathName().toStdString());juce::String last;');s=s.replace('   auto snapshot=AuditAccess::snapshot(*processors[0]);','   if(bool(cfg.getProperty("inspect",true))){auto snapshot=AuditAccess::snapshot(*processors[0]);');s=s.replace('last=key;}\n#endif','last=key;}}\n#endif');p.write_text(s)
commands=[];objects=[]
def adapt(c,name,src,inspect=False):
 c=[x.replace('/workspace/work/base-preservation/600748d',str(S)).replace('/workspace/work/stromscore-final',str(R)).replace('5.0 DEV','4.1 DEV').replace('JucePlugin_Version=5.0','JucePlugin_Version=4.1').replace('0x50000','0x40100').replace('VersionString="5.0"','VersionString="4.1"')for x in c]
 for flag in ['-o','-MF','-MT']:c[c.index(flag)+1]=str(V/(name+'.o'))+('.d'if flag=='-MF'else'')
 c[c.index('-c')+1]=str(src);c[1:1]=['-I'+str(S),'-include',str(T/'AuditForward.h')]+(['-DAUDIT_INSPECT=1']if inspect else[]);return c
for recipe,name in zip(old['commands'][:4],['PluginProcessor.cpp','PluginEditor.cpp','LiveBridge.cpp','DrumEditor.cpp']):
 c=adapt(recipe,name,S/name);commands.append(c)
 with(V/(name+'.log')).open('w')as f:subprocess.run(c,cwd=B,stdout=f,stderr=f,check=True)
 objects.append(str(V/(name+'.o')));print('compiled',phase,name,flush=True)
mainCommands=[]
for name,inspect in ([('AuditRunner',True)]if os.getenv('STROMSCORE_AUDIT_ONLY')else [('ActualProcessor',False),('AuditRunner',True)]):
 c=adapt(old['commands'][-2],name,T/('StartupRunner.cpp'if name=='AuditRunner'else name+'.cpp'),inspect);commands.append(c)
 with(V/(name+'.log')).open('w')as f:subprocess.run(c,cwd=B,stdout=f,stderr=f,check=True)
 link=[x for x in old['commands'][-1]if not(x.endswith('.o')and'/base-preservation/600748d/'in x)];i=link.index('-o');link[i:i]=objects+[str(V/(name+'.o'))];link[link.index('-o')+1]=str(V/name);link=[x.replace('/workspace/work/base-preservation/600748d/link.map',str(V/(name+'.map')))for x in link];commands.append(link);mainCommands.append((name,link))
def do_link(pair):
 name,c=pair
 with(V/(name+'-link.log')).open('w')as f:subprocess.run(c,cwd=B,stdout=f,stderr=f,check=True)
 text=(V/(name+'.map')).read_text();assert not any('libStromscore_SharedCode.a('+x in text for x in ['PluginProcessor.cpp.o','PluginEditor.cpp.o','LiveBridge.cpp.o','DrumEditor.cpp.o']);return name,hashlib.sha256((V/name).read_bytes()).hexdigest()
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:bins=dict(pool.map(do_link,mainCommands))
meta=dict(phase=phase,source_commit=subprocess.check_output(['git','rev-parse',ref],cwd=R,text=True).strip(),source_hashes={n:hashlib.sha256(b).hexdigest()for n,b in original.items()},commands=commands,binaries=bins,startup_runner_sha256=hashlib.sha256((T/'StartupRunner.cpp').read_bytes()).hexdigest(),no_runtime_instrumentation=True,inspection_after_callback=True,overlay=str(overlay)if overlay else None,prepared_source_hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest()for p in S.iterdir()if p.is_file()})
(V/'BUILD.json').write_text(json.dumps(meta,indent=2)+'\n');(D/'evidence'/('BUILD_'+phase+'.json')).write_text(json.dumps(meta,indent=2)+'\n');print('built',phase,flush=True)
