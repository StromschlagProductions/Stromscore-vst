#!/usr/bin/env python3
"""Nur lesende Materialinventur; schreibt ausschließlich Berichtsdaten neben diesem Skript."""
from pathlib import Path
import json,csv,hashlib,re,collections
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
rows=[]
def add(datei,bereich,kennung,name,status,teil='',periode='',ereignisse='',tonfunktionen='',bezug=''):
 rows.append(dict(datei=str(datei.relative_to(ROOT)),bereich=bereich,kennung=kennung,name=name,status=status,projektion=teil,periode_ticks=periode,ereignisse=ereignisse,tonfunktionen=tonfunktionen,bezug=bezug))
for p in sorted((ROOT/'data').rglob('*.json')):
 v=json.loads(p.read_text());namespace=p.parent.name
 if p.name=='catalog.json':
  for h in v['templates']:add(p,'Harmonie',h['id'],h['name'],'A: Akkorddaten vorhanden; kein instrumentaler Satz','Harmonie',ereignisse=len(h['chords']),bezug=h.get('source_ref',''))
 elif p.name in ['vocabulary.json','motifs.json']:
  for key in ['figures','rhythms','motifs','sequences','leads','events']:
   for e in v.get(key,[]):
    if not isinstance(e,dict):continue
    enabled=e.get('enabled',True);events=e.get('events',e.get('notes',[]));refs=sorted({str(x.get('reference',x.get('intent','')))for x in events if isinstance(x,dict)})
    add(p,key,e.get('id',e.get('source','')),e.get('name',e.get('source','')),('B: Daten auf bestehende Rollen projiziert'if enabled else'zurückgestellt; nicht aktiv'),e.get('part',','.join(e.get('roles',[]))),e.get('period',''),len(events)if events else '',','.join(refs),e.get('source',''))
for name,folder in [('AM','americana/canonical'),('XM','xmas/canonical'),('HS','howard-shore/canonical-phase2')]:
 p=ROOT/'docs/research'/folder/'daten/rhythmische_modelle.json'
 for e in json.loads(p.read_text())['modelle']:
  # Exakte relative Noten-/Dauerpläne; Instrumentierung bleibt ein eigener Vertrag.
  for lane,events in e['spuren'].items():
   refs=sorted({str(n.get('tonfunktion',''))for n in events});grid=e['raster_pro_takt'];period=e.get('spur_perioden',{}).get(lane,e['periode_schritte']);add(p,'kanonischer Rhythmus',name+'-'+e['id'],e['name'],'A: relativer Bauplan vollständig; Rollenprojektion gesondert prüfen',lane,period*3840//grid,len(events),','.join(refs),e.get('harmonische_voraussetzung',''))
fields=list(rows[0]);
with(OUT/'MATERIAL_NACHWEISE.csv').open('w',newline='',encoding='utf-8')as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
manifest=[]
for p in sorted((ROOT/'docs/research').rglob('*')):
 if not p.is_file()or p.suffix.lower()not in ['.md','.txt','.json','.csv']or OUT in p.parents:continue
 if 'archive'in p.parts or 'werkzeuge'in p.parts:continue
 b=p.read_bytes();manifest.append(dict(datei=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
(OUT/'UNTERSUCHTE_QUELLDATEIEN.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
summary=dict(eintraege=len(rows),kategorien=dict(collections.Counter(r['bereich']for r in rows)),quelldateien=len(manifest),hinweis='Inventar ist kein Nachweis natürlicher MIDI-Auswahl und keine instrumentale Spielbarkeitsfreigabe. Archiv/werkzeuge werden nicht als zusätzliches Material gezählt.')
(OUT/'INVENTAR_ZUSAMMENFASSUNG.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(json.dumps(summary,ensure_ascii=False))
