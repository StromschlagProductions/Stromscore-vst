"""Build an offline M3 comparison with ONLY the proven sample-release correction.
The accepted source branch and package stay untouched. Usage: python3 ... /tmp/m4-control
"""
from pathlib import Path
import subprocess,sys,json,hashlib
root=Path(__file__).resolve().parents[4]
dest=Path(sys.argv[1]).resolve()
assert dest!=root and root not in dest.parents,'Use a temporary directory outside the repository.'
dest.mkdir(parents=True,exist_ok=True)
names=subprocess.check_output(['git','ls-tree','--name-only','67fa5c1:Source'],cwd=root,text=True).splitlines()
for name in names:
 if name.endswith('.h'):
  (dest/name).write_bytes(subprocess.check_output(['git','show','67fa5c1:Source/'+name],cwd=root))
p=dest/'ScoreEngine.h';data=p.read_text()
before='const int offset=std::clamp(static_cast<int>(std::llround((when-samplePpq)*samplesPerQuarter)),0,numSamples-1);'
after='const auto eventSample=std::llround((when-samplePpq)*samplesPerQuarter);if(!planning&&!rhythm&&eventSample>=numSamples)break;const int offset=std::clamp(static_cast<int>(eventSample),0,numSamples-1);'
assert data.count(before)==1;p.write_text(data.replace(before,after))
subprocess.run(['c++','-std=c++17','-O2','-I'+str(dest),'-I'+str(root/'Tests'),str(root/'Tests/MusicalMorphProbe.cpp'),'-o',str(dest/'probe')],check=True)
(dest/'REFERENCE.json').write_text(json.dumps({'base':'67fa5c1','only_source_change':'isolated rounded release block ownership','probe_sha256':hashlib.sha256((dest/'probe').read_bytes()).hexdigest()},indent=2)+'\n')
print(dest/'probe')
