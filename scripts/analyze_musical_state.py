"""128-bar production streams vs Auftrag 03 plus bounded, replayable identity examples."""
from pathlib import Path
import subprocess,tempfile,itertools,json,hashlib,collections
from reference_headers import header_snapshot
root=Path(__file__).resolve().parents[1];out=root/'docs/development/4.0/auftrag04';out.mkdir(parents=True,exist_ok=True)
results=[]
with tempfile.TemporaryDirectory() as work:
 work=Path(work);bins=[]
 for label,revision in [('before','4c63314'),('after',None)]:
  headers=work/label;headers.mkdir()
  for name,data in header_snapshot(root,revision).items():(headers/name).write_bytes(data)
  binary=work/(label+'-probe');flags=['-DSTROMSCORE_IDENTITY_TRACE']if label=='after'else[]
  subprocess.run(['c++','-std=c++17','-O2',*flags,'-I',str(headers),str(root/'tools/musical_state_probe.cpp'),'-o',str(binary)],check=True);bins.append(binary)
 for style,path in itertools.product(range(8),range(3)):
  args=[str(style),str(path),'2'];before=subprocess.check_output([str(bins[0]),*args])
  after=subprocess.run([str(bins[1]),*args],capture_output=True,check=True)
  assert before==after.stdout,('ordered MIDI changed',style,path)
  frames=[json.loads(line)for line in after.stderr.splitlines()];assert len(frames)==128
  rows=[tuple(map(int,line.split(b',')))for line in before.splitlines()];ons=collections.Counter(r[1]for r in rows if r[5]==0 and r[4]>0)
  for frame in frames:
   for role in frame['roles']:assert role['attacks']<=ons[role['output']]
  # Include introduction, semantic changes, independent phases and actually unused proposals.
  examples=[];previous=None
  for frame in frames:
   signature=(frame['harmony'],tuple((r['kind'],r['source'])for r in frame['roles']),tuple(m['identity']for m in frame['motifs']))
   if len(examples)<16 and (signature!=previous or frame['bar']in(8,16,32,64,96,127)):
    sample=dict(frame);at=frame['bar']*115200;sample['next_note_ons']=[list(r)for r in rows if at<=r[0]<at+115200 and r[5]==0 and r[4]>0][:12];examples.append(sample)
   previous=signature
  results.append({'style':style,'path':path,'bars':128,'ordered_midi_identical':True,'sha256':hashlib.sha256(before).hexdigest(),'note_ons':dict(ons),'harmonies':sorted({f['harmony']for f in frames}),'examples':examples})
  print('128-bar MIDI and identity trace passed',style,path,flush=True)
(out/'TRACE_SUMMARY.json').write_text(json.dumps({'reference':'4c63314','material_kinds':dict(enumerate(['none','stockPad','stockBass','stockArp','accent','freeLine','hook','rhythm','layer','sequence','event','motif','pedal','harmonicAnchor','answer'])),'ppq':960,'sample_rate':48000,'bpm':100,'key':2,'meter':[4,4],'variation':3,'variety':.5,'block':1920,'cc_enabled':True,'cases':results},indent=2)+'\n')
