"""Abgeleitete Tabellen und Beleg-MIDI aus unveränderten Prozessoraufnahmen, keine neuen Renderings."""
from pathlib import Path
import json,collections,csv,gzip,struct,hashlib,zipfile
P=Path(__file__).resolve().parents[1];R=json.loads((P/'CASE_RESULTS.json').read_text());T=json.loads((P/'measurements/runtime-tables.json').read_text());I=json.loads((P/'INVENTORY.json').read_text());E=json.loads((P/'EPISODES.json').read_text());C=json.loads((P/'CC_SUMMARY.json').read_text())
names={x['id']:x['name'] for x in T['profiles']};names[10]='CUSTOM (ruhiges Barry-Feld)'
rows=['# Abgeleitete Produktionsdaten','', 'Alle Zahlen sind MIDI-Beobachtungen, keine musikalischen Sollquoten. Quellen und methodische Grenzen: QUALITY_AUDIT.md. 29 Fälle je Stil, CUSTOM zusätzlich mit JAM und zwei weiteren gespeicherten Feldern.','', '## Natürliche Material- und Instrumentenerreichbarkeit','', 'Die „gehört“-IDs sind bestehende Runtime-Beobachtungen in Viertelnoten-Snapshots; bei sehr kurzen Gedanken kann diese Liste unvollständig sein. Note-on-Zahlen stammen dagegen vollständig aus der tatsächlichen MIDI-Ausgabe. Unterschiedliche Falllängen nicht als Stilranking vergleichen.','', '| Stil | Pool | beobachtete Wendungs-IDs | HM / GS Note-ons | Piano / Horns / Trumpets / Low Brass Note-ons | tatsächlich beobachtete Colour-IDs |','|---|---:|---:|---:|---:|---|']
profile=[]
for s in [0,1,2,3,4,5,6,7,8,9,11,10]:
 cases=[r for r in R if r['style']==s and not r['case'].startswith('CUSTOM-Mix')];pool=next((len(t['harmonies'])for t in T['profiles']if t['id']==s),None);h={h[0]for r in cases for h in r['harmonies']};stats={k:sum(r['roles'][k]['attacks']for r in cases)for k in cases[0]['roles']};ids=sorted({v[1]for r in cases for role,vs in r['heard_material'].items()if role in ['PIANO','HORNS','TRUMPETS','LOW_BRASS']for v in vs if v[0]==15});mids=sorted({v[1]for r in cases for role,vs in r['heard_material'].items()if role in ['HM','GS']for v in vs if v[0]==11 and v[1]})
 profile.append(dict(style=s,name=names[s],cases=len(cases),bars=sum(r['bars']for r in cases),pool=pool,observed_harmony_ids=sorted(h),attacks=stats,observed_colour_ids=ids,observed_nonzero_authored_motif_ids=mids))
 rows.append(f"| {names[s]} | {pool or 'gespeichert'} | {len(h)} | {stats['HM']} / {stats['GS']} | "+' / '.join(str(stats[k])for k in ['PIANO','HORNS','TRUMPETS','LOW_BRASS'])+' | '+(', '.join(map(str,ids))or 'keine (Pop-Piano läuft als Stock-Pad)')+' |')
rows+=['','## Unverändertes XYZ über 256 Takte','', 'X/Y/Z = 50/50/50 %, Seed 23, D, 100 BPM, 4/4. „Wendungen“ zählt IDs, nicht Slots. Unterbrechungen sind Rollenpausen, nicht automatisch Fehler. CUSTOM hier nur das ruhige Zweipunkt-Barry-Feld.','', '| Stil | Wendungen | HM Noten / klingende Zeit / längste Pause in Takten | GS Noten / klingende Zeit / längste Pause in Takten | maximale Horn-Note in Takten |','|---|---:|---|---|---:|']
for s in [0,1,2,3,4,5,6,7,8,9,11,10]:
 r=next(r for r in R if r['style']==s and r['bars']==256);parts=[]
 for role in ['HM','GS']:
  v=r['roles'][role];parts.append(f"{v['attacks']} / {100*v['sounding_fraction']:.1f} % / {v['longest_silence_bars']:.2f}")
 rows.append(f"| {names[s]} | {len({x[0]for x in r['harmonies']})} | {' | '.join(parts)} | {r['roles']['HORNS']['max_gate_quarters']/4:.2f} |")
rows+=['','## Zusätzliche tatsächlich gespeicherte CUSTOM-Mischfelder','', '| Feld | Fälle | tatsächlich beobachtete Herkunftsstile | HM / GS Noten | Piano / Horns / Trumpets / Low Brass |','|---|---:|---|---:|---:|']
for prefix in ['CUSTOM-Mix5','CUSTOM-Mix8']:
 cases=[r for r in R if r['case'].startswith(prefix)];src=sorted({x for r in cases for x in r['source_styles']});counts={k:sum(r['roles'][k]['attacks']for r in cases)for k in cases[0]['roles']}
 rows.append(f"| {prefix} | {len(cases)} | {', '.join(names[x]for x in src)} | {counts['HM']} / {counts['GS']} | "+' / '.join(str(counts[k])for k in ['PIANO','HORNS','TRUMPETS','LOW_BRASS'])+' |')
rows+=['','Die Wege erreichen nicht jeden Punkt jedes Feldes. Nicht beobachtete Herrmann-/Dark-Synth-Punkte in Mix8 sind kein Beweis technischer Unerreichbarkeit. Gespeicherte Quellenintensität und aktuelle CUSTOM-Feldkoordinate sind verschiedene Größen.','', '## Ganze Rollenbilanz','', '| Rolle | Note-ons insgesamt | Fälle mit mindestens einem Note-on | Null-Gates (gleiches Sample) |','|---|---:|---:|---:|']
for k in R[0]['roles']:
 rows.append(f"| {k} | {sum(r['roles'][k]['attacks']for r in R)} | {sum(r['roles'][k]['attacks']>0 for r in R)} | {sum(r['roles'][k]['zero_gates']for r in R)} |")
rows+=['','DRUMS war in dieser natürlichen Matrix absichtlich AUS (Werkseinstellung); keine erfundene Drum-Abdeckung. Quellprüfung und wiederverwendete tatsächliche P2-Prozessor-/Exportprüfung mit Drums: QUALITY_AUDIT.md.','']
(P/'PRODUCTION_TABLES.md').write_text('\n'.join(rows));(P/'PROFILE_MEASUREMENTS.json').write_text(json.dumps(profile,ensure_ascii=False,indent=2)+'\n')
# Byte-order-preserving performance track. SMF Tick rounding is documented, CSV remains exact sample evidence.
def vlq(n):
 a=[n&127];n>>=7
 while n:a.append((n&127)|128);n>>=7
 return bytes(reversed(a))
def meta(t,b):return b'\x00\xff'+bytes([t])+vlq(len(b))+b
def chunk(b):return b'MTrk'+struct.pack('>I',len(b))+b
selected=['s1-p1-z1-seed23-b32-j0','s0-p3-z1-seed23-b32-j0','s0-p2-z0.5-seed23-b256-j0','s3-p2-z0.5-seed23-b256-j0','s11-p2-z0.5-seed23-b256-j0','CUSTOM-Mix5-p7-z0-j0']
out=P/'listening';out.mkdir(exist_ok=True);manifest=[]
for name in selected:
 events=[]
 with gzip.open(P/'measurements'/name/'events.csv.gz','rt')as f:
  for r in csv.DictReader(f):events.append(tuple(map(int,[r['sample'],r['status'],r['note'],r['value']])))
 track=meta(3,name.encode())+meta(81,(600000).to_bytes(3,'big'))+meta(88,bytes([4,2,24,8]));last=0
 for sample,status,n,v in events:
  tick=round(sample/30);assert tick>=last;track+=vlq(tick-last)+bytes([status,n,v]);last=tick
 track+=meta(47,b'');data=b'MThd'+struct.pack('>IHHH',6,0,1,960)+chunk(track);file=out/(name+'.mid');file.write_bytes(data);manifest.append({'case':name,'file':file.name,'midi_events':len(events),'sha256':hashlib.sha256(data).hexdigest(),'type':0,'ppq':960,'bpm':100,'origin':'unmodified actual processor CSV, only sample-to-tick rounding; no reconstruction or enhancement'})
(out/'MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(P/'QUALITY_AUDIT_MIDI.zip','w',zipfile.ZIP_DEFLATED)as z:
 for f in sorted(out.iterdir()):z.write(f,'QUALITY_AUDIT_MIDI/'+f.name)
print(len(R),'cases',sum(r['bars']for r in R),'bars',sum(v['zero_gates']for r in R for v in r['roles'].values()),'zero gates;',len(manifest),'unaltered listening sequences')
