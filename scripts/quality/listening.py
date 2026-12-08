from pathlib import Path
import subprocess,json,os,zipfile,gzip,hashlib,sys,csv
from midi_from_events import smf
before,after,target=sys.argv[1:];out=Path(target);out.mkdir(parents=True,exist_ok=True);records=[]
env=dict(os.environ,DISPLAY=':96',XDG_CONFIG_HOME='/tmp/quality-ui-config',XDG_CACHE_HOME='/tmp/shore-font-cache')
for style,name in [(8,'Shore'),(9,'XMAS'),(11,'Americana')]:
 for path,label in [(0,'statisch'),(1,'kleine-Bewegungen'),(2,'untere-Feldfahrt')]:
  for tag,exe in [('A-vorher',before),('B-nachher',after)]:
   file=out/f'{name}-{label}-{tag}.mid';dump=out/(file.stem+'.csv');args=[exe,str(style),str(path),'512','48000','32','23','0',str(dump)];r=subprocess.run(args,env=env,capture_output=True,text=True,check=True);row=json.loads(r.stdout);smf(csv.reader(dump.open()),file);raw=dump.read_bytes();gzip.open(out/(dump.name+'.gz'),'wb').write(raw);dump.unlink();records.append(dict(file=file.name,actual_processor=True,command=args,digest=row['digest'],event_sha256=hashlib.sha256(raw).hexdigest(),midi_sha256=hashlib.sha256(file.read_bytes()).hexdigest()));print(file.name,flush=True)
(out/'PROVENANCE.json').write_text(json.dumps(records,indent=2))
with zipfile.ZipFile(out/'QUALITY_REVISION_AB.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in out.iterdir():
  if p.suffix=='.mid'or p.name in ['PROVENANCE.json','HOERANLEITUNG.md']:z.write(p,p.name)
print('18 actual processor MIDI/CC hearing examples; no invented notes or curves')
