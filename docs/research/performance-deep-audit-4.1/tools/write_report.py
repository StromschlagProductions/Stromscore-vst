from pathlib import Path
import json,csv
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/performance-deep-audit-4.1';rows=list(csv.DictReader((D/'evidence/TIMING_TABLE.csv').open()));profiles=['Neutral','Barry','Herrmann','Williams','Morricone','Dark Synth','Goldsmith','POP/ROCK','Shore','X-MAS','CUSTOM','Americana']
s='''# STROMSCORE 4.1 – Performance Deep Audit

## Ergebnis und geschützter Stand

Die verbliebene Arbeit konzentriert sich auf vollständige Schichtprüfungen während fortlaufender Parameteränderungen sowie auf wiederholte Motiv-/Einsatzabfragen. Seltene hohe Linux-Spitzen sind erneut vorhanden. Ein Teil enthält nachweisbare Scheduling-Unterbrechungen oder erhöhte Kernelzeit; andere Spitzen besitzen überwiegend belastete Thread-Userzeit. Eine vollständige Erklärung sämtlicher Ausreißer liegt weiterhin nicht vor. Sie werden ausdrücklich **nicht pauschal der virtuellen Umgebung zugeschrieben**.

Es wurde keine Optimierung in die Produkt-Runtime übernommen. Runtime **a2358685**, Produktbranch **e23ce2fb**, Goldreferenz **600748d**, Windows-Paket und Versionsangaben bleiben unverändert. Auch N01/N02 und der ausgeschlossene Goldsmith-Effekt U01 wurden nicht verändert. Private Konsolenprogramme sind Mess-/Diagnosewerkzeuge, keine neuen Plugin-Builds.

## 1. Nachweise, Methode und Grenzen

- Wiederverwendet: die 408 gepaarten Messläufe aus `docs/development/4.1/musical-painter/validation/performance/`, deren 32 Ausreißerwiederholungen, Phase-1-/Phase-2-Berichte und Diagnosewerkzeuge unter `docs/development/4.0/realtime-*`.
- Neu: **82 uninstrumentierte Läufe, 3.298.692 Audiocallbacks**. Elf Stile plus CUSTOM, 64/128 Samples durchgängig; 256/512/1024 Samples gezielt für Herrmann, Williams und POP/ROCK; 48 kHz sowie gezielte 44,1-kHz-Wiederholungen; je 256 Takte statische Langzeitläufe für Herrmann, Williams, POP/ROCK und CUSTOM; vier seriell im selben Block verarbeitete Instanzen als Summenlastprüfung; ein kombinierter Transport-/Stilwechselverlauf.
- Weitere **24 Wiederholungen mit dem unveränderten bisherigen RealtimeRegressionProbe**. Sie behalten insbesondere dessen ursprüngliche Callback-Grenzen bei 44,1 kHz bei. Dies verhindert, dass eine Änderung des Diagnose-Steuerverlaufs mit einem Runtime-Unterschied verwechselt wird.
- Separat: **28 instrumentierte Vergleichsläufe** mit Funktionszählern und verschachtelten Thread-CPU-Timern. Alle 28 MIDI-/CC-Digests entsprechen dem jeweiligen uninstrumentierten Kontrolllauf. Zusätzlich prüft der Morphing-Bericht vollständige geordnete Ereignisdateien. Ein Digest allein ersetzt keinen zukünftigen vollständigen Bytevergleich.
- Rechenintensive Arbeiten und Compiler waren während der beiden eigentlichen Timingserien beendet. Die Läufe erfolgten seriell. Funktionsprofiling und Morphing-Renderings erfolgten danach. Ihre Diagnosezeiten sind **keine Audiodeadline-Messungen**.
- Tatsächlich aufgerufen wird `StromscoreProcessor::processBlock()` der eingefrorenen Release-Implementierung, einschließlich Settings, Generator, Notenverwaltung und CC. Es handelt sich nicht nur um einen isolierten Core-Benchmark. GUI-Fenster, externe Instrumente und ein echter Studio-One-Audiotreiber sind in dieser neuen Serie nicht enthalten.
- 100 BPM, 4/4, D, Seed 23, Aufbau/Fahrt/Szenenlänge aus, Motive/Hauptmelodie und CC an. Statisch X=.17/Y=.335; schnelle Fahrt X=.5+.49·sin(.73q), Y=.5+.49·sin(.51q). Weitere Einstellungen stehen vollständig in `measurements/CASES.json`. CUSTOM nutzt die unveränderte gespeicherte Palette CUSTOM-Mix8.
- Der neue Messläufer teilt an Viertelgrenzen und Abschnittsenden. Bei 48 kHz und 64/128 Samples ist dies mit dem ursprünglichen Raster vereinbar; bei 44,1 kHz entstehen zusätzliche Teilblöcke und Parameterstützpunkte. Die 24 Original-Wiederholungen sind deshalb die direkte Kontrolle alter 44,1-kHz-Ausreißer. Unterschiedliche Steuerverläufe dürfen nicht als MIDI-Regression bewertet werden.
- `getrusage(RUSAGE_THREAD)` liegt außerhalb des gemessenen `processBlock`-Intervalls. Seine User-/Systemzeit umfasst zusätzlich die unmittelbar angrenzenden Uhrenabfragen; sehr kleine Blockwerte besitzen entsprechende Abgrenzungs-/Auflösungsgrenzen. Die Ressourcenwerte erklären Kategorien, nicht einzelne C++-Instruktionen.
- Vier Instanzen werden konservativ seriell aufs gleiche Blockbudget bezogen. Das ist keine Messung der tatsächlichen parallelen DAW-Lastverteilung und kein Laptop-Leistungsversprechen.

Reproduktion: `tools/build_laboratory.py timing`, `tools/run_measurements.py`, `tools/repeat_original_probe.py`; danach getrennt `tools/build_laboratory.py diagnostic`, `tools/run_diagnostics.py`. Vollständige Compiler-/Linkrezepte, Quell- und Binärhashes liegen in `evidence/BUILD_*.json`. Die private Instrumentierung steht ausschließlich in `tools/DIAGNOSTIC_ONLY.patch`; kein entsprechender Patch liegt unter Produkt-Source.

## 2. Uninstrumentierte Laufzeitwerte

Die frühere identische 4.1-Runtime erreichte in 204 Läufen bis **16.412,706 µs Thread-CPU**, 220 CPU- und 228 Wandzeit-Budgetüberschreitungen. Die Medianwerte der damaligen Fallstatistiken waren 7,593 µs Mittelwert und 148,425 µs p99.9. Das sind Mediane über unterschiedliche Fälle, keine gepoolten Perzentile.

Die neue Serie enthält **241 CPU- und 258 Wandzeitüberschreitungen**. Diese Summe umfasst unterschiedliche Laufdauern, Puffer und Vierinstanzlasten; sie ist weder eine Fehlerrate für einen einzelnen Modus noch direkt mit 220/228 vergleichbar. Alle neuen Fallstatistiken einschließlich Median/p95/p99/p99.9/Maximum stehen in `evidence/TIMING_TABLE.csv` und den jeweiligen `timing.json`.

### 2.1 Elf Stile und CUSTOM: 64 Samples / 48 kHz / UNRUHE 0

Budget: **1.333,333 µs**. Statisch und schnelle Fahrt jeweils 16 Takte. Keine Optimierung zwischen den Spalten.

| Stil | statisch Ø µs | Fahrt Ø µs | Fahrt p99 µs | Fahrt p99.9 µs | Fahrt Maximum µs | Fahrt CPU > Budget |
|---|---:|---:|---:|---:|---:|---:|
'''
for style,name in enumerate(profiles):
 a=next(r for r in rows if r['id']==f'all-s{style}-b64-p0');b=next(r for r in rows if r['id']==f'all-s{style}-b64-p5');s+='| '+name+' | '+' | '.join(f'{float(v):.3f}'for v in [a['cpu_mean'],b['cpu_mean'],b['cpu_p99'],b['cpu_p999'],b['cpu_max']])+f" | {b['cpu_over_budget']} |\n"
s+='''
Die erhöhte Arbeit während schneller Eingaben betrifft auch Goldsmith, Shore, X-MAS und Americana. Eine ausschließliche Herrmann-Optimierung würde wichtige Kontrollgruppen übersehen. Gleichzeitig liegen die üblichen Blockzeiten weit unter dem Budget; allein eine Verbesserung des Durchschnitts wäre kein ausreichender Abschlussnachweis.

### 2.2 Konkrete hohe Blöcke und Ressourcen

| Fall | Viertelposition | CPU µs | Wand µs | User/System µs | invol. Wechsel | Seitenfehler |
|---|---:|---:|---:|---:|---:|---:|
'''
for id in ['all-s3-b64-p5','all-s2-b64-p5','repeat-s2-48000-z1-r2','long-s2','all-s10-b64-p5','instances4-s3']:
 j=json.loads((D/'measurements'/id/'timing.json').read_text());p=j['peaks'][0];s+=f"| {id} | {p['q']:.6f} | {p['cpu_us']:.3f} | {p['wall_us']:.3f} | {p['user_us']:.0f}/{p['system_us']:.0f} | {p['nivcsw']} | {p['minor_faults']}/{p['major_faults']} |\n"
s+='''
Befund:

1. Williams bei q=21,24 enthält 31 unfreiwillige Kontextwechsel und etwa 3,88 ms zusätzliche Wandzeit. Herrmann bei q=14,0444 enthält 28 Wechsel. Ein äußerer Scheduling-Anteil ist hier messbar.
2. Herrmann bei q=13,2444 erreicht dagegen 8,109 ms Thread-CPU bei null beobachteten Kontextwechseln und null Seitenfehlern. Dies ist **kein Beleg für bloßes Warten auf die CPU**. Die hoch belastete Userzeit bleibt erklärungsbedürftig.
3. Im statischen Herrmann-Langlauf liegt bei q=767,2489 fast die gesamte 4,102-ms-Spitze in der Systemzeit (3,896 ms). Sie ist anders zu bewerten als eine reine musikalische Suchspitze. Daraus folgt noch keine konkrete blockierende Pluginoperation; entsprechende neue Datei-/Lockoperationen wurden nicht eingeführt.
4. Beim Start mehrerer Instanzen treten kleinere Seitenfehler und erstmals benötigte Speicher-/Codepfade auf. Im gezeigten Vierinstanz-Williams-Start wurden 19 Minor Faults gemessen. Keine Major Faults in diesen Spitzen.
5. Die Cgroup wurde während der neuen Timingserie **nicht zusätzlich gedrosselt** (`nr_throttled` 54.518 vor/nach unverändert). Ihr Limit beträgt zwei CPU-Zeitäquivalente. Dies schließt andere VM-/Kernel-/Frequenzeinflüsse nicht aus.

Die Peaks speichern `harmony` als veröffentlichten **Katalogindex**, nicht als stabile Wendungs-ID. Stabile IDs und tatsächlich klingende Claims werden separat im instrumentierten Replay protokolliert. Der musikalische Kontext darf nicht aus einer Indexzahl wie 26 als angebliche H26 abgeleitet werden.

### 2.3 Exakte Wiederholungen des bisherigen Messwerkzeugs

| Fall | Wiederholungen | CPU-Maxima µs | Position des jeweiligen Maximums |
|---|---:|---|---|
'''
old=json.loads((D/'original-repeats/RESULTS.json').read_text())
for st in [2,3,7,8]:
 a=[r for r in old if r['style']==st];s+=f"| {profiles[st]} / {a[0]['block']} / {a[0]['sr']} | {len(a)} | "+', '.join(f"{r['cpu']['max']:.1f}"for r in a)+' | '+', '.join(f"{r['peaks'][0]['q']:.4f}"for r in a)+' |\n'
s+='''
In jeder dieser vier Gruppen bleibt der MIDI-/CC-Digest identisch. Bei den Fahrten wandert die maximale Last stark zwischen musikalischen Positionen. Der frühere POP/ROCK-Ausreißer von 16,4 ms bei q≈1,115 wird hier nicht identisch reproduziert. Das erklärt ihn nicht nachträglich weg. Shore besitzt dagegen einen reproduzierbaren Startschwerpunkt bei q=0; bei 128 Samples/44,1 kHz bleibt dieser konkrete Original-Wiederholungstest innerhalb seines 2,902-ms-Budgets. Die zusätzlichen 64-Sample-Starttests überschreiten ihr kleineres Budget teilweise.

### 2.4 Langzeit und mehrere Instanzen

| Fall | Takte/Instanzen | Ø µs | p99.9 µs | Maximum µs | CPU > Budget |
|---|---|---:|---:|---:|---:|
'''
for r in rows:
 if r['id'].startswith(('long-','instances4-')):s+=f"| {r['id']} | {'256 / 1'if r['id'].startswith('long-')else'16 / 4 seriell'} | {float(r['cpu_mean']):.3f} | {float(r['cpu_p999']):.3f} | {float(r['cpu_max']):.3f} | {r['cpu_over_budget']} |\n"
s+='''
Die Langläufe zeigen weiterhin seltene Spitzen, aber keine im Mittel fortlaufend ansteigende Verarbeitungszeit als belegten Speicher-/Suchwachstumseffekt. Eine vollständige Leak- oder Audiotreiberprüfung ist damit nicht ersetzt. Vier Herrmann-Instanzen können bereits in der Summenlast das 64-Sample-Budget überschreiten; der unauffällige Durchschnitt ist daher kein Freibrief für beliebige Instanzzahlen.

## 3. Verursachende Pfade und wiederholte Arbeit

### 3.1 Schichtpfad – Herrmann und Goldsmith

Beleg: `diagnostics/all-s2-b64-p5/` und `all-s6-b64-p5/`, jeweils 16 Takte bei schneller Eingabe, UNRUHE 0.

| Abfrage | Herrmann | Goldsmith |
|---|---:|---:|
'''
prof={p.parent.name:{f['name']:f for f in json.loads(p.read_text())['functions']}for p in (D/'diagnostics').glob('*/profile-total.json')}
for name in ['prepareAt','render','prepareLayers','layerFits','locate','allowsPassingHarmony','allowsPassingHarmonyUncached','nextOnset']:
 s+=f"| `{name}` | {prof['all-s2-b64-p5'].get(name,{}).get('calls',0):,} | {prof['all-s6-b64-p5'].get(name,{}).get('calls',0):,} |\n"
s+='''
Quellkette: `processBlock → processSlice → Generator::process → prepareAt → render → prepareLayers → layerFits → locate/chordFor → allowsPassingHarmony`. `prepareLayers` prüft zunächst ein angefordertes Morphing-Bündel, danach vollständige Kandidatengruppen und schließlich die Figuren der einzelnen Ausgänge. Die fortlaufende tatsächliche Eingabe erzeugt zusätzlich zu musikalischen Ereignissen Kontrollarbeit; ein konstanter harmonischer Katalogindex bedeutet dabei nicht, dass die gesamte Prüfung konstant wäre.

`layerFits` betrachtet die vollständige Figur, Registerplatzierung, Polyphonie, Notenlängen, Akkordgrenzen während eines Gates, A/T/V/F/U-Tonabsicht, konkrete harmonische Komponenten und gegebenenfalls Auflösungstöne. Das ist echte musikalische Sicherheitsarbeit. Sie darf nicht durch Prüfung nur der ersten Note oder durch eine gröbere musikalische Entscheidung ersetzt werden.

**Konkrete unnötige Auswertung im Quellcode:** In der Kandidatengruppe steht `fits &= layerFits(...)`. Dadurch werden weitere komplette Mitglieder auch dann geprüft, wenn die Gruppe bereits sicher durchgefallen ist – gegebenenfalls schon aufgrund ihrer X-/UNRUHE-Zulässigkeit. Diese Information beeinflusst keine spätere Freigabe einer bereits ungültigen Gruppe. Eine lokale Kurzschlussprüfung ist ein eng begrenzter Kandidat; ihre konkrete Einsparung ist in diesem Audit noch nicht als uninstrumentierter Vorher-/Nachher-Gewinn gemessen. Auch const-Abfragen dürfen nicht ohne Prüfung ihrer indirekten Cachewirkungen verändert werden.

Die instrumentierten Eigen-/Inklusivzeiten in `evidence/PROFILE_SUMMARY.json` stützen diese Pfadzuordnung, sind wegen Millionen zusätzlicher Uhrenabfragen keine belastbare Millisekunden-Prognose für eine Optimierung. Inklusivzeiten dürfen wegen Verschachtelung nicht aufsummiert werden.

### 3.2 Williams, Barry und allgemeine Motiv-/Einsatzplanung

| Abfrage, schnelle Fahrt | Williams | Barry | Neutral |
|---|---:|---:|---:|
'''
for name in ['nextOnset','motifOccurrence','planMotifNote','authoredMotif','authoredMotifUncached','locate']:
 s+=f"| `{name}` | "+' | '.join(f"{prof[f'all-s{st}-b64-p5'].get(name,{}).get('calls',0):,}"for st in [3,1,0])+' |\n'
s+='''
`nextOnset` muss nominale und rhythmische Termine sowie Noten-/Antwort-/Motivfenster berücksichtigen. Derselbe Cursor wird bereits innerhalb einer Dispatcheriteration wiederverwendet. Dennoch beginnen neue Audioblöcke und veränderte Einstellungen neue Abfragen. Diese fragen unter anderem Vordergrundfenster, Wiederkehr und die einzelnen geplanten Motivnoten erneut ab. Bei statischem Neutral sinkt die Zahl auf 29.116 `nextOnset`-Aufrufe; bei schneller Fahrt sind es 86.544.

Es wäre falsch, jede `motifOccurrence`-Abfrage als vollständige neue Komposition zu zählen. Der bestehende Wiederkehrcache kann sehr früh zurückkehren. Es wäre ebenso falsch, nur die hohe Aufrufzahl von `locate` zur Ursache zu erklären: Der Aufrufer vervielfacht eine überwiegend kleine Positionsberechnung. Vorrang hat das Vermeiden unnötiger vollständiger Verbraucherprüfungen.

### 3.3 Start, Stilwechsel, Seek

Shore statisch (`diagnostics/all-s8-b64-p0/counts.jsonl.gz`, sample 0): 305 authoredMotif-Abfragen, davon 136 vollständige Prüfungen, 17.413 Positionsabfragen und 176 einzelne Motivnotenberechnungen bereits im ersten Callback. Die Wiederkehr-/Einführungsabfragen treffen auf noch nicht etabliertes Material; außerdem werden erstmals Rollen und hörbarer Einstieg vorbereitet. Diese Zähler erklären einen tatsächlich größeren Startarbeitsumfang.

Stilwechsel/Seek müssen bereits vorhandene harmonische Historie, aktuelle Rollen, sichere Freigaben und musikalische Neueinstiege berücksichtigen. Im kombinierten Lauf werden STOP/PLAY an bekannter Position, Rücksprünge und mehrere Profile ausgeführt. Der Messlauf ist kein Ersatz für die bereits nachgewiesenen semantischen Transportregressionen; er zeigt, dass solche vorbereitenden Pfade echte Lastspitzen haben können. Ein Profilwechsel darf nicht durch Stummschalten oder verzögertes Wirksamwerden billiger gemacht werden.

## 4. Vorhandene Wiederverwendung und ihre Grenzen

| Mechanismus | Bereits vorhandener Nutzen | Korrekte Gültigkeitsgrenze |
|---|---|---|
| Statischer Harmony-Binding-Index | Vermeidet lineare Suche in bekannten constexpr-Listen | Exakte Arrayadresse **und** vollständige Anzahl; dynamische/gekürzte Listen behalten den alten Suchpfad |
| Identischer nextOnset-Cursor | Spart zweite identische Abfrage | Nur dieselbe Dispatcheriteration vor einer dazwischenliegenden musikalischen Zustandsänderung |
| PlanningQueryMemo | Authored-Ergebnis und Passing-Zulässigkeit innerhalb einer Abfrage | Generatorbesitzer, dasselbe Settings-Objekt, Cursor-/Phrasen-/Rollenschlüssel; Lebensende vor echtem Dispatch/Recording |
| Motivwiederkehrcache | Verwendet dieselbe geplante Wiederkehr erneut | Identität, Ursprung, Epoche, Fenster, harmonischer Bezug, Beginn-/Suffixzustand und verfügbare Zeit |
| Harmonie-/Stimmführungsplan | Wiederverwendet den erarbeiteten Satz | Bestehender vollständiger planKey einschließlich Eintritshistorie/Benutzerregister und Harmonie; dessen Aufbau kann dennoch wiederholt Arbeit verursachen |
| CUSTOM-Vorbereitung | Teure Nachbarschafts-/Farbanalyse außerhalb Audio | Vollständiger Fingerprint des gespeicherten Inhalts und der Positionen; unbekannte/veraltete Ableitung fällt auf regulären Übergang zurück |

Die vorhandene Memoization wirkt: Williams hat 611.744 authoredMotif-Aufrufe, aber nur 67.075 vollständige authoredMotifUncached-Aufrufe. Bei Goldsmith bleiben dagegen von 4.991.400 Passing-Abfragen 4.742.043 vollständige Prüfungen. Diese stammen vor allem aus Verbraucherprüfungen außerhalb des engen nextOnset-Scratchbereichs. Der Unterschied ist ein gezielter Ansatzpunkt, kein Anlass zu einem pauschalen dauerhaften Cache.

### Abhängigkeiten für mögliche spätere lokale Wiederverwendung

- **Passing-Zulässigkeit:** gesamtes tatsächlich wirksames W einschließlich Klangfarben, Wurzeln, Bassvorgaben/Dauern; locked/harmonyLock; automatische Entwicklung versus explizites Passing; Follow-Fläche/Bass; vollständige `contextualEntrance`-Eignung einschließlich Profil/Genre und Quellstruktur. Während einer nachweislich unveränderten reinen Prüfphase kann der bestehende kurze Scratchbereich wiederverwendbar sein. Nicht über Morphing-/W-/Settings-Änderungen hinweg.
- **layerFits einschließlich Placement:** Sourceinhalt, Start/Cycle, Rolle, komplette zukünftige Harmonieprojektion bis zum Gateende, Quelle/Bass-/Oberkomponenten/Pedale, modal/autorisiert/fused/Stufe, Tonart, tatsächliche Instrumentenfähigkeit/Route/Range/Oktave/Polyphonie/Dauern. Nur ID und XYZ sind **kein vollständiger Schlüssel**.
- **authoredMotif/planMotifNote:** zusätzlich Identität und Inhalt des bereits gehörten Präfixes, Aufnahme-/Abschlusszustand, Cursor, vollständiges Zeit-/Harmonie-/Antwortfenster, gewählte Figur/Variation, Reservierungen und die tatsächlich wirksamen Rollenfähigkeiten. Gleiche Note und gleiche Wendungs-ID genügen nicht.
- **nextOnset über Abfragen hinweg:** zusätzlich alle an-/ausstehenden Events, Aufnahmeveröffentlichung, geänderte Rollen, Ausdrucks-/Transport-/Loop-Epoche und jeder Zustand, der einen neuen frühesten Termin erlauben kann. Dafür liegt hier **kein vollständiger Gültigkeitsbeweis** vor.

Kein abfrageübergreifender Cache wurde eingebaut oder als freigegeben bezeichnet. Die `inspect*`-Hilfen mit Generator-Kopie sind Offline-Diagnostik; ein belegter heißer Audiopfad über diese Kopien wurde nicht festgestellt. `outputDescription()` selektiert bereits direkt einen Ausgang; die vermeintliche Optimierung eines angeblich jedes Mal erzeugten Neuner-Katalogs wäre hier gegenstandslos.

## 5. Priorisierter Maßnahmenplan – keine Implementierungsfreigabe

| Priorität | Konkreter Schritt | Erwarteter Nutzen | Aufwand | Musikalisches Risiko / zwingender Nachweis |
|---|---|---|---|---|
| P1 | Nachweislich aussichtslose Gruppenmitglieder lokal kurzschließen; Prüf-Reihenfolge nur bei identischem Ergebnis ändern | Spart vollständige layerFits-/locate-Ketten für schon ungültige Gruppen; Größenordnung noch zu messen | klein | gering bis mittel wegen indirekter Caches; dieselben gewählten Gruppen, Placements, MIDI/CC in allen Referenzen nachweisen |
| P2 | Bestehende Passing-Scratch-Wiederverwendung auf eine klar abgeschlossene, unveränderte Verbraucher-Prüfphase prüfen | Millionen kleiner Wiederholungen im Layerpfad; tatsächlichen Runtimegewinn erst messen | klein–mittel | nur nach vollständigem oben genanntem Gültigkeitsbeweis; keine Wiederverwendung über W-/Settings-/Ownership-Änderungen |
| P3 | Statische Indizes für Source-Rolle/Gruppe und app-Endpunktmitgliedschaft vorbereiten | Weniger lineare Metadatensuche und nested scans, ohne musikalische Kandidaten zu verlieren | mittel | Reihenfolge/Tie-Breaks müssen exakt bleiben; dynamische/custom Arrays brauchen korrekten Fallback; geringer erwarteter Gewinn als komplette Prüfungen |
| P4 | Reine Motivnotenberechnung zunächst nur innerhalb der vorhandenen Abfragescope auf echte identische Eingaben untersuchen | Hohe wiederholte planMotifNote-/Vordergrundarbeit, besonders Williams | mittel | Präfix/Suffix, aktuelle Harmonie und tatsächliche Reservierungen schützen; keine pauschale ID-basierte Memoization |
| P5 | Persistente Einsatz-/layerFits-Caches erst nach geschlossenem Schlüssel und Ereignisbeweis | Potenziell größer, derzeit nicht sicher quantifizierbar | hoch | hohes Risiko für verpasste Einsätze, falsche Harmonie und kalten Seek; aktuell zurückstellen |
| P6 | Native Windows-/Laptop-Spitzen mit geeignetem Sampling und Treiberkontext reproduzieren | Erklärt Restspitzen und echte kleine Puffer besser als weitere virtuelle Mittelwerte | begrenzt, abhängig vom Zielgerät | kein musikalischer Eingriff; keine pauschale Entwarnung aus Linux-Wandzeiten |

Für jeden späteren Runtimekandidaten: zuerst Einzelursache isolieren, dann vollständige **geordnete** aktuelle-4.1-MIDI-/CC-Bytevergleiche einschließlich 1.649 vorhandener Produktionsverläufe, Transport/CUSTOM/Morphing und N01/N02/unverändertem U01-Kontrollfall. Danach wiederholte uninstrumentierte Spitzenmessungen im Wechsel vorher/nachher, ohne gleichzeitige Last. Keine weiteren Prüfungen unveränderter Komponenten nur zur Zahlenvermehrung.

## 6. Verbleibende Unsicherheiten und nächste Entscheidung

Die genaue Instruktionsursache sämtlicher seltener hohen Linux-Userzeitspitzen ist nicht bewiesen. Gleiches MIDI und wechselnde Peakpositionen widerlegen eine pauschale feste musikalische Ursache, beweisen aber nicht automatisch externes Scheduling. Funktionsinstrumentierung lokalisiert Arbeit, verändert deren Kosten und kann seltene ursprüngliche Störungen nicht nachträglich samplen. Vorhandenes Hardware-Sampling war in dieser Umgebung nicht nutzbar; eine native Zielplattform bleibt der passende Folgeschritt.

Die günstigste technische Richtung ist daher das gezielte Entfernen bereits bewiesener Mehrfach-/Aussichtslosigkeitsarbeit. Weder die musikalische Prüfungstiefe noch die XY-Reaktion, UNRUHE, das Vokabular oder Musical Morphing sollten zur CPU-Einsparung reduziert werden. Dieser Audit schließt die Untersuchung mit einem priorisierten Plan ab; er erklärt die Runtime nicht für auf jedem Zielgerät deadlinesicher.

## Datenzugang

- `measurements/CASES.json`, `ENVIRONMENT.json`, je Fall `input.json` und `timing.json`.
- `original-repeats/RESULTS.json`: direkte alte Werkzeug-/Callback-Kontrollen.
- `evidence/TIMING_TABLE.csv`, `PROFILE_SUMMARY.json`, `DIAGNOSTIC_PARITY.json`.
- `diagnostics/*/counts.jsonl.gz`, `states.jsonl.gz`, `profile-total.json`.
- `evidence/BUILD_*.json` und `tools/`: eingefrorene Quellen, Instrumentierung und reproduzierbare Compiler-/Ausführungsrezepte.
'''
(D/'PERFORMANCE_DEEP_AUDIT.md').write_text(s)
