"""Offline observation/ablation headers. Never modifies Source or a plugin build."""
from pathlib import Path
import argparse,subprocess,json
p=argparse.ArgumentParser();p.add_argument('destination',type=Path);p.add_argument('--variant',choices=['observed','open_riss_guard','neutral_riss_cell','no_field_entry','templates_open','templates_custom_open','active_open'],default='observed');a=p.parse_args();repo=Path(__file__).resolve().parents[4]
subprocess.run(['python3',str(repo/'Tests/ExecutionFixtures.py'),str(a.destination)],check=True)
f=a.destination/'ScoreEngine.h';s=f.read_text();s='#define STROMSCORE_DIAGNOSTIC_EVENTS 1\n#define STROMSCORE_FIELD_AUDIT_COUNTS 1\n'+s
s=s.replace('friend struct ExecutionTestAccess;\npublic:','friend struct ExecutionTestAccess;\npublic:\n    std::array<unsigned long long,8> auditCounts{};',1)
# Tag only real physical note-ons. The original Event type already supports
# offline provenance; no events, planner calls, random draws or pitches added.
scope='''
        struct AuditScope {EventList& out;int begin;int tag;unsigned long long& count;~AuditScope(){for(int i=begin;i<out.size;++i)if(out.events[i].type==0&&out.events[i].velocity){out.events[i].diagnosticSource=tag;++count;}}};
'''
start=s.index('    void riss (');end=s.index('    // Preserve the existing accent',start);r=s[start:end]
r=r.replace('    {\n', '    {\n        ++auditCounts[0];'+scope+'        AuditScope audit{out,out.size,-1001,auditCounts[4]};\n',1)
r=r.replace('const float r = std::clamp', '++auditCounts[1];\n        const float r = std::clamp',1)
r=r.replace('const Chord c = chordFor', '++auditCounts[2];\n        const Chord c = chordFor',1)
r=r.replace('const int v = (int)', '++auditCounts[3];\n        const int v = (int)',1)
if a.variant=='neutral_riss_cell':
 r=r.replace('if(protectedColoration()){','if(false&&protectedColoration()){').replace('(!protectedColoration()||authoredPitch(c,t+13,s))','true')
s=s[:start]+r+s[end:]
if a.variant in ('open_riss_guard','neutral_riss_cell'):
 old='&&(!protectedColoration()||extraCustomUnrest(s)>0.f)';assert s.count(old)==1;s=s.replace(old,'')
start=s.index('    void foreignTone (');end=s.index('    // Stich: ein einzelner',start);r=s[start:end]
r=r.replace('    {\n','    {\n        ++auditCounts[5];'+scope+'        AuditScope audit{out,out.size,-1002,auditCounts[7]};\n',1)
r=r.replace('        noteOn (OutTupfer, note,','        ++auditCounts[6];\n        noteOn (OutTupfer, note,',1);s=s[:start]+r+s[end:]
if a.variant=='no_field_entry':
 old='const auto entry=liveMovement?harmonicEntranceOffset';assert s.count(old)==1;s=s.replace(old,'const auto entry=false&&liveMovement?harmonicEntranceOffset')
if a.variant in ('templates_open','templates_custom_open','active_open'):
 runtime=a.destination/'HarmonyRuntime.h';data=runtime.read_text();assert 'w.coloration=h.coloration' in data;runtime.write_text(data.replace('w.coloration=h.coloration','w.coloration=ChordColoration::flexible'))
 pools=a.destination/'HarmonyProfilePools.generated.h';pools.write_text(pools.read_text().replace('.coloration=ChordColoration::protectedColor','.coloration=ChordColoration::flexible'))
if a.variant in ('templates_custom_open','active_open'):
 old='lockedProjection.coloration=ChordColoration::protectedColor;';assert s.count(old)==1;s=s.replace(old,'lockedProjection.coloration=activeFavorite.valid()?original.coloration:ChordColoration::protectedColor;')
if a.variant=='active_open':
 start=s.index('    bool maybeSwitch (');end=s.index('    const Wendung& SW()',start);part=s[start:end];assert part.count('movementRetention(s)')==2
 part=part.replace('movementRetention(s)','(liveMovement?1.f:movementRetention(s))');s=s[:start]+part+s[end:]
f.write_text(s);(a.destination/'OFFLINE_VARIANT.json').write_text(json.dumps({'variant':a.variant,'product_changed':False,'counts':['riss_calls','riss_available','riss_slot_pass','riss_pitch_pass','riss_physical_notes','foreign_calls','foreign_guard_pass','foreign_physical_notes']},indent=2)+'\n')
