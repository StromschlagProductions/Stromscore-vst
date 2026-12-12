# STROMSCORE 4.2 DEV – Abschluss

## Ausgelieferter Stand

Produkt-/Buildcommit **68df0d9d92c238f553618a7919e4f5b44fbdcc55**, Branch **develop/stromscore-4.2**. Nachfolgende Commits sichern ausschließlich Dokumentation, Prüfbelege und Download. Finaler erfolgreicher Windows-Lauf: [48953008690](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48953008690). Der Audio-/MIDI-Code ist unverändert zum vollständig geprüften Sicherheitsstand e9d236f52 / Windows-Lauf48951052927.

Paket: [Stromscore-v4.2-DEV-68df0d9-Windows-VST3.zip](download/Stromscore-v4.2-DEV-68df0d9-Windows-VST3.zip). SHA-256:

`19d0ced0c7e210bdb1b02b2980062641df8974bbe0fb08d987e37d1a1c7191e5`

Das ZIP enthält unmittelbar den installierbaren Ordner Stromscore.vst3. Keine offizielle Veröffentlichung und kein Tag. main bleibt c2cd175ef01b194a4fe118bc6073aa64fea495aa; v4.1 bleibt e7748438c309e0aacc75784eeb25a28d46cb9f56. Homepage und Gesamtbundle wurden nicht bearbeitet.

## Fertige Funktionen

- Freie, projektgespeicherte Eingabe von 1–4096 Exporttakten. Unveränderlicher Export-Snapshot, Hintergrundberechnung, Fortschritt, Abbruch und Drag & Drop.
- Ausdrücklich aktivierter, begrenzter Mitschnitt der endgültigen MIDI-Ausgabe einschließlich Drum-/Notenbesitz-Zusammenführung, sämtlicher tatsächlich verwendeter Kanäle, später einsetzender Rollen, Velocity und CC.
- Aufnahmebereitschaft im Stillstand, Beginn beim nächsten PLAY beziehungsweise nach Vorbereitung im nächsten laufenden Audioblock. Abschluss durch REC/DAW-STOP; vorhandener Take bleibt bis zum tatsächlichen Neubeginn erhalten.
- Private Anfangsrekonstruktion, nachvollziehbare Zeit über Tempo-/Taktwechsel und Host-Sprünge, sichere Take-Enden und ausdrückliche Kapazitätswarnung. Ausschließlich tatsächlich betätigte MIDI-Haltepedale CC64/66/69 werden innerhalb des Takes sicher beendet.
- Gespeicherten Take ohne erneute Generierung über die MIDI-Ausgänge anhören/stoppen. Keine konkurrierende Generatorausgabe, sichere Abbruchnoten und Rückgabe bekannter Controllerzustände.
- Ausschließlich der freigegebene GUI-Bereich MIDI / REC / Wiedergabe verändert; interne Testklangfunktion im MIDI-/CC-Menü erhalten. Anleitung: [ANLEITUNG.md](ANLEITUNG.md).

## Technische und musikalische Abnahme

**92/92 breite Windows-DEV-Tests** auf b5defb72a bestanden, ohne Fehler, deaktivierte oder übersprungene Tests (782,15 Sekunden). Anschließend wurde ausschließlich der redundante Performance-Bau dieses Vorlaufs abgebrochen, nicht die bereits abgeschlossene Testprüfung. Der vollständige JUnit-Nachweis und das Jobprotokoll sind dauerhaft unter validation/ gesichert; der Gesamtstatus dieses Vorlaufs lautet deshalb korrekt cancelled.

**12/12 unmittelbar betroffene Windows-Tests** auf dem finalen Sicherheitsstand e9d236f52 bestanden (21,85 Sekunden). Damit wurde die nachfolgende reine Mitschnitt-Haltepedalkorrektur gezielt abgesichert. Der finale gesamte Workflow ist **success**, einschließlich tatsächlichem bidirektionalem LIVE-Test mit zwei Plugininstanzen, **pluginval Strictness 8: SUCCESS**, sieben Paketprüfer-Tests, VST3-/Windows-Versionsprüfung und Installations-ZIP-Prüfung.

**157 direkte Windows-Referenzfälle**, jeweils eingefrorener tatsächlicher 4.1-Prozessor, 4.2 ohne REC und 4.2 mit REC: **471 Prozessorrenderings vollständig geordnet MIDI-/CC-bytegleich**. Alle elf Stile und CUSTOM, statisch und bewegt, 44,1/48kHz, 64/128Samples; statische Fälle dreifach wiederholt. Zusätzlich **36 direkte generative Export-A/B-Fälle** mit identischen musikalischen Kanalbytes und Zeitpunkten, darunter negative Bass-/Gegenstimmenoktaven, Registerbegrenzungen, Kanalumleitung, Auto/manuelle Muster, Follow, Mute/Solo. Keine zusätzliche Transposition eingeführt. Bewusst ergänzte Dateiendmarkierungen sind Metadaten, keine veränderten Noten.

Direkter Quellnachweis gegenüber v4.1: **ScoreEngine.h und data vollständig unverändert**. Die Änderungen an Drum-Merge und Prozessor führen nur feste Ausgangsmetadaten für die Anfangsrekonstruktion sowie die expliziten neuen Ein-/Ausgabefunktionen; keine neue musikalische Auswahl oder Planung. Kein historischer Test, Referenzwert oder Toleranzbereich wurde geändert.

Lokal bestanden zusätzlich 61 entsprechende Referenzfälle, 36 Exportpaare, Export bis 4096 Takte samt Projektpersistenz/Abbruch, Buffer-, Session-, tatsächliche Host-, Datei-/Wiedergabe- und GUI-Prüfungen. C-/C++-Heap-Guards im Aufnahme-Produktionspfad; der reine Buffer einschließlich Endreserven und Pedale unter ASan/UBSan. Kein behaupteter neuer vollständiger Linux-/Sanitizer-Zyklus unveränderter Engine-Komponenten.

Tatsächlich gerenderte Oberfläche: dunkel/hell bei 600/960/1200 Pixeln sowie Aufnahmebereitschaft, Aufnahme und fertiger Take. Bilder unter gui/. Vorhandene JUCE-Debug-String-/Shutdown-Assertions der lokalen GUI-Werkzeuge stehen unverändert in den Logs; sie wurden weder als erfolgreiche Windows-Stabilitätsabnahme ausgegeben noch durch Produktänderungen kaschiert.

### Abschließende GUI-Zustandskorrektur

68df0d9d9 korrigiert ausschließlich die Aktualisierung der Taktbeschriftung und Dateigeneration nach einer Projekt-/Presetladung bei bereits geöffnetem Editor. Der gespeicherte Wert war zuvor korrekt übernommen, die Beschriftung jedoch veraltet. Ein alter vorbereiteter Export kann nun nicht einer inzwischen wiederhergestellten anderen Taktzahl zugeordnet werden. Neue Regression mit tatsächlichem XML-Restore8→4096, beide Themes und drei Skalierungen mit4096 tatsächlich gerendert.

Abschließender Windows-Lauf48953008690: **3/3 GUI-Tests**, erneut **pluginval Strictness8: SUCCESS**, Version, Paket und Prüfsumme erfolgreich. Audio-Prozessor, Aufnahme, Takewiedergabe, Exportbackend, LIVE, Engine und Daten gegenüber dem vollständig geprüften e9d236f52 **direkt unverändert**; die vorliegenden MIDI-/CC-, Performance- und Funktionsnachweise wurden deshalb wiederverwendet. Keine erneute allgemeine Engine-Abnahme und keine neuen musikalischen Funktionen. Originale JUnit- und pluginval-Artefakte sowie Joblog sind unter validation/ gesichert. Das vorher ebenfalls geprüfte e9-Paket bleibt als Vorversion erhalten; ausgeliefert wird68df0d9d9.

## Gemessene Echtzeitkosten

Uninstrumentierte Windows-Release-Prozessoraufrufe; je statischem Kontext drei Wiederholungen, 48 Kombinationen aus Stil, Samplerate und Blockgröße. Die folgenden typischen Werte sind Mediane der kontextweisen Wiederholungsmediane, Maxima bleiben ungemittelt. Vollständige Messreihen und Perzentile: validation/Windows-e9d236f-Capture-Checks.zip und validation/windows-performance/.

| Messgröße in µs | 4.1 | 4.2 aus | 4.2 REC |
|---|---:|---:|---:|
| Erster Block, typischer Wert | 542,70 | 534,10 | 559,00 |
| Mittlerer laufender Block, typischer Wert | 5,93 | 5,58 | 5,95 |
| p99, typischer Wert | 15,15 | 16,25 | 15,95 |
| p99,9, typischer Wert | 41,60 | 39,90 | 39,75 |
| Höchster statischer Einzelblock | 1.701,90 | 2.308,50 | 1.648,70 |
| Statische Blockbudgetüberschreitungen insgesamt | 12 | 13 | 12 |

Die laufende typische Mehrzeit mit Aufnahme beträgt hier rund 0,03µs. Die Startwerte sind nicht vollständig kostenfrei: REC liegt im Gesamtmedian etwa 16,3µs über 4.1. Die größte kontextweise mediane Startdifferenz beträgt etwa **327,8µs** bei Herrmann/44,1kHz/64Samples (666,2 → 994,0µs), ebenfalls im Rohdatensatz ausgewiesen. Die unmittelbar zuvor außerhalb des Audiothreads vorbereiteten rund 49,55MiB können Kaltstart-/Speichereffekte beeinflussen; die genaue Ursache dieser Einzelkontextdifferenz wurde nicht isoliert bewiesen. Sie wird nicht durch einen Gesamtmittelwert verborgen.

Vereinzelte Budgetüberschreitungen bestehen bereits in 4.1 und bleiben als Grenze bestehen. Der höchste Einzelwert ohne REC (2.308,5µs) ist ein kalter X-MAS-Start; es gibt keinen hinreichenden Nachweis, ihn ausschließlich dem Betriebssystem zuzuschreiben. Über alle 157 Fälle liegen die höchsten Wallclock-Werte bei 1.754,3 / 2.308,5 / 1.684,7µs. Keine Behauptung vollständiger Ausreißerfreiheit. Windows-GetThreadTimes quantisiert kurze CPU-Zeiten teilweise auf null; deshalb wurden Threadzyklen und Wallclock getrennt ausgewertet. Null ist dort kein Nachweis kostenloser Verarbeitung.

Es wurden keine Puffer geändert, Anfangsnoten ausgelassen oder verschoben. Die vollständige Ereignisgleichheit belegt unveränderte musikalische Einsätze. Die Aufnahme schreibt ausschließlich in vorallokierten Speicher, ohne Locks oder Dateien im Audiopfad. Off gibt es keine Ereigniskopie und keine Hintergrundhistorie; feste letzte Ausgangswerte werden in bestehenden Emit-Pfaden gepflegt.

## Musikalischer Langfall

Morricone, X50/Y65, Unruhe35, D, 100BPM, 4/4, Seed23, unbegrenzte Szene: tatsächlicher **180-Sekunden-Take** bei unveränderter Position und autonomer Entwicklung. Im lokalen tatsächlichen Ausgang 6.701 Kanalereignisse, 1.412 Note-ons, 3.877 Controllerereignisse; 48 Änderungen klingender LF-/LB-Sätze mit acht verschiedenen LF-Tonmengen. Keine bloßen Auswahlstatistiken. Echte Mitschnittdateien aus lokalem und finalem Windows-Prozessor unter listening/, vollständige Referenzzeilen und Ereignisanalyse unter validation/.

## Verbleibende Grenzen

Takes zunächst instanzbezogen im RAM, nicht in der Projektdatei; rechtzeitig herausziehen. 2.097.152 Ereignisse, 65.536 Tempo-/Taktkontexte, 2.096 reservierte Abschlussereignisse; etwa 49,55MiB je Take. Je nach gleichzeitig gehaltenen alten Takes/Writer/Wiedergabe bis zu vier unterschiedliche Buffer, etwa 198,2MiB, zusätzlich NRT-Dateierzeugung. Kapazitätsende wird ausdrücklich gemeldet.

MIDI-Dateien stellen Zeit nur in Ticks und Tempo in ganzen Mikrosekunden je Viertel dar. Mitschnitt: 30.720PPQ, keine musikalische Rasterquantisierung; interner Take mit Sample-/Sekundenzeit. Keine Audioaufnahme oder Rekonstruktion vergangener Sample-Hüllkurven. Externe Instrumenten-/Pedalzustände außerhalb der bekannten MIDI-Ausgabe sind nicht vollständig rekonstruierbar.

Anhören bei stehendem Transport setzt tatsächliche Host-Audiocallbacks und MIDI-Weitergabe an die Instrumentenspuren voraus. Ausbleibende Verarbeitung wird als wartende Anforderung dargestellt; fehlende nachgeschaltete Host-Weitergabe kann das Plugin selbst nicht erkennen. Keine eigene Audioengine oder vorgetäuschter Instrumentenhost. Studio-One-Klang-/Routingabnahme erfolgt praktisch durch den Anwender.

Keine weiteren Entwicklungsarbeiten begonnen.
