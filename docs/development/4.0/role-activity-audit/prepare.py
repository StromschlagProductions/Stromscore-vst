"""Historical/offline diagnostic copies only. Never edit product headers."""
import argparse,subprocess,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('revision');p.add_argument('destination',type=Path);p.add_argument('--variant',default='baseline',choices=['baseline','held_restart','no_early_retire','held_and_retire','fresh_incoming']);a=p.parse_args()
here=Path(__file__).resolve().parent
subprocess.run(['python3',str(here.parent/'response-audit/prepare.py'),a.revision,str(a.destination)],check=True)
path=a.destination/'ScoreEngine.h';s=path.read_text();edits=[]
if a.variant in ('held_restart','held_and_retire'):
    old='if (structural&&chordStart)';new='if (structural&&(chordStart||restart))';assert s.count(old)==1
    s=s.replace(old,new);edits.append([old,new])
if a.variant in ('no_early_retire','held_and_retire'):
    old='if(favoriteSwitchAt&&favoriteHandover.roles[o].retireAt&&nowTime>=*favoriteHandover.roles[o].retireAt)return;'
    new='if(false&&favoriteSwitchAt&&favoriteHandover.roles[o].retireAt&&nowTime>=*favoriteHandover.roles[o].retireAt)return;'
    assert s.count(old)==1;s=s.replace(old,new);edits.append([old,new])
path.write_text(s)
if a.variant=='fresh_incoming':
    path=a.destination/'SequenceAdapter.h';s=path.read_text()
    old='const auto origin=previous?(previous->source==&source?previous->origin:transitionOrigin(source,sceneTime,time,musicaltime::sixteenth*meter.len)):sceneTime;'
    new='const auto origin=previous?(previous->source==&source?previous->origin:time):sceneTime;'
    assert s.count(old)==1;s=s.replace(old,new);path.write_text(s);edits.append([old,new])
(a.destination/'DIAGNOSTIC.json').write_text(json.dumps(dict(revision=a.revision,variant=a.variant,edits=edits),indent=2)+'\n')
with (a.destination/'AuditFeatures.h').open('a') as f:f.write('#define AUDIT_UNREST '+str(int('float customUnrest' in (a.destination/'ScoreEngine.h').read_text()))+'\n')
