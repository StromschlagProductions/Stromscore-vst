"""Recreate isolated A/B/AB snapshots; diagnostic switches never enter the product."""
import argparse, subprocess, shutil, json, hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('revision');p.add_argument('temporary',type=Path);p.add_argument('output',type=Path);p.add_argument('--compiler',default='c++');a=p.parse_args()
here=Path(__file__).resolve().parent;repo=here.parents[3];audit=here.parent/'response-audit'
revisions={'A':'ba1a059665be1dab3416fb09b03394f635cf96e4','B':a.revision,'AB':a.revision}
manifest={}
for name,revision in revisions.items():
    dest=a.temporary/name
    subprocess.run(['python3',str(audit/'prepare.py'),revision,str(dest)],cwd=repo,check=True)
    if name=='B':
        path=dest/'ScoreEngine.h';text=path.read_text()
        assert text.count('if(chosen==previous)return false;')==1
        assert text.count('const auto entry=liveMovement?')==1
        text=text.replace('if(chosen==previous)return false;','').replace('const auto entry=liveMovement?','const auto entry=liveMovement&&chosen!=previous?')
        text=text.replace('current=chosen;chordBase=entry.first;',
            'current=chosen;if(chosen!=previous||(sourceHarmonyStrategy(s)&&s.policy.sequences.independentHarmony))chordBase=entry.first;')
        path.write_text(text)
    manifest[name]=dict(revision=revision,headers={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in dest.glob('*.h')})
    binary=dest/'probe'
    subprocess.run([a.compiler,'-std=c++17','-O2','-I'+str(dest),str(audit/'probe.cpp'),'-o',str(binary)],check=True)
    subprocess.run(['python3',str(audit/'run.py'),str(binary),name,'--scenarios','0,1,2,3,4,5,6,9,10,11,101,102,103,104,111','--output',str(a.output)],check=True)
a.output.mkdir(exist_ok=True,parents=True)
(a.output/'SNAPSHOTS.json').write_text(json.dumps(manifest,indent=2)+'\n')
