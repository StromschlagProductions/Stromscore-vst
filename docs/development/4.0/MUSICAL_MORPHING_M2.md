# M2 – XY-Annäherung unabhängig von UNRUHE

Grundlage: M1 `9aaa58a`, V9 und Rhythmuscache-Korrektur. Musikalisch abgenommene Referenz `3c1ced0` bleibt unverändert archiviert. V11 bleibt ausgeschlossen. Keine M3-Familie und keine weiteren Vorlagen hinzugefügt.

## Umsetzung und beabsichtigte Änderungen

`geometry.selection_space = xy` entfernt UNRUHE sowohl aus der Entfernung zu den freigegebenen Beziehungen als auch aus der Konkurrenzprüfung gegen gewöhnliches Material. Projektion, Annäherungskoordinate und lokale Ausdehnung bleiben dieselben XY-Größen. Es gibt keinen Mindest-Unruhewert und keine Z-abhängige Bevorzugung einer Übergangsfamilie. Ein 51×51-Feldraster wird über Z=0/20/30/60/75/80/100 auf identische Beziehung und identische Annäherungskoordinate geprüft.

Die unveränderten Anwendungen sind H01/H02 (Farbstimme), H02/H07 (Bassartikulation, bewusst auch ohne unmittelbare geometrische Nachbarschaft) und H10/H26 (regulärer Kontrollweg). Außerhalb geeigneter lokaler Beziehungen bleibt die bestehende Auswahl gültig. Insbesondere wird H22 an seinem eigenen Anker nicht von einer Morphingbeziehung verdeckt. Das erweitert nicht das ganze Barry-Feld oder andere Stile um neue Familien.

Die Farbstimmenbeschreibung verwendet jetzt `coloration: explicit_with_unrest`. Bei ruhiger UNRUHE bleibt die abgenommene explizite Linie Moll-Maj7 → Moll7 → Moll6 erhalten. Sobald die vorhandene native Färbungsregel eine Familienfarbe erweitert oder die vorhandene Extremfunktion aktiv wird, gilt wieder die Färbungsstrategie der Quelle. Hier sind dies flexible Barry-Quellen: die bestehende Erweiterung Moll-Maj7 → Moll-Maj9 ab Z=75 und die vorhandenen kurzen dissonanten Akzente ab Z=80 bleiben verfügbar. Es wird kein neuer Schwellenwert und kein neues Dissonanzmaterial eingeführt. Eine tatsächlich geschützte Quelle erhält dadurch keine pauschale Fremdtonerlaubnis. Ein Wechsel der wirksamen Färbungsstrategie invalidiert den vorhandenen harmonischen Plan wie ein anderer harmonischer Kontextwechsel.

Diese zusätzliche Datenangabe verhindert, dass die zur Farbstimmenführung notwendige explizite Zwischeninterpretation bei hoher UNRUHE erneut zur globalen musikalischen Sperre wird. Sie steuert die Ausgestaltung, nicht den räumlichen Zugang. M1 ist weiterhin separat bytegleich abgeschlossen; die beabsichtigten M2-Abweichungen betreffen räumliche Erreichbarkeit bei anderen Z-Werten und die dort wieder verfügbare native Unruhegestaltung.

Es bleiben ein Performer, eine harmonische Projektion, die bestehende 960-PPQ-Zeitbasis und dieselben physischen Notenbesitzer. Kein zweiter Klangstrom, zusätzlicher Übergangstimer, neues Haltefenster oder GUI-/Hostparameter. Manuelle Bassmuster und Follow-AUS behalten Vorrang; Hold und gespeicherte Interpretationen verwenden weiterhin ihre vorhandenen Regeln. Die Quellen, Anker, V9-Präferenzen und übrigen Stilprofile werden nicht geändert.

## Konkrete tatsächlich ausgeführte Musik

D, 4/4, 100 BPM, AUTO, nächster Schlag, Seed 23, UNRUHE 0:

- **Farbstimme, XY 8/3 → 24/10:** LF beginnt mit MIDI 50/57/65/73 = D/A/F/C♯. D/A/F bleiben über beide Farbwechsel ohne Note-off oder Neuanschlag liegen. C♯73 wird bei Viertelnote 22 durch C72 ersetzt, bei Viertelnote 51 folgt H71. Dies sind gemessene Zeiten dieses diskret abgetasteten langsamen Wegs, keine neue feste Phrasenformel. Physische Bindung und geführte Farbe werden gezielt geprüft.
- **Bass, XY 24/10 → 35/45:** von gehalten zu Taktpuls, anschließend Halbnotenfigur mit vorhandener Sechzehntel-Atempause. Der neue Puls erhält seine Eintrittsartikulation am gültigen Wechseltermin und läuft danach in der bestehenden metrischen Phase. Für Sprünge bei q8,375 ist der Eintritt bei WECHSEL nächster Schlag bei q9 geprüft, auch bei Z=0. Er wird nicht bis zur nächsten Takt-/Zellgrenze aufgeschoben.
- **Hohe UNRUHE:** tatsächlich gemessene kurze KF-Dissonanzgruppen bei Z=100 umfassen etwa MIDI 93/94/106 bei q1,5 und 86/87/99 bei q4,5. Es handelt sich um die vorhandenen kurzen Halbtonakzente, nicht um eine zusätzliche melodische Stimme. Sie sind unabhängig von der langsamen XY-Annäherung verfügbar.

Identische Zeitabläufe ohne Eingriff dienen als kausale Gegenprobe. Erster tatsächlich geänderter LF-/LB-Ereigniszeitpunkt: Farbstimmenweg q22/q32, Bassweg q32/q23, untere Diagonale q39/q32, horizontale Ecke q29/q54, vertikale Ecke q19/q19. Dass einige Rollen erst später oder gar nicht reagieren, wird nicht als früher Erfolg behauptet. Insbesondere gibt es nur die freigegebenen diskreten musikalischen Zwischenzustände, keine kontinuierliche neue Tonfolge für jedes Pixel.

## Prüfungen und Vergleich mit der Hörreferenz

- M1: 22 archivierte und 182 zusätzliche vollständige Ereignis-/CC-Vergleiche exakt gleich zu unabhängig aus Git kompiliertem `3c1ced0` (separater Bericht).
- M2: **159 vollständige Vergleichspaare**. Alle **72 freigegebenen Wege** über zwölf Tonarten und unterschiedliche Raster/Swing bleiben exakt gleich zur Hörreferenz. Alle **35 Kontrollen der sieben anderen Stile** sowie **vier reguläre Barry-Wege** bleiben exakt gleich. Zusätzlich sind neun der 48 gezielt geänderten räumlichen/Z-Fälle ohnehin unverändert; **39 Unterschiede sind beabsichtigte M2-Ergebnisse**, keine unbemerkten Referenzabweichungen.
- **126 weitere exakte Partitionsvergleiche** mit CC, Blöcken 64/128/256/512/1024/4096, Z=0/60/100 sowie Umkehr-, Eck- und Außenwegen. Keine neue Allokation im Generatorprozess; physische Kanal-/Tonledger schließen vollständig.
- `MusicalMorphUnrestTests`: beide Familien bei Z=0/30/60/80/100 in allen zwölf Tonarten, vollständige XY-Karte, native Akkorderweiterung und tatsächliche kurze Halbtonpaare, physische Gemeinsamtöne, Umkehr/Sprünge, Transport, manuelle Basswahl und beide Follow-Zustände. Identische Eingaben werden auch nach Stop/Seek/Loop unter unterschiedlichen Blockgrößen verglichen. Der Test-Stop wurde dafür auf dieselbe exakte Zeit vor dem Folgeblock gelegt, statt je nach Blockgröße nach unterschiedlichen Teilblöcken anzuhalten.
- **31 Datenprüfungen** einschließlich ungültiger Färbungs-/Familienverträge. Keine Datenvalidierung oder Dateioperation im Audiothread.
- Tatsächlicher Plugin-Prozessor: **24 Fahrt-/Live-/MIDI-Exportfälle**, beide Familien bei Z=0/30/100, Swing 0/60, optionale Hauptmelodie, CC-Ausgabe an, Allokations-/Notenbesitzprüfung sowie gehaltenen Zwischenklang speichern/laden. Exportvergleich liest echte Dateiereignisse mit `readFrom(..., false)`: JUCEs optionale Paarergänzung erzeugt nach Umordnung gleichzeitiger Nulltick-Paare sonst zusätzliche, nicht in der Datei enthaltene Note-offs. Die ursprüngliche Rohdatei und der Live-Strom enthielten diese Zusatzereignisse nicht. Keine Runtime-Reparatur dafür vorgenommen.

Maschinenlesbare Messwerte, einzelne Rollenereignisse und kausale Gegenproben: [REFERENCE_COMPARISON.json](morph-m1-m2/m2/REFERENCE_COMPARISON.json). [18 A/B-MIDI-Dateien](morph-m1-m2/m2/MIDI_AB.zip), [Rohereignisse](morph-m1-m2/m2/RAW.zip), [Feldkarte](morph-m1-m2/m2/FIELD_MAP.zip). Vollständiger SMF-Rücklesevergleich und physische Notenbilanz der Hördateien geprüft. A ist immer die unveränderte Referenz, kein ausgeschalteter Ersatzpfad im neuen Code.

Die gezielten lokalen und gemeinsamen Windows-Ergebnisse werden neben den Messdaten archiviert. Kein vollständiger zusätzlicher Linux-/Sanitizer-Zyklus. Der gemeinsame Windows-DEV-Workflow prüft 50 gezielte Gruppen, neun echte LIVE-Verbindungsgruppen, pluginval Strictness 8 und Paketprüfung. Erst ein vollständig grüner Lauf gilt als gelieferter Testbuild.

## Hörtest in Studio One

1. John Barry, AUTO für Fläche/Bass/AR, Follow EIN, HARMONIE HALTEN AUS, DICHTE 100, WECHSEL nächster Schlag. Zunächst 4/4, D, 100 BPM, unbegrenzter Betrieb ohne Aufbau/Fahrt. Hauptmelodie und GS zum ersten Abgleich optional ausschalten; anschließend einschalten.
2. **UNRUHE auf 0 lassen.** XY 8/3 → 16/6,5 → 24/10 langsam bewegen, dann umkehren. Die gemeinsame Mollbasis soll liegen bleiben, die obere Farbe sich nachvollziehbar verändern.
3. Von **24/10 über etwa 30/28 nach 35/45** fahren. Zunächst gehaltenen Bass, dann Taktpuls und die bewegtere Halbnotenfigur hören. Rückwärts und mit direktem Sprung prüfen. Kein Z-Anheben erforderlich.
4. **0/0 → 10/10 → 15/15 → 20/20** sowie X0→35 bei Y0 und Y0→35 bei X0 erkunden. Bis zum ersten Farbschritt bleiben die drei zulässigen Farbzustände naturgemäß gleich. An einigen Punkten übernimmt reguläres Material, etwa nahe 20/20 und auf der vertikalen Linie bei 0/20; dies sind keine neu hinzugefügten Beziehungen. H22 bei 32/12 bleibt regulär erreichbar. Bei 0/0 und 5/5 liegt derselbe erste Farbzustand vor; kein Versprechen einer neuen Harmonie bei jeder kleinsten Bewegung.
5. Dieselben Hauptwege bei Z30/60 und anschließend Z80–100 hören. Obere UNRUHE soll ihre eigene Spannung erzeugen, ohne den XY-Zugang zu verlieren. Die bereits akzeptierten Wege mit Z um 18–30 dienen als unveränderte Gegenprobe.
6. Direkte A/B-MIDI-Dateien mit identischer DAW-Instrumentierung und denselben CC-Mappings hören. Das Plugin weiter mit manuell gewählten Mustern, eingeschränkten Registern sowie Stop/Fortsetzen und Projektanfang erproben.

## Verbleibende Grenzen und Entwicklungsstopp

Noch kein flächendeckendes Morphing und keine automatische Freigabe beliebiger Akkordpaare. Nur die beiden abgenommenen Familien in Barry/4/4; andere Taktarten, CUSTOM/JAM und andere Profile verwenden weiterhin die bisherigen Performer. Nicht jeder Feldweg durchläuft beide vollständigen Familien. Das Nichtvorliegen einer Zusatzbeziehung sperrt keinen normalen Materialwechsel. Hohe UNRUHE darf weiterhin bewusst rauer artikulieren; vollständige Pausenfreiheit ist kein Qualitätsziel. Kalter Seek kann unbekannte Aufführungsvorgeschichte nicht rekonstruieren.

Die ursprünglichen musikalischen Referenzwege sind technisch unverändert. Ob die beabsichtigte Erweiterung bei Z=0 und ihre Kombination mit hohen Z-Werten dieselbe organische Spielbarkeit erreicht, entscheidet die praktische Hörabnahme. Keine abschließende neue Qualitätsbehauptung aus Notenzahlen. Nach dem gemeinsamen geprüften DEV-Paket Entwicklungsstopp; M3 wird nicht begonnen. Offizielles Release 4.0 unverändert, kein Tag.

## Gemeinsame Windows-Validierung – nachvollziehbarer Erstbefund

Der erste Lauf `47551148803` zu `48ce50b` besteht 49/50 CTest-Gruppen, alle neun LIVE-Gruppen, pluginval Strictness 8 und Paketprüfung. Das abschließende Gate bleibt korrekt ROT: `ProcessorMusicalOpening` verwendet ebenfalls JUCEs ergänzende Standard-Paarbildung. Lokal reproduziert: tatsächlicher Live-Strom **964 Ereignisse**, originale SMF-Datei **964 Ereignisse**, nach synthetischer Leserergänzung **967 Ereignisse**. Die Originaldatei hat 243 Note-ons und 243 passende Note-offs, ohne offene oder doppelte physische Noten.

Wie bereits im neuen Morphing-Prozessortest wird ausschließlich diese Vergleichsprüfung auf `readFrom(stream, false)` umgestellt. Die tatsächlichen Dateiereignisse werden weiterhin vollständig nach Ton, Kanal, Velocity/CC-Wert und Tickzeit mit Live verglichen; dessen physischer Ledger bleibt verpflichtend. Keine Ereignisse in der Engine oder im Export entfernt, keine musikalische Sicherheitsprüfung gelockert. Die 48 betroffenen tatsächlichen Pluginfälle über alle acht Stile, drei Intensitäten und beide Swingwerte bestehen danach lokal. Belege einschließlich unveränderter originaler MIDI-Datei unter [windows-first-attempt](morph-m1-m2/windows-first-attempt/).

Die vorläufige Statusmeldung anhand des als erfolgreich markierten GitHub-Schritts war zu früh: Bei `continue-on-error` ist dessen Conclusion allein kein Nachweis. Maßgeblich sind XML-Fehlerzahl und abschließendes Workflow-Gate. Ein neuer gemeinsamer grüner Windows-Lauf wird vor Auslieferung verlangt. Produktquellen und musikalische Daten bleiben dabei identisch zum abgeschlossenen M2-Commit `48ce50b`.

## Abschluss – geprüfter gemeinsamer Windows-DEV-Testbuild

**Build `1930d5d`**, [Windows-Lauf 47553784732](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47553784732), vollständig erfolgreich. Die heruntergeladenen Originalprotokolle sind unabhängig geprüft und unter [morph-m1-m2/windows](morph-m1-m2/windows/) archiviert:

- **50/50 CTest-Gruppen**, null Fehler und null ausgelassene Tests. Enthalten sind die neue Daten-/UNRUHE-Prüfung sowie tatsächliche Plugin-MIDI-/CC-/Export-, Rollen-, Transport-, GUI- und CUSTOM-Gegenproben.
- **Neun echte bidirektionale LIVE-Prüfgruppen** mit zwei Plugininstanzen erfolgreich.
- **pluginval Strictness 8: SUCCESS** einschließlich Parameter-, Zustands-, Editor-/Verarbeitungs- und Fuzz-Prüfungen.
- **Sieben Paketprüfer-Tests**, anschließend Prüfung des tatsächlichen Installations-ZIPs. Das erneut heruntergeladene ZIP stimmt mit der veröffentlichten SHA256 überein; CRC, Bundle-Aufbau, AMD64-Binärdatei und Version 4.0 unabhängig geprüft.
- Quell- und Datenbaum des Builds entsprechen exakt dem abgeschlossenen M2-Stand `48ce50b`. Der Nachfolger ändert nur Testleser und Dokumentation; keine musikalische Nachkorrektur. Vergleichsrenderings müssen dafür nicht erneut erzeugt werden.

[**Windows-x64-VST3-DEV-ZIP herunterladen**](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47553784732/artifacts/15947421785)

Paket: `Stromscore-v4.0-DEV-1930d5d-Windows-VST3.zip`  
SHA256: `93874fedce195ef2259837c52f7d507b11e9e2007fe9db40bd226ac315160246`

Installation: Studio One schließen. Das Artefakt enthält das Installations-ZIP und die Prüfsumme. Installations-ZIP entpacken und das **vollständige** `Stromscore.vst3`-Bundle nach `C:\Program Files\Common Files\VST3\` kopieren, vorhandenen DEV-Build ersetzen. Gleiche Plugin-ID; kein paralleles neues Instrument. Anschließend Studio One starten, gegebenenfalls Plugins neu einlesen. Die archivierte Hörreferenz bleibt separat erhalten und kann wieder installiert werden.

M1 `9aaa58a` und M2 `48ce50b` bleiben getrennte Implementierungscommits; Testleserfix `1930d5d`. Kein offizielles Release, kein Tag. **Entwicklungsstopp zur praktischen Hörabnahme**, keine Fortsetzung mit M3.
