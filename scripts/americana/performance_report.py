#!/usr/bin/env python3
"""Describe actual paired timings without discarding peaks or claiming acoustic approval."""
from pathlib import Path
import json,subprocess,hashlib
root=Path(__file__).resolve().parents[2];out=root/'docs/development/4.0/americana-p1/performance';rs=json.loads((out/'RESULTS.json').read_text());extra=json.loads((out/'EXTRA_CONTROLS.json').read_text());peaks=json.loads((out/'PEAK_CONTROLS.json').read_text())if(out/'PEAK_CONTROLS.json').exists()else[]
assert len([r for r in rs if'after'in r])==40 and all(r['before']['digest']==r['after']['digest']for r in rs if'after'in r)
assert all(r['first']['digest']==r['repeat']['digest']for r in rs if'first'in r)
assert len([r for r in extra if r['kind']=='custom_control'])==4 and all(r.get('exact_event_bytes',False)for r in extra if r['kind']=='custom_control')
source=subprocess.check_output(['git','rev-parse','HEAD:Source'],cwd=root,text=True).strip();data=subprocess.check_output(['git','rev-parse','HEAD:data'],cwd=root,text=True).strip()
names=['Neutral','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Dark Synth / Carpenter','Jerry Goldsmith','80s Pop/Rock','Howard Shore','X-MAS'];s='# Performance und musikalische Neutralität – Cinematic Americana P1\n\n'
s+='Tatsächlicher Plugin-Prozessor ohne Synthese,64Samples,44,1/48kHz,100BPM,D,CC und Motivrollen aktiv. Prozess-CPU und Wall-Zeit separat; sämtliche Mittel/Median/p95/p99/p99.9/Maxima/Budgetüberschreitungen und stärksten128 Blöcke stehen unverändert in den JSON-Rohdaten. Keine Compiler-/Sanitizer-/GUI-Testläufe parallel zu diesen Messungen. Linux Cloud ist keine Studio-One-Audioabnahme.\n\n'
s+='40 vollständige gepaarte64-Takt-Läufe: alle zehn bisherigen Profile liefern exakt dieselben samplebezogenen MIDI-/CC-Digests wie der gesicherte X-MAS-Referenzprozessor. Vier weitere CUSTOM-Kontrollen vergleichen die vollständigen tatsächlichen Ereignisdateien bytegleich, einschließlich vorbereiteter M6.2-Felder (Auswahlindex10 unverändert). Sechs doppelte128-Takt-Americana-Szenarien sind exakt deterministisch. Keine neue globale oder abfrageübergreifende musikalische Ergebniszwischenspeicherung.\n\n'
s+='| Bisheriges Profil | CPU-Mittel vorher/nachher µs | Max vorher/nachher µs |\n|---|---:|---:|\n'
for style,name in enumerate(names):
 group=[r for r in rs if r.get('before',{}).get('style')==style];mean=lambda k:sum(r[k]['cpu']['mean']for r in group)/len(group);mx=lambda k:max(r[k]['cpu']['max']for r in group);s+=f"| {name} | {mean('before'):.2f} / {mean('after'):.2f} | {mx('before'):.0f} / {mx('after'):.0f} |\n"
s+='\nDie Werte sind Messungen, keine garantierten Laufzeitobergrenzen. Unterschiede kleiner Mittelwerte und einzelne Maxima werden nicht als bewiesene Beschleunigung oder vollständige Beseitigung der bekannten Linux-Ausreißer ausgegeben. Kontrollwiederholungen in wechselnder Vorher-/Nachher-Reihenfolge stehen in EXTRA_CONTROLS und gegebenenfalls PEAK_CONTROLS.\n\n'
s+='| Americana-Weg | Hz | CPU-Mittel µs (1/2) | p99.9 µs (1/2) | Maximum µs (1/2) | CPU-Budgetüberschreitungen (1/2) |\n|---|---:|---:|---:|---:|---:|\n'
for r in rs:
 if'first'not in r:continue
 a,b=r['first'],r['repeat'];s+=f"| {a['path']} | {a['sr']} | {a['cpu']['mean']:.2f} / {b['cpu']['mean']:.2f} | {a['cpu']['p999']:.1f} / {b['cpu']['p999']:.1f} | {a['cpu']['max']:.0f} / {b['cpu']['max']:.0f} | {a['cpu']['over_budget']} / {b['cpu']['over_budget']} |\n"
s+='\nWeg0 statisch;2 schnelle untere Feldfahrt;5 schnelle Fahrt über das gesamte Feld. Die gestressten Wege automatisieren XYZ in JEDEM64-Sample-Block; normale Mausbewegung aktualisiert wesentlich seltener. Budget1451,25µs bei44,1kHz beziehungsweise1333,33µs bei48kHz. Es bleiben einzelne Überschreitungen, insbesondere Start-/Planungslasten und seltene Spitzen. CPU-Zeit oberhalb des Budgets ist tatsächliche gemessene Verarbeitung und wird nicht pauschal als Scheduling abgetan; deutlich größere Wall-Zeit bei kleiner CPU-Zeit weist dagegen auf externe Unterbrechungen hin. Einzelne Spitzen erfordern weiterhin einen Praxistest. Kein Versprechen aussetzerfreier Wiedergabe auf jedem Laptop.\n\n'
for r in peaks:
 if r['kind']=='shore_peak_control':s+=f"Shore-Wiederholung: Max vorher/nachher {r['before']['cpu']['max']:.0f}/{r['after']['cpu']['max']:.0f}µs; exaktes MIDI/CC.\n\n"
 else:
  a=r['run'];s+=f"Zusätzliche X-MAS-Extremfahrt: Max {a['cpu']['max']:.0f}µs bei Viertelposition {a['peaks'][0]['q']:.3f}.\n\n"
s+='Alle71 Harmoniemodelle und vollständige Figuren bleiben erhalten. Gemeinsame Bindungsindizes, abfragegebundene Memoisierung und die bestehende960-PPQ-Ausführung werden wiederverwendet. Aufwendige Quelldaten-/Frame-/Beziehungsprüfung erfolgt offline. Audiothread: keine neuen Dateien, Validierungsdurchläufe, Heap-Allokationen oder blockierenden Synchronisationen; zusätzliche Drumdaten werden nur beim bestehenden bounded-Snapshotwechsel gelesen. Die Kern- und tatsächlichen Prozessortests prüfen C++-/C-Heap beziehungsweise physischen Notenbesitz.\n\nReproduktion: scripts/americana/measure.py, controls.py. PROVENANCE.json nennt Referenz, Source/Data-Trees und die tatsächlichen Probe-Hashes. Keine Aussage über die Rechenlast eines externen Orchester-VSTi.\n'
(out/'PERFORMANCE.md').write_text(s,encoding='utf-8');print('Measured performance report written; exact legacy pairs40 + CUSTOM4, repeated Americana6')
