"""Frozen-source console tools, reusing existing JUCE/assets, never a VST3 build."""
from pathlib import Path
import subprocess,json,hashlib,sys,difflib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/performance-deep-audit-4.1';W=Path('/workspace/work/deep-audit-lab');W.mkdir(exist_ok=True);B=Path('/workspace/work/build-painter');variant=sys.argv[1];H=W/variant/'Source';H.mkdir(exist_ok=True,parents=True)
original={n:subprocess.check_output(['git','show','a235868:Source/'+n],cwd=R)for n in subprocess.check_output(['git','ls-tree','--name-only','a235868:Source'],cwd=R,text=True).splitlines()}
for n,b in original.items():(H/n).write_bytes(b)
if variant=='diagnostic':
 p=H/'ScoreEngine.h';s=p.read_text().replace('class Generator\n{\npublic:','class Generator\n{\nfriend struct ::AuditAccess;\npublic:',1);p.write_text(s)
 p=H/'PluginProcessor.h';s=p.read_text();i=s.index('public:');s=s[:i]+'friend struct AuditAccess;\n'+s[i:];p.write_text(s)
 signatures=[('ScoreEngine.h','musicaltime::Tick nextOnset('),('ScoreEngine.h','AuthoredMotif authoredMotif('),('ScoreEngine.h','AuthoredMotif authoredMotifUncached('),('ScoreEngine.h','bool allowsPassingHarmony('),('ScoreEngine.h','bool allowsPassingHarmonyUncached('),('ScoreEngine.h','Pos locate ('),('LayerAdapter.h','bool layerFits('),('SequenceAdapter.h','bool sequenceFits('),('ScoreEngine.h','composition::MotifOccurrence motifOccurrence('),('ScoreEngine.h','void ensurePhrase ('),('ScoreEngine.h','void prepareAt ('),('ScoreEngine.h','void chase ('),('MusicalMorphAdapter.h','int morphCorridor('),('MusicalMorphAdapter.h','bool updateMusicalMorph('),('MusicalMorphAdapter.h','void reconcileMorphForeground('),('ScoreEngine.h','PlannedMotifNote planMotifNote('),('ScoreEngine.h','composition::RoleRhythmPlan roleRhythm('),('ScoreEngine.h','composition::RhythmPlan authoredRhythmBar('),('SequenceAdapter.h','void prepareSequences('),('SequenceAdapter.h','void prepareLeadEvent('),('SequenceAdapter.h','void prepareFigureEvent('),('LayerAdapter.h','unsigned prepareLayers('),('ScoreEngine.h','void render ('),('ScoreEngine.h','unsigned motifPitchMask('),('ScoreEngine.h','void updateScene ('),('ScoreEngine.h','void dynamicsCc('),('DevelopmentAdapter.h','int developmentPick('),('MusicalMorphAdapter.h','const Wendung* morphSource('),('ScoreEngine.h','composition::ChordDispositionResult disposition('),('LayerAdapter.h','bool layerPlayable('),('SequenceAdapter.h','bool sequencePitch(')]
 inserted=[]
 for index,(file,signature)in enumerate(signatures):
  p=H/file;s=p.read_text()
  if signature not in s:continue
  start=s.index(signature);pos=s.index('(',start);depth=1;pos+=1
  while depth:
   if s[pos]=='(':depth+=1
   elif s[pos]==')':depth-=1
   pos+=1
  pos=s.index('{',pos)+1;name=signature.split('(')[0].split()[-1];s=s[:pos]+f'audit::Hit auditScope({index},"{name}");'+s[pos:];p.write_text(s);inserted.append(dict(file=file,function=name,index=index))
 (D/'evidence/INSTRUMENTATION.json').write_text(json.dumps(inserted,indent=2)+'\n')
patch=''
for n,b in original.items():
 if n.endswith(('.h','.cpp')):
  after=(H/n).read_text()
  if after!=b.decode():patch+=''.join(difflib.unified_diff(b.decode().splitlines(True),after.splitlines(True),fromfile='a/Source/'+n,tofile='diagnostic-only/Source/'+n))
if variant=='diagnostic':(D/'tools/DIAGNOSTIC_ONLY.patch').write_text(patch)
old=json.loads(Path('/workspace/work/base-preservation/600748d/BUILD.json').read_text());commands=[];objects=[]
def adapt(c,name,src):
 c=[x.replace('/workspace/work/base-preservation/600748d',str(H)).replace('/workspace/work/stromscore-final',str(R)).replace('5.0 DEV','4.1 DEV').replace('JucePlugin_Version=5.0','JucePlugin_Version=4.1').replace('0x50000','0x40100').replace('VersionString="5.0"','VersionString="4.1"')for x in c]
 for flag in ['-o','-MF','-MT']:c[c.index(flag)+1]=str(W/variant/(name+'.o'))+('.d'if flag=='-MF'else'')
 c[c.index('-c')+1]=str(src)
 if variant=='diagnostic':c[1:1]=['-include',str(D/'tools/AuditCounter.h'),'-include',str(D/'tools/AuditForward.h'),'-DAUDIT_PROFILE=1','-DAUDIT_INSPECT=1']
 return c
with(W/variant/'build.log').open('w')as log:
 if variant=='diagnostic':
  for recipe,name in zip(old['commands'][:4],['PluginProcessor.cpp','PluginEditor.cpp','LiveBridge.cpp','DrumEditor.cpp']):
   c=adapt(recipe,name,H/name);commands.append(c);subprocess.run(c,cwd=B,stdout=log,stderr=log,check=True);objects.append(str(W/variant/(name+'.o')));print('compiled',name,flush=True)
 c=adapt(old['commands'][-2],'runner',D/'tools/AuditRunner.cpp');commands.append(c);subprocess.run(c,cwd=B,stdout=log,stderr=log,check=True)
 link=[x for x in old['commands'][-1]if not(x.endswith('.o')and'/base-preservation/600748d/'in x)];i=link.index('-o');link[i:i]=objects+[str(W/variant/'runner.o')];link[link.index('-o')+1]=str(W/variant/'runner');link=[x.replace('/workspace/work/base-preservation/600748d/link.map',str(W/variant/'link.map'))for x in link];commands.append(link);subprocess.run(link,cwd=B,stdout=log,stderr=log,check=True)
meta=dict(variant=variant,source_ref='a2358685',commands=commands,source_hashes={n:hashlib.sha256(b).hexdigest()for n,b in original.items()},binary_sha256=hashlib.sha256((W/variant/'runner').read_bytes()).hexdigest(),installable_plugin=False)
(D/'evidence'/('BUILD_'+variant+'.json')).write_text(json.dumps(meta,indent=2)+'\n');print('built',variant,flush=True)
