"""Keep per-run quantiles distinct; describe tails without pooling their medians."""
import json,sys
from pathlib import Path
rows=[json.loads(l)for l in Path(sys.argv[1]).read_text().splitlines()];out=Path(sys.argv[2]);assert len(rows)==1424,('Incomplete matrix',len(rows));lines=['# Isolierte Prozessor-Performance – 3.0','', 'Alle Zeiten in µs. Pro Tabellenzelle schlechtester Einzelversuch; Quantile werden nicht gemittelt. Überschreitungen werden summiert. Vierinstanz-Batches und GUI sind separat in den Rohdaten enthalten.','', '| Hz | Samples | Datensätze | max. Mittel | max. Median | max. p95 | max. p99 | max. p99.9 | CPU-Max. | Wand-Max. | CPU > Budget | Wand > Budget |','|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for sr in(44100,48000):
 for b in(64,128,256,512,1024):
  group=[r for r in rows if r['sample_rate']==sr and r['block']==b and r['instances']==1 and not r['gui']]
  vals=[max(r['cpu_us'][k]for r in group)for k in('mean','median','p95','p99','p999','max')]
  lines.append('| '+' | '.join(map(str,[sr,b,len(group),*[round(x,3)for x in vals],round(max(r['wall_us']['max']for r in group),3),sum(r['cpu_us']['over_budget']for r in group),sum(r['wall_us']['over_budget']for r in group)]))+' |')
lines+=['','## Größte beobachtete Thread-CPU-Blöcke','', '| Start/Peak-Profil | Genre | Hz | Samples | Szenario | Instanzen | CPU-Max. | Wand-Max. | Sample | W vorher/nachher | Akkord |','|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|']
for r in sorted(rows,key=lambda r:r['cpu_us']['max'],reverse=True)[:20]:lines.append('| '+' | '.join(map(str,[f"{r['profile']}/{r['peak_cpu_profile']}",r['genre'],r['sample_rate'],r['block'],r['scenario'],r['instances'],r['cpu_us']['max'],r['wall_us']['max'],r['peak_cpu_sample'],f"{r['peak_cpu_before_wendung']}/{r['peak_cpu_wendung']}",r['peak_cpu_chord']]))+' |')
names=['Neutral','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Dark Synth','Jerry Goldsmith']
lines+=['','## Profile bei 48 kHz / 128 Samples','', 'Schlechtester Einzelwert über profilfixierte Szenarien und beide Wiederholungen; Profilwechselketten bleiben in der Gesamttabelle und den Rohdaten, werden hier aber keinem einzelnen Stil zugerechnet. Keine gemittelten Quantile.','', '| Stil | max. Mittel | max. Median | max. p95 | max. p99 | max. p99.9 | CPU-Max. | Wand-Max. | CPU > Budget | Wand > Budget |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for p,g in [(p,0)for p in range(7)]+[(0,1)]:
 group=[r for r in rows if r['profile']==p and r['genre']==g and r['sample_rate']==48000 and r['block']==128 and r['instances']==1 and not r['gui'] and r['scenario']!=5]
 vals=[max(r['cpu_us'][k]for r in group)for k in('mean','median','p95','p99','p999','max')]
 lines.append('| '+' | '.join(map(str,[names[p] if not g else 'POP/ROCK',*[round(x,3)for x in vals],round(max(r['wall_us']['max']for r in group),3),sum(r['cpu_us']['over_budget']for r in group),sum(r['wall_us']['over_budget']for r in group)]))+' |')
lines+=['','## Gleichzeitige Mehrinstanz- und GUI-Prüfungen','', '| Stil | parallel | GUI | Wdh. | Instanz | CPU-Max. | Wand-Max. | CPU > Budget | Wand > Budget | serieller Batch CPU-Max. |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for r in rows:
 if r['instances']>1 or r['gui']:
  lines.append('| '+' | '.join(map(str,[names[r['profile']]if not r['genre']else 'POP/ROCK',r['parallel'],r['gui'],r['repetition'],r['instance'],r['cpu_us']['max'],r['wall_us']['max'],r['cpu_us']['over_budget'],r['wall_us']['over_budget'],r.get('batch_cpu_us',{}).get('max','–')]))+' |')
lines+=['','Bei parallelen Workern wird die CPU je Instanzthread gemessen; die serielle Batch-Zeit umfasst alle vier Instanzen auf einem Thread. Der GUI-Fall ist zeitlich getaktet und verarbeitet echte Message-Loop-/Native-Peer-Ereignisse. Seine Wandzeit ist kein Windows-/Studio-One-Deadline-Nachweis.']
out.write_text('\n'.join(lines)+'\n')
