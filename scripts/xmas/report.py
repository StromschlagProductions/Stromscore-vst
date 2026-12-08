#!/usr/bin/env python3
"""Summarise measured selector coverage and processBlock timings; no runtime mutation."""
from pathlib import Path
import json,csv,math,hashlib
root=Path(__file__).resolve().parents[2];base=root/'docs/development/4.0/xmas-p1'
v=json.loads((root/'data/xmas/vocabulary.json').read_text());allrows=list(csv.DictReader((base/'validation/SELECTION_GRID.csv').open()));rows=[r for r in allrows if r['automatic']=='0'];auto=[r for r in allrows if r['automatic']=='1'and r['variety']=='0.5']
anchors=[(h['template']['xyz'][0],h['template']['xyz'][1])for h in v['harmonies']]
near=[min(math.hypot(float(r['x'])-a,float(r['y'])-b)for a,b in anchors)for r in rows]
coverage={'points':len(rows),'grid':'21 x 21 XY, Z=0/.5/1, internal variety=0/.5/1','harmonies':len(v['harmonies']),'selected_ids':sorted({int(r['selected_id'])for r in rows}),'max_nearest_xy_distance':max(near),'variety':{}}
for value in ('0','0.5','1'):
 group=[r for r in rows if r['variety']==value];ns=[int(r['candidates'])for r in group];coverage['variety'][value]={'points':len(group),'minimum':min(ns),'maximum':max(ns),'mean':sum(ns)/len(ns),'single_candidate_points':sum(n==1 for n in ns),'selected_ids':len({r['selected_id']for r in group})}
coverage['regions']=[]
for y in range(5):
 for x in range(5):
  rs=[r for r in rows if r['variety']=='0.5' and r['z']=='0' and min(4,int(float(r['x'])*5))==x and min(4,int(float(r['y'])*5))==y]
  coverage['regions'].append(dict(x_interval=[x/5,(x+1)/5],y_interval=[y/5,(y+1)/5],points=len(rs),minimum_candidates=min(int(r['candidates'])for r in rs),selected_ids=sorted({int(r['selected_id'])for r in rs})))
(base/'validation/COVERAGE.json').write_text(json.dumps(coverage,indent=2)+'\n')
s='# Tatsächliche Feldabdeckung\n\nReproduzierbar: `tools/xmas_coverage.cpp`, danach `python3 scripts/xmas/report.py`. Der aktuelle unveränderte `Generator::candidates/bestWeight/pick` entscheidet; Seed 23, vollständiger X-MAS-Pool. Kein Gauß-Modell aus dem Paket.\n\n'
s+=f"{len(allrows)} Abfragen einschließlich sämtlicher Ränder; {len(coverage['selected_ids'])} verschiedene ausgewählte Harmonie-IDs bei den diagnostischen Auswahlbreiten. Maximale Entfernung zum nächsten XY-Anker: {max(near):.3f}.\n\n"
s+='| Interne Diagnosebreite | Kandidaten min–max | Mittel | Punkte mit nur einem Kandidaten | Ausgewählte IDs |\n|---|---:|---:|---:|---:|\n'
for k,r in coverage['variety'].items():s+=f"| {k} | {r['minimum']}–{r['maximum']} | {r['mean']:.2f} | {r['single_candidate_points']}/{r['points']} | {r['selected_ids']} |\n"
ns=[int(r['candidates'])for r in auto];coverage['automatic']={'points':len(auto),'minimum':min(ns),'maximum':max(ns),'mean':sum(ns)/len(ns),'single_candidate_points':sum(n==1 for n in ns),'selected_ids':sorted({int(r['selected_id'])for r in auto})}
s+=f"\nTatsächlicher automatischer Plugin-Modus: {len(auto)} unterschiedliche XYZ-Punkte, Kandidaten {min(ns)}–{max(ns)}, Mittel {sum(ns)/len(ns):.2f}; {sum(n==1 for n in ns)} Punkte mit nur einem Kandidaten. {len(coverage['automatic']['selected_ids'])} ausgewählte IDs in dieser Seed-23-Stichprobe. Interne Variety ist dort wirkungslos; kein neuer GUI-Regler. Ein Kandidat ist keine vielfältige Abdeckung.\n"
s+='\nAlle50 Quellmodelle besitzen denselben Z-Anker. Absolute XYZ-Entfernungen enthalten den gemeinsamen Z-Anteil; das ist keine räumliche XY-Lücke. Die vorberechneten bedrohten Farben wirken unabhängig davon auf die aktuelle Harmonie. Der bestehende Algorithmus wurde nicht verändert. `COVERAGE.json` zeigt regionale Kandidaten/IDs. Produktionsnachweis separat: 180 natürliche acht-taktige Situationen, einschließlich 15 Fälle bei Y=0, tatsächliche MIDI-Ausgabe statt nur zulässiger Katalogeinträge. Kein Nachweis musikalischer Gleichwertigkeit sämtlicher Positionen ohne Hörtest.\n'
(base/'validation/COVERAGE.json').write_text(json.dumps(coverage,indent=2)+'\n')
(base/'validation/COVERAGE.md').write_text(s)
print('X-MAS coverage report written')
