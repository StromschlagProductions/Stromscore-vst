"""Listening SMFs from complete captured production events; CSV is exact sample-order evidence."""
from pathlib import Path
import mido,csv,gzip,json,collections,zipfile,hashlib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-morphing-refinement';A=Path('/workspace/work/stromscore-morphing-deep/docs/research/musical-morphing-deep-audit-4.1');out=D/'listening';out.mkdir(exist_ok=True)
selection=[('b1-role','relation-shore_coherent_MF07'),('b1-role','relation-shore_coherent_MF22'),('b1-role','relation-shore_coherent_MF26'),('b1-role','relation-shore_coherent_MF29'),('b2','s1-diagonal')];roles=['LF','KF','LB','KB','AR','TU','ST','GS','HM','DRUMS'];manifest=[]
def notes(data):
 held={};result=[]
 for r in data:
  status=int(r['status']);n=int(r['note']);v=int(r['value']);at=int(r['sample']);kind=status&240;key=(status&15,n)
  if kind==144 and v:held[key]=(at,v)
  elif kind==128 or(kind==144 and not v):
   if key in held:
    begin,velocity=held.pop(key);result.append(dict(begin=begin/28800,end=at/28800,role=roles[key[0]]if key[0]<10 else str(key[0]+1),note=n,velocity=velocity))
 return result
for phase,id in selection:
 record=dict(id=id,phase=phase,variants={})
 for label,p in [('before',A/'recordings'/id/'timing/events.csv.gz'),('after',D/'recordings'/phase/id/'events.csv.gz')]:
  raw=gzip.open(p,'rb').read();rows=list(csv.DictReader(raw.decode().splitlines()));byChannel=collections.defaultdict(list)
  for r in rows:byChannel[int(r['status'])&15].append(r)
  mid=mido.MidiFile(type=1,ticks_per_beat=960);conductor=mido.MidiTrack();mid.tracks.append(conductor);conductor.extend([mido.MetaMessage('track_name',name=id+' '+label),mido.MetaMessage('set_tempo',tempo=600000),mido.MetaMessage('time_signature',numerator=4,denominator=4)])
  for channel,data in sorted(byChannel.items()):
   track=mido.MidiTrack();mid.tracks.append(track);track.append(mido.MetaMessage('track_name',name=roles[channel]if channel<10 else'Channel '+str(channel+1)));previous=0
   for r in data:
    tick=round(int(r['sample'])*960/28800);message=mido.Message.from_bytes([int(r['status']),int(r['note']),int(r['value'])]);message.time=tick-previous;track.append(message);previous=tick
  target=out/(phase+'-'+id+'-'+label+'.mid');mid.save(str(target));ns=notes(rows);metrics={}
  for role in roles:
   subset=[n for n in ns if n['role']==role];spans=sorted((n['begin'],n['end'])for n in subset);union=[]
   for begin,end in spans:
    if union and begin<=union[-1][1]:union[-1]=(union[-1][0],max(end,union[-1][1]))
    else:union.append((begin,end))
   metrics[role]=dict(note_ons=len(subset),gate_quarters=sum(b-a for a,b in union),zero_gates=sum(n['begin']==n['end']for n in subset))
  record['variants'][label]=dict(csv_sha256=hashlib.sha256(raw).hexdigest(),midi_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),metrics=metrics,events_near_focus=[n for n in ns if (8.5<=n['begin']<=16 if phase=='b1-role'else 49<=n['begin']<=56)])
 manifest.append(record)
(D/'evidence/LISTENING_AND_EVENTS.json').write_text(json.dumps(manifest,indent=2)+'\n')
(out/'README.md').write_text('''# Getrennte Morphing-Versuche – keine Produktfreigabe\n\n100 BPM, 4/4, D, 960 PPQ. Vollständige Engine-Ausgabe mit CC, ohne erfundene oder ausgedünnte Musiknoten. CSV-Dateien behalten die ursprünglichen Samples und die vollständige Ereignisreihenfolge; SMF rundet Samplezeitpunkte auf MIDI-Ticks und trennt Kanäle in Spuren.\n\nKanal1 LF,2 KF,3 LB,4 KB,5 AR,6 TU,7 ST,8 GS,9 HM. Orchestrale Instrumente nach eigener Zuordnung; ST ist fester Trigger. CC1/CC11 beim Import mit übernehmen. Gleiche Sounds und Pegel für A/B verwenden.\n\nB1: MF07 Prozession, MF22 Hymnenpuls/Heldengeste, MF26 Kriegsverdichtung und MF29 Trauermarsch. Besonders ab Takt3 hören (q8). Es werden ganze Quellen zwischen LF/KF oder LB/KB umgeordnet; ihre notierten Dauern und Velocities bleiben unverändert. Mehr Auswahl oder Aktivität ist kein Qualitätsbeweis. Gerade die kurzen Teile von R26/R28 können für reale Long-Patches ungeeignet bleiben.\n\nB2: s1-diagonal. Takt14, Schlag1 (q52): vorher wird die bereits laufende Wendung beim Korridoreintritt auf eine andere Phase gesetzt; nachher bleibt ihr Ursprung q49 erhalten. Den Zusammenhang vor und nach Takt14 hören, nicht nur den einzelnen Bassanschlag.\n\nB1 und B2 sind voneinander isoliert und fehlen beide im Windows-Performancebuild. Weder diese MIDI-Dateien noch technische Eignung ersetzen die akustische Abnahme im tatsächlichen Instrumentenpatch.\n''')
with zipfile.ZipFile(D/'MORPHING_EXPERIMENTE_MIDI.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in sorted(out.iterdir()):z.write(p,p.name)
print('saved',len(selection)*2,'whole-engine SMFs')
