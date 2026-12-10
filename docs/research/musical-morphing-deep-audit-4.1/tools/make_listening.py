from pathlib import Path
import mido,csv,gzip,json,hashlib,zipfile
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-morphing-deep-audit-4.1';O=D/'listening';O.mkdir(exist_ok=True)
cases=[('01-Barry-Farbstimme','effective-minor_colour_reference'),('02-Barry-Bassentwicklung','effective-tonic_motion_reference'),('03-CUSTOM-A-regulaer','CUSTOM-colour-unprepared'),('04-CUSTOM-B-vorbereitet','CUSTOM-colour-prepared')]+[(f'{5+i:02}-{name}-Diagonal',f's{s}-diagonal')for i,(s,name)in enumerate([(0,'Neutral'),(1,'Barry'),(2,'Herrmann'),(3,'Williams'),(4,'Morricone'),(5,'Dark-Synth'),(6,'Goldsmith'),(7,'POP-ROCK'),(8,'Shore'),(9,'X-MAS'),(11,'Americana')])]+[('16-Shore-MF22-Fallback','relation-shore_coherent_MF22')]
manifest=[]
for name,id in cases:
 p=D/'recordings'/id;cfg=json.loads((p/'input.json').read_text());source=p/'timing/events.csv.gz';mid=mido.MidiFile(type=0,ticks_per_beat=960);track=mido.MidiTrack();mid.tracks.append(track);track.append(mido.MetaMessage('track_name',name=name,time=0));track.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(cfg['bpm']),time=0));track.append(mido.MetaMessage('time_signature',numerator=cfg.get('num',4),denominator=cfg.get('den',4),time=0));last=0;count=0;worst=0
 raw=gzip.open(source,'rb').read()
 for r in csv.DictReader(raw.decode().splitlines()):
  sample=int(r['sample']);tick=round(sample*cfg['bpm']*960/(cfg['sr']*60));worst=max(worst,abs(tick-sample*cfg['bpm']*960/(cfg['sr']*60)));msg=mido.Message.from_bytes([int(r['status']),int(r['note']),int(r['value'])]);msg.time=tick-last;track.append(msg);last=tick;count+=1
 target=O/(name+'.mid');mid.save(target);manifest.append(dict(file=target.name,case=id,events=count,ppq=960,max_rounding_ticks=worst,raw_csv_sha256=hashlib.sha256(raw).hexdigest(),midi_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),input=cfg))
(O/'MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(O/'README.md').write_text('''# MIDI-Belege – eingefrorene STROMSCORE-4.1-Engine

Alle Dateien stammen aus der tatsächlichen automatischen Plugin-Ausgabe, ohne erzwungenen Katalogindex. Keine neu komponierten Demonstrationen und keine korrigierten Noten. Quelle/Settings/Hash siehe MANIFEST.json. Die CSV-Dateien in recordings/ sind die samplegenauen Messreferenzen; die MIDI-Hörableitung verwendet 960 PPQ und rundet um höchstens einen halben Tick. Notenreihenfolge, Controller, Pausen und Null-Gates bleiben erhalten.

100 BPM, D, 4/4, Seed 23, Dichte 100 %, Melodie/Motive eingeschaltet, keine Fahrt/Aufbau-Längen. Nicht jede Rolle muss in jedem Beispiel spielen. Keine Instrumente oder Programmwechsel vorgeschrieben.

Kanäle: 1 lange Fläche, 2 kurze Fläche, 3 langer Bass, 4 kurzer Bass, 5 Arpeggio/Figur, 6 Tupfer, 7 fester Stich-Trigger, 8 Gegenstimme, 9 Hauptmelodie. Kanal 7 bei Bedarf mit geeignetem Impactpatch belegen oder für rein tonales Hören stummschalten. Orchestrale und elektronische Instrumentierungen sind möglich.

01: Barry bei UNRUHE 0. Zunächst zwei Takte (0,08/0,03), dann in zwei Takten nach (0,24/0,10), Halten/Rückweg/Wiederholung. D–F–A liegen; C#–C–H führt die Farbe. Am Ende schließt der technische Stop sämtliche Noten.

02: Von (0,24/0,10) nach (0,35/0,45), UNRUHE 0. Gehaltener Bass, artikulierter Eintritt und kürzere Zellen. Die Viertelpositionen q11/q12/q14 sind im Bericht erläutert. Keine zusätzliche feste Arpeggio-Pflicht.

03/04: Einzige A/B-Differenz ist die vorhandene vorberechnete CUSTOM-Morphing-Beziehung. Dieselben vollständigen gespeicherten Gedanken und Positionen, Weg (0,10/0,10)→(0,90/0,10) in acht Takten, Rückweg in acht Takten, danach Halten; UNRUHE 0. Die drei gemeinsamen Flächentöne bleiben liegen. CC-Ausgabe beider Dateien ist exakt identisch.

05–15: Je Stil derselbe langsame Diagonalweg (0/0)→(1/1) in acht Takten, Rückweg in acht Takten, danach Halten bis Takt 32, UNRUHE 0. Unterschiede zwischen Stilen und musikalische Pausen sind beabsichtigt nicht vereinheitlicht. Nicht als nachträgliche musikalische Abnahme verstehen.

16: Hörbare native Ersatzfiguren beim geometrisch aktiven Shore-MF22. Die vorgesehenen HS-R11/HS-R26 scheitern am bestehenden Kurzflächen-Dauervertrag. Die Datei enthält deshalb echte weiterlaufende andere Ebenen und keine künstlich erzwungene Vorlagenausgabe.
''')
with zipfile.ZipFile(D/'MORPHING_DEEP_AUDIT_LISTENING.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in sorted(O.iterdir()):z.write(p,p.name)
print('MIDI files',len(manifest))
