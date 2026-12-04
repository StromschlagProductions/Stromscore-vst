"""Export measured E streams; no added musical events or reconstructed performances."""
from pathlib import Path
import csv,io,zipfile,struct,json,hashlib,collections
here=Path(__file__).resolve().parent;out=here/'results'
roles=['LF','KF','LB','KB','AR','TU','ST','GS','HM']
def vlq(n):
 assert n>=0;r=[n&127];n>>=7
 while n:r.insert(0,(n&127)|128);n>>=7
 return bytes(r)
def events(raw):
 return [tuple(map(int,r[1:])) for r in csv.reader(io.StringIO(raw.decode())) if r[0]=='E']
def midi(raw):
 es=events(raw);tracks=[]
 for output,name in enumerate(roles):
  name=name.encode();body=b'\0\xff\x03'+vlq(len(name))+name;previous=0
  if output==0:body+=b'\0\xff\x51\x03\x09\x27\xc0\0\xff\x58\x04\x04\x02\x18\x08'
  for at,kind,ch,key,v,o in es:
   if o!=output:continue
   tick=round(at/30);body+=vlq(tick-previous)+bytes([(0xb0 if kind else 0x90 if v else 0x80)+ch-1,key,v]);previous=tick
  body+=b'\0\xff\x2f\0';tracks.append(b'MTrk'+struct.pack('>I',len(body))+body)
 return b'MThd'+struct.pack('>IHHH',6,1,9,960)+b''.join(tracks)
def readback(data):
 assert data[:14]==b'MThd'+struct.pack('>IHHH',6,1,9,960);pos=14;result=[]
 def readvlq():
  nonlocal pos
  n=0
  for _ in range(4):
   b=data[pos];pos+=1;n=(n<<7)|(b&127)
   if b<128:return n
  raise AssertionError('overlong VLQ')
 for output in range(9):
  assert data[pos:pos+4]==b'MTrk';length=struct.unpack('>I',data[pos+4:pos+8])[0];pos+=8;end=pos+length;tick=0;closed=False
  while pos<end:
   tick+=readvlq();status=data[pos];pos+=1
   if status==255:
    kind=data[pos];pos+=1;size=readvlq();pos+=size
    if kind==47:assert size==0;closed=True
   else:
    key,v=data[pos:pos+2];pos+=2;assert key<128 and v<128
    assert status&240 in (128,144,176)
    result.append((tick,int(status&240==176),(status&15)+1,key,v if status&240!=128 else 0,output))
  assert pos==end and closed
 assert pos==len(data);ledger=collections.Counter();ons=0
 for tick,kind,ch,key,v,o in sorted(result,key=lambda r:r[0]):
  if kind:continue
  pair=ch,key
  if v:ledger[pair]+=1;ons+=1;assert ledger[pair]==1
  else:ledger[pair]-=1;assert ledger[pair]==0
 assert not any(ledger.values())
 return result,ons

def main():
 spec=[]
 def add(title,left,right,lcase,rcase=None):spec.append((title,left,right,lcase,rcase or lcase))
 add('01_Neutral_UNRUHE_75_100','unrest-s0','unrest-s0','s0-seed0-sc0-z0.75-x0.5-y0.5-custom-1.csv','s0-seed0-sc0-z1-x0.5-y0.5-custom-1.csv')
 for n,s in ((2,1),(3,3),(4,2)):
  add(f'{n:02d}_'+{1:'Barry',3:'Williams',2:'Herrmann'}[s]+'_Vorlagenschutz','unrest-s'+str(s),'templates-open-s'+str(s),f's{s}-seed0-sc0-z1-x0.5-y0.5-custom-1.csv')
 add('05_CUSTOM_Williams_100','unrest-custom-s3','templates-custom-open-s3','s3-seed0-sc0-z0.5-x0.7-y0.7-custom100.csv')
 add('06_Williams_untere_Diagonale','trajectories-s3','diagnostic-s3','style3-seed0-scenario3-grid0-z0-bars64-variant0-x0-y0-leg16.csv','style3-seed0-scenario3-grid0-z0-bars64-variant1-x0-y0-leg16.csv')
 for n,s in ((7,1),(8,6)):
  add(f'{n:02d}_'+{1:'Barry',6:'Goldsmith'}[s]+'_breite_Oeffnung','trajectories-s'+str(s),'active-open-s'+str(s),f'style{s}-seed0-scenario3-grid0-z0-bars64-variant0-x0-y0-leg16.csv',f's{s}-seed0-sc3-x0-y0.csv')
 readme='''STROMSCORE – Feldverteilung / UNRUHE / kontrollierte Öffnung, 4.12.2026

Diese Dateien sind HÖRVERGLEICHE einer Untersuchung, kein neuer Pluginstand.
Die Engine im Repository und das offizielle Release wurden nicht verändert.
Alle Dateien: 64 Takte, 4/4, D, 100 BPM, 960 PPQ; ohne Fahrt/Szenenlimit,
DICHTE 100 %, alle Rollen an, Melodie/Legato/Motive an, Auto, Follow EIN.
MIDI-Spuren und Kanäle: LF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9.
ST ist ein fester Trigger. Gleiche Patches, Register und Pegel je Paar verwenden.
Keine Instrumente/Audio und in diesen Beispielen keine CC-Automation enthalten.
Noten und Zeiten stammen vollständig aus den archivierten Generatorausgaben.
SMF-Zeitauflösung: 1 Tick = 30 Samples bei 48 kHz/100 BPM; max. Rundung 15 Samples.

01 Neutral: A UNRUHE 75 %, B 100 %, statisch X/Y 50/50. Funktionsreferenz.
02 Barry / 03 Williams: A aktueller Stand, B pauschale flexible Akkordfärbung
   im temporären Diagnosekatalog. UNRUHE 100 %, X/Y 50/50.
   Es werden die vorhandenen Mechanismen freigegeben, keine neuen Figuren.
04 Herrmann: derselbe Test. Auch B behebt die separate KF-Rollenreservierung
   nicht. Deshalb keine Behauptung, dass bloßes Entschützen alles löst.
05 CUSTOM Williams: A aktueller Stand, B auch die implizite Färbungssperre
   der CUSTOM-Projektion geöffnet. Quelle X/Y 70/70, globale UNRUHE 50 %,
   CUSTOM-Anzeige 100 % (Extra 100 %). Tatsächliche automatisch aufgenommene
   Identität, keine erzwungene Katalog-ID. Ursprüngliches HARMONIE HALTEN
   außerhalb CUSTOM bleibt in dieser Diagnose geschützt.
06 Williams: langsame Diagonale 0/0 → 20/20. A aktueller Stand; B nur der
   Intensitäts-Ruhemodus deaktiviert, alle übrigen Regeln unverändert.
07 Barry / 08 Goldsmith: dieselbe Diagonale; B breitere Diagnoseöffnung:
   flexible Färbung, Ruhemodus aus, vorhandene Beibehaltungsschwelle nur bei
   Benutzerbewegung auf 1. Stationäre autonome Beibehaltung bleibt unverändert.
   Das ist ausdrücklich KEIN bereits abgenommener Änderungsvorschlag: bei Barry
   verbessert mehr Wechselaktivität die Vollständigkeit der Verläufe nicht.
Diagonalen: zunächst 8 Viertelnoten halten, dann bis Viertelnote 128 fahren,
anschließend Position halten. Keine zusätzliche GUI-/DAW-Automation erforderlich.

Wichtig: Der breite Färbungswechsel verändert auch den bestehenden Materialhash.
Darum kann derselbe Seed anderes Ausgangsmaterial ergeben. Isolierte Start- und
Tonprüfungssperren sind zusätzlich in den Messdaten getrennt untersucht.
Mehr Anschläge, mehr Rauheit oder weniger Slot-0-Zeit beweisen keine bessere Musik.
Bitte besonders auf Zusammenhang, Steuerbarkeit und Freiraum hören.
'''
 (out/'MIDI_LISTENING.txt').write_text(readme)
 provenance=[];examples=[]
 with zipfile.ZipFile(out/'MIDI_LISTENING.zip','w',zipfile.ZIP_DEFLATED) as dest:
  dest.writestr('BITTE_LESEN.txt',readme)
  for title,left,right,lcase,rcase in spec:
   for side,archive,case in (('A',left,lcase),('B',right,rcase)):
    with zipfile.ZipFile(out/(archive+'_RAW.zip')) as source:raw=source.read(case)
    encoded=midi(raw);decoded,ons=readback(encoded);expected=[(round(t/30),k,c,n,v,o) for t,k,c,n,v,o in events(raw)]
    assert sorted(decoded)==sorted(expected)
    filename=title+'_'+side+'.mid';dest.writestr(filename,encoded)
    provenance.append(dict(file=filename,archive=archive+'_RAW.zip',case=case,raw_sha256=hashlib.sha256(raw).hexdigest(),midi_sha256=hashlib.sha256(encoded).hexdigest(),ppq=960,note_ons=ons,readback_matches=True,balanced=True))
    if title.startswith(('02','03','04')):
     rows=list(csv.reader(io.StringIO(raw.decode())));riss=[r for r in rows if r[0]=='D' and r[2]=='-1001']
     examples.append(dict(file=filename,first_riss_notes=[dict(seconds=int(r[1])/48000,role=roles[int(r[3])],midi=int(r[4]),velocity=int(r[5])) for r in riss[:9]],final_counts=next(list(map(int,r[1:])) for r in reversed(rows) if r[0]=='A')))
  dest.writestr('PROVENANCE.json',json.dumps(provenance,ensure_ascii=False,indent=2)+'\n')
 (out/'MIDI_PROVENANCE.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+'\n');(out/'NOTE_EXAMPLES.json').write_text(json.dumps(examples,ensure_ascii=False,indent=2)+'\n')
 print(len(provenance),'actual-output MIDI files; full SMF readback and note ledgers passed')
if __name__=='__main__':main()
