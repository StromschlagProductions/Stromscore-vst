"""Measured listening material and individually identified local structure contracts."""
from pathlib import Path
import sys,json,gzip,zipfile,hashlib,csv,statistics
here=Path(__file__).resolve().parent;out=here/'results';base=here.parent/'field-distribution'/'results'
sys.path.insert(0,str(base.parent));from listening import midi,readback,events
pairs=[]
def add(title,s,cohort,case):pairs.append((title,s,cohort,case))
add('01_Barry_X_Fahrt_Y8',1,'trajectories','style1-seed0-scenario5-grid0-z0-bars64-variant0-x0-y0-leg16.csv')
add('02_Williams_Diagonale_20',3,'trajectories','style3-seed0-scenario3-grid0-z0-bars64-variant0-x0-y0-leg16.csv')
for title,s in [('03_Herrmann_UNRUHE100',2),('04_Goldsmith_UNRUHE100',6),('06_Carpenter_UNRUHE100',5),('07_Neutral_Referenz',0)]:add(title,s,'unrest',f's{s}-seed0-sc0-z1-x0.5-y0.5-custom-1.csv')
add('05_CUSTOM_Williams_UNRUHE100',3,'unrest-custom','s3-seed0-sc0-z0.5-x0.7-y0.7-custom100.csv')
readme='''STROMSCORE 4.0 DEV – musikalische Öffnung / 5.12.2026

A = bisheriger DEV-Testbuild 9c4022c, B = geöffneter Entwicklungsstand.
Tatsächliche Generatorausgabe, keine erfundenen Reparaturnoten.
64 Takte, 4/4, D, 100 BPM, 960 PPQ; LF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9.
ST ist ein fester Trigger. Identische Instrumente, Register und Pegel je Paar.
DICHTE 100 %, alle Rollen Auto/Follow, Hauptmelodie und Motive EIN,
kein Aufbau, kein Szenenlimit, HARMONIE HALTEN AUS. Kein CC in diesen Dateien.
Der echte Plugin-CC-/Live-/Exportpfad wird zusätzlich technisch geprüft.

01: X 0→100 bei Y=8 %, Z=0; zuerst acht Viertelnoten halten,
    bis Viertelnote 128 fahren, danach Zielposition halten.
02: entsprechend langsame Diagonale von 0/0 nach 20/20.
03/04/06/07: X/Y=50/50, Z=100 %, unverändert über den gesamten Verlauf.
05: echte automatisch aufgenommene Williams-CUSTOM-Identität von 70/70,
    globale Unruhe 50 %, Extra-Unruhe/CUSTOM-Anzeige 100 %.
07 bleibt als funktionierende Neutral-Extremreferenz hörbar vergleichbar.

Das Entfernen der Färbungssperre verändert den vorhandenen musikalischen
Inhaltshash. Derselbe Seed kann deshalb anderes Anfangsmaterial auswählen.
Eine neue Bassfigur oder ein anderer Akkord muss keine neue Engine-Regel sein.
Barry bleibt bei der kleinen unteren Diagonale teilweise stationär; hier wurde
weder ein schnellerer Materialwechsel noch eine statistische Quote erzwungen.

Mehr Dissonanzen oder Anschläge sind kein musikalisches Qualitätsziel.
Bitte auf Steuerbarkeit, Zusammenhang und Freiraum hören. Die Stil-/Balance-
Abnahme erfolgt durch den Anwender in Studio One.
'''
provenance=[]
with zipfile.ZipFile(out/'MIDI_LISTENING.zip','w',zipfile.ZIP_DEFLATED) as dest:
 dest.writestr('BITTE_LESEN.txt',readme)
 for title,s,cohort,case in pairs:
  for side in ('A','B'):
   archive=base/f'{cohort}-s{s}_RAW.zip' if side=='A' else out/f'opened-s{s}_RAW.zip'
   entry=case if side=='A' else cohort+'/'+case
   with zipfile.ZipFile(archive) as source:raw=source.read(entry)
   encoded=midi(raw);decoded,ons=readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,c,n,v,o) for t,k,c,n,v,o in events(raw))
   name=title+'_'+side+'.mid';dest.writestr(name,encoded);provenance.append(dict(file=name,archive=archive.name,case=entry,sha256=hashlib.sha256(encoded).hexdigest(),notes=ons,readback=True,balanced=True))
 dest.writestr('PROVENANCE.json',json.dumps(provenance,indent=2)+'\n')
(out/'MIDI_LISTENING.txt').write_text(readme);(out/'MIDI_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
# Complete per-template reasons; only existing local source contracts are preserved.
root=here.parents[3];cat=json.loads((root/'data/harmony/catalog.json').read_text());contracts=[]
for t in cat['templates']:
 vs=t.get('voicings',[])
 if vs:contracts.append(dict(id=t['id'],source=t['source_ref'],name=t['name'],coloration=t['coloration'],reason='Explizit notierte Stimmengeometrie; keine Einzelton-Oktavfaltung. Automatische Färbung anderer Rollen bleibt möglich.',voicings=vs,held_slots=[i for i,v in enumerate(vs) if v['held']],held_reason='Notierte Gemeinsamtöne behalten ihren physischen Notenbesitz über die jeweils angegebenen Übergänge.' if any(v['held'] for v in vs) else None))
(out/'LOCAL_VOICING_CONTRACTS.json').write_text(json.dumps(contracts,ensure_ascii=False,indent=2)+'\n')
print('MIDI:',len(provenance),'readbacks passed; local voicing contracts:',len(contracts))
