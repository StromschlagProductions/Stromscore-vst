"""Read-only offline observer, never linked into the product. No productive headers edited."""
from pathlib import Path
import subprocess,tempfile,json,itertools,sys
from reference_headers import header_snapshot
root=Path(__file__).resolve().parents[1];out=root/'docs/development/4.0/auftrag02';out.mkdir(exist_ok=True)
assert subprocess.check_output(['git','rev-parse','5a17f8f:Source'],cwd=root)==subprocess.check_output(['git','rev-parse','HEAD:Source'],cwd=root), 'Use the pinned product source for this audit'
assert not subprocess.check_output(['git','diff','HEAD','--','Source'],cwd=root), 'Uncommitted product changes would invalidate provenance'
observer='''void audit(std::ostream& o)const {
 o<<current<<','<<(current>=0?static_cast<unsigned>(W().id):0)<<','<<curChord<<','<<curRoot<<','<<curType<<','<<phraseIndex;
 if(current>=0){const auto&w=SW();o<<','<<w.pad<<','<<w.bass[0]<<','<<w.bass[1]<<','<<w.arp[0]<<','<<w.arp[1];}else o<<",-1,-1,-1,-1,-1";
 for(const auto& u:sequences)o<<','<<(u.source?u.source->id:0)<<','<<u.origin.value<<','<<(u.source?u.source->cycle().value:0);
 for(bool v:on)o<<','<<int(v);
 for(int output:{OutCounter,OutMelody}){const auto&m=voice(output).motif.material(motifCatalog);o<<','<<m.identity<<','<<m.count;}
 o<<'\\n';}
'''
# Offline reason logging replaces no musical decision; it reuses the already computed fit.
release_probe = """const bool fits=sequenceFits(use,start,s,output);
   if(fits&&(domain||(time-use.origin)%cycle!=musicaltime::Tick{}))continue;
   std::cout<<"R,"<<time.value<<','<<output<<','<<use.source->id<<','<<(fits?1:2)<<','<<use.origin.value<<','<<cycle.value<<','<<start.value<<'\\n';"""
switches_only='--switches-only' in sys.argv
traces_only='--traces-only' in sys.argv or switches_only
with tempfile.TemporaryDirectory()as tmp:
 tmp=Path(tmp);headers=header_snapshot(root,None)
 for name,data in headers.items():(tmp/name).write_bytes(data)
 s=(tmp/'ScoreEngine.h').read_text();assert s.count('    int wendung() const')==1;(tmp/'ScoreEngine.h').write_text(s.replace('    int wendung() const',observer+'    int wendung() const'))
 a=(tmp/'SequenceAdapter.h').read_text();old='if(sequenceFits(use,start,s,output)&&(domain||(time-use.origin)%cycle!=musicaltime::Tick{}))continue;';assert a.count(old)==1;a=a.replace(old,release_probe)
 q='use=chosen;';assert a.count(q)==1
 admission_probe='''use=chosen;if(use.source)std::cout<<"Q,"<<time.value<<','<<output<<','<<use.source->id<<','<<use.base<<','<<use.origin.value<<','<<use.source->cycle().value<<'\\n';'''
 a=a.replace(q,admission_probe)
 (tmp/'SequenceAdapter.h').write_text(a)
 for name,includes,flags in [('observed',tmp,['-DSTROMSCORE_AUDIT_OBSERVER']),('plain',root/'Source',[])]:subprocess.run(['c++','-std=c++17','-O2',*flags,'-I',str(includes),str(root/'tools/diagnostics/identity_audit.cpp'),'-o',str(tmp/name)],check=True)
 def run(args):return subprocess.check_output([str(tmp/'observed'),*map(str,args)],text=True)
 # Prove observation does not alter the event hash, across every style and all four paths.
 for style,path in ([]if switches_only else itertools.product(range(8),(0,1,2,3))):
  args=[style,3,.1,path,32,1];a=run(args);b=subprocess.check_output([str(tmp/'plain'),*map(str,args)],text=True);assert a.splitlines()[-1]==b.splitlines()[-1] and [l for l in a.splitlines()if l.startswith('N,')]==[l for l in b.splitlines()if l.startswith('N,')],('observer changed music',args)
 rows=[]
 for style,variety,variation in ([]if traces_only else itertools.product(range(8),(.1,.5,1.),range(1,17))):
  text=run([style,variation,variety,0,128,0]);ds=[[(float(x)if i in (1,2,3)else int(x))for i,x in enumerate(l.split(',')[1:])]for l in text.splitlines()if l.startswith('D,')];ids=[int(d[5])for d in ds]
  # columns after at,x,y,z: index,id,chord,root,type,phrase,pad,bass0,bass1,arp0,arp1, three (sequence,origin,cycle), six roles,two (motifidentity,count)
  rows.append({'style':style,'variation':variation,'variety':variety,'bars':128,'hash':text.splitlines()[-1][2:],'harmony_ids':sorted(set(ids)),'harmony_changes':sum(a!=b for a,b in zip(ids,ids[1:])),'harmony_timeline':ids,'sequence_ids':sorted({int(d[i])for d in ds for i in (15,18,21)if d[i]}),'patterns':sorted({tuple(map(int,d[10:15]))for d in ds})})
  if len(rows)%48==0:print('Identity matrix',len(rows),'/384',flush=True)
 if not traces_only:(out/'VARIATION_MATRIX.json').write_text(json.dumps(rows,indent=2)+'\n')
 # Compare actual note events without velocity/CC: hashes alone are not new vocabulary.
 pairs=[]
 for style,variety in ([]if switches_only else itertools.product(range(8),(.1,1.))):
  versions=[]
  for variation in (1,2):
   text=subprocess.check_output([str(tmp/'plain'),*map(str,[style,variation,variety,0,32,1])],text=True)
   notes=[tuple(map(int,l.split(',')[1:]))for l in text.splitlines()if l.startswith('N,')]
   versions.append(notes)
  role_stats=[]
  for output in range(9):
   patterns=[];counts=[]
   for notes in versions:
    # Absolute sample, pitch and on/off; include note ends, exclude velocity and controller values.
    pattern=[(at,pitch,velocity>0)for at,out,pitch,velocity,kind in notes if kind==0 and out==output]
    patterns.append(pattern);counts.append(sum(on for at,pitch,on in pattern))
   role_stats.append({'output':output,'note_ons':counts,'note_timing_pitch_ends_equal':patterns[0]==patterns[1]})
  pairs.append({'style':style,'variety':variety,'bars':32,'variations':[1,2],'roles':role_stats})
 if not switches_only:(out/'MIDI_PAIR_COMPARISON.json').write_text(json.dumps(pairs,indent=2)+'\n')
 # Changes during an already running scene are not fresh scene renderings.
 switches=[]
 for style in range(8):
  args=[style,1,.1,4,64,1];a=run(args);b=subprocess.check_output([str(tmp/'plain'),*map(str,args)],text=True)
  assert a.splitlines()[-1]==b.splitlines()[-1] and [l for l in a.splitlines()if l.startswith('N,')]==[l for l in b.splitlines()if l.startswith('N,')]
  checkpoints=[]
  for line in a.splitlines():
   if not line.startswith('D,'):continue
   d=[float(x)if i in(1,2,3)else int(x)for i,x in enumerate(line.split(',')[1:])]
   if d[0]%(8*115200)==0:checkpoints.append({'bar':d[0]/115200,'variation':1+(int(d[0]/115200/8)%2),'harmony_id':d[5],'counter_motif_id':d[30],'counter_note_count':d[31],'melody_motif_id':d[32],'melody_note_count':d[33]})
  switches.append({'style':style,'bars':64,'exact_plain_observed_stream':True,'hash':a.splitlines()[-1][2:],'checkpoints':checkpoints})
 (out/'LIVE_VARIATION_SWITCH.json').write_text(json.dumps(switches,indent=2)+'\n')
 # Traces include actual note ends and sequence origins each 1/15 quarter, not only bar counters.
 for path in ([]if switches_only else (1,2,3)):
  data=run([5,3,.1,path,64,1]);(out/f'DARK_SYNTH_PATH_{path}.csv').write_text(data)
 if not switches_only:(out/'PROVENANCE.json').write_text(json.dumps({'reference':'5a17f8f','source_tree':subprocess.check_output(['git','rev-parse','HEAD:Source'],text=True).strip(),'observer_music_hash_checks':32,'observer_exact_event_checks':32,'additional_live_switch_checks':8,'seed':0,'cc_enabled':False,'scene_build_drive':False,'octaves':0,'default_channels':[1,2,3,4,5,6,7,8,9],'compiler':subprocess.check_output(['c++','--version'],text=True).splitlines()[0],'compile_flags':['-std=c++17','-O2'],'selection_query_rows':48000,'selection_draws':768000,'midi_pair_renderings':32,'live_switch_renderings':8,'dark_path_renderings':3,'matrix_runs':384,'bars_per_run':128,'matrix_xyz':[.45,.65,.45],'key':'D','bpm':100,'meter':'4/4','block':1920,'melody_and_motif':True,'build_and_run':'python3 scripts/audit_identity_v4.py','observer':observer,'release_probe':release_probe,'admission_probe':admission_probe,'release_codes':{'1':'domain expired at cycle boundary','2':'whole-cycle fit failed'}},indent=2)+'\n')
