"""Actual native automatic MIDI A/B examples; no forced material or rerouting."""
from pathlib import Path
import subprocess,sys,struct,zipfile,json,collections
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs/research/jerry-goldsmith/P1_CORRECTION';F=OUT/'MIDI';F.mkdir(exist_ok=True)
before,after=map(Path,sys.argv[1:3]);examples=[]
def vlq(n):
 b=[n&127];n>>=7
 while n:b.insert(0,128+(n&127));n>>=7
 return bytes(b)
def midi(path,rows):
 data=bytearray(b'\x00\xff\x51\x03\x09\x27\xc0\x00\xff\x58\x04\x04\x02\x18\x08');last=0
 for sample,out,ch,n,v,kind in rows:
  tick=round(sample/30);data+=vlq(tick-last)+bytes([(0xb0 if kind else 0x90 if v else 0x80)|(ch-1),n,v]);last=tick
 data+=b'\x00\xff\x2f\x00';path.write_bytes(b'MThd'+struct.pack('>IHHH',6,0,1,960)+b'MTrk'+struct.pack('>I',len(data))+data)
for name,xyz,path,voices in [('01_Ruhe',(0,0,0),13,0),('02_Tupfer',(.4,.7,.6),13,0),('03_Mitte',(.5,.5,.5),13,0),('04_Fahrt',(.4,.7,.6),11,3)]:
 a=[6,path,voices,512,64,0,3,0,1,0,4,4,0,0,0,2,0,100,0,0,*xyz,0,.5,0,-1,127,1,1,-2,24,67,0,60,84]
 example={'name':name,'args':a,'versions':{}}
 for label,binary in [('A_6e49982',before),('B_Korrektur',after)]:
  p=subprocess.run([str(binary),*map(str,a)],capture_output=True,text=True,check=True)
  rows=[tuple(map(int,line.split(',')))for line in p.stdout.splitlines()];midi(F/(name+'_'+label+'.mid'),rows)
  with (F/(name+'_'+label+'.csv')).open('w')as f:
   f.write('sample,output,channel,note_or_controller,velocity_or_value,type\n');f.write(p.stdout)
  example['versions'][label]={'note_ons':dict(collections.Counter(str(r[1])for r in rows if r[5]==0 and r[4]>0)),'bass_notes':[(r[0]/28800,r[3],r[4])for r in rows if r[1]==2 and r[5]==0 and r[4]>0],'tupfer_notes':[(r[0]/28800,r[3],r[4])for r in rows if r[1]==5 and r[5]==0 and r[4]>0]}
 examples.append(example)
(OUT/'EXAMPLES.json').write_text(json.dumps(examples,indent=2)+'\n')
(F/'README.md').write_text('''# Goldsmith-Korrektur – MIDI-Hörvergleich\n\nA = positiv abgenommene Referenz 6e49982, B = gezielte Bass-/Tupferkorrektur. Jeweils echte automatische Engine-Ausgabe, keine erzwungenen Katalogindizes.\n\n4/4, D, 100 BPM, Variation 3, Abwechslung 50 %, Aufbau/Fahrt AUS, unbegrenzt; hier auf 64 Takte exportiert (2:33,6 min). Bass −2 Oktaven, Bereich MIDI 24–67 (Studio One C0–G3); TU normale Oktave, MIDI 60–84 (C3–C5). Auto und Follow EIN. Beispiele 01–03 ohne HM/GS, Beispiel 04 mit beiden melodischen Rollen und identischer langsamer XYZ-Fahrt (diagnostischer Pfad 11).\n\n01: XYZ 0/0/0 – vorgesehener Liegebass ohne Neuanschlag. 02: 40/70/60 % – gespeicherte TU-Zelle und kontextgerechte Ergänzung. 03: 50/50/50 % – bislang ausgeschlossene TU-Gelegenheiten. 04: kontinuierlicher Betrieb mit XYZ-Bewegung und melodischen Rollen. Alle neun Musikrollen und reguläre CC1/CC11 sind enthalten. Kanäle 1–9 den bestehenden Instrumenten zuordnen; CC-Ausgabe für einen fairen Vergleich in beiden Dateien gleich behandeln. Keine Drums in diesen Beispielen.\n\nCSV-Dateien enthalten tatsächliche Samplepositionen bei 48 kHz; type 0 = Note, type 1 = Controller. MIDI 960 PPQ. Die MIDI-Dateien sind Rohdaten zum Hören mit eigener Instrumentierung, keine Audioaufnahmen oder Qualitätsabnahme.\n''',encoding='utf-8')
with zipfile.ZipFile(OUT/'MIDI_LISTENING.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in sorted(F.iterdir()):z.write(p,p.name)
print(json.dumps(examples,indent=2))
