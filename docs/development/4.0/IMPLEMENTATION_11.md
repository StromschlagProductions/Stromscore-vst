# Auftrag 11 – Ausdrucksgestaltung und Custom-Bedienung

Stand: 2. Dezember 2026. Version **4.0 DEV**, Branch `develop/stromscore-4.0`.
Referenz: musikalisch geprüfter Stand `74e7db5`; Forschung separat `5fbb591`;
Umsetzung `498ca4d`/`be024c1`, finale Tests `0f1f580`, Windows-Build **f981bfa**.
Gezielte lokale und gemeinsame Windows-Abnahme sind abgeschlossen.
Kein Release und kein Tag.

## Musikalischer Ausdruck

Die bisher eng begrenzten Zielwerte und der kleine Standardbogen wurden ersetzt.
`Source/MusicalExpression.h` trennt ursprüngliche musikalische Energie, die
Entwicklung des tatsächlich geplanten Gedankens und die Artikulationsbehandlung.
Die bestehende Dichte verändert diese Energie nicht. Sechs begrenzte Gesten sind
möglich: stabil, Crescendo, Diminuendo, Anschwellen/Rücknahme, betonter
Einsatz/Entspannung und mehrteilige Entwicklung. Auswahl aus vorhandener Kontur,
Phrasendauer, Rolle und tatsächlicher Artikulation; kein zusätzlicher Zufall,
keine universell laufende Modulationswelle und keine Pflicht zur Vollaussteuerung.

Die Kurven bestehen aus festen musikalischen Stützpunkten auf 64-Bit-960-PPQ-
Zeitpositionen. Monoton begrenzte Hermite-Interpolation verhindert Überschwingen;
der Kanalzustand begrenzt abrupte Zielwechsel. Dynamik und Ausdruck erhalten
verschiedene Verläufe. Lange Bassnoten und Pedale bleiben stabiler; kurze
Artikulationen erhalten keinen zusätzlichen Anschwellbogen je Anschlag.
Die bestehende Velocity sämtlicher Noten bleibt unverändert.

`ScoreEngine.h` verwendet tatsächliche Motiv-, Linien- und Sequencerfenster,
beziehungsweise die vorhandene harmonische Phrasenreferenz für die lange Fläche.
Eine verbundene Verlängerung setzt am aktuellen Kurvenpunkt fort. Weitere Noten
desselben geplanten Gedankens starten dessen Bogen nicht erneut. Bei neuer,
gebundener Phrase wird der bisherige Wert übernommen. Für nicht vorab vollständig
bekannte Linien bleibt nur das jeweils bekannte Notenfenster verfügbar; die
Ausdruckslogik erfindet dafür keine neue Melodieplanung.

CC-Ziele werden zusätzlich am tatsächlich zugelassenen Noteneinsatz vorbereitet.
Die finale Ausgabe ordnet Controller am gleichen Sample vor Note-ons, nachdem
sämtliche musikalischen Verbraucher einschließlich Pop-Motivaufnahme fertig sind.
Die relative Notenreihenfolge bleibt erhalten. Der normale Interpolationspuls
beträgt 60 PPQ-Ticks; er plant keine musikalischen Einsätze. Geteilte Kanäle,
frei zuweisbare Controller, CC-Bereiche, Szenenblenden und der einmalige eigene
Controller-Reset auf 127 beim Abschalten werden weiterverwendet.

## Forschung und eigener Modellanteil

Die bereits abgeschlossene [Forschung](auftrag11/CC_EXPRESSION_RESEARCH.md) wurde
nicht erneut ausgeführt: zehn tatsächlich verfügbare MIDI-Dateien, 226
Spur/Kanal-Ziele, 215.672 CC1- und 62.824 CC11-Ereignisse. Fehlende CC11-Daten
bleiben unbekannt. Die Referenzen zeigen breite, aber unterschiedliche
Grunddynamik, bewegte oder weitgehend stabile Expression, Legato-Kontinuität
und keine universelle Beziehung beziehungsweise Verzögerung von CC1 zu CC11.
Die gemessenen Referenzkurven stehen separat im [PDF](auftrag11/research/REFERENCE_CC_CURVES.pdf).

Die normierten Energiekoeffizienten, Stützpunktwerte und Geschwindigkeitsgrenzen
der Umsetzung sind **eigene musikalische Modellannahmen**, keine gemessenen
universellen Konstanten und keine Transkription fremder Aufführungen. Anders als
beim bisherigen engen oberen Werteband nutzt das Modell den konfigurierten
Bereich abhängig von Energie und Phrase. Es erzwingt weder beide Extremwerte
noch eine bestimmte Anzahl von CC-Ereignissen. Die akustische Wirkung ist wegen
der externen Instrumenten, Dynamikschichten und CC-Kurven erst im Hörtest zu bewerten.

## Tatsächliche zeitliche A/B-Verläufe

[Vollständige Kurven mit Noten-Gates](auftrag11/validation/EXPRESSION11_FULL_CURVES.pdf),
19 Rollenkontexte; [konkrete zeitliche Wertfolgen](auftrag11/validation/TIMELINE_EXAMPLES.md)
und [acht zusammenhängende MIDI-A/B-Paare](auftrag11/validation/EXPRESSION11_MIDI_AB.zip).
Rohdaten, einzelne SVG-Kurven, Start-/Endwerte und Notenfenster stehen unter
`auftrag11/validation/`. Beide Fassungen jeder Studie besitzen identische Noten,
Velocity, Dauern und Ausgänge; nur die automatische CC-Gestaltung unterscheidet sich.
100 BPM, C, 4/4, Swing 60 %, CC1/CC11-Bereiche jeweils 60–127.

Beispiele der tatsächlichen Ausgabe, keine normierten Zielwerte:

| Kontext | CC1 vorher → nachher | CC11 vorher → nachher | Zeitlicher Befund |
|---|---|---|---|
| Neutral, ruhige gehaltene Fläche | 106–114 → 70–84 | 120–123 → 103–118 | Ruhigere Grundenergie, über gebundene Abschnitte fortgesetzte Entwicklung; Rücknahme am späteren Phrasenende statt wiederholtem Akkord-Fade-in. |
| Neutral, intensive gehaltene Fläche | 113–121 → 107–127 | 120–123 → 111–126 | Kräftiger Aufbau und Rücknahme an tatsächlich wechselnden Gedanken; keine feste periodische Standardwelle. |
| Barry, gehaltene Fläche | 112–119 → 99–118 | 120–123 → 109–124 | Mehrteilige Entwicklung langer Klänge; Bass gleichzeitig wesentlich stabiler. |
| Barry, langer Bass | 114–116 → 107 | 121–123 → 126 | Keine zusätzliche langsame Standardmodulation des Liegetons. |

Die Windows-Prüfung und der praktische Hörtest ersetzen diese MIDI-Messungen
nicht; umgekehrt beweisen Datenkurven allein keine musikalische Qualitätsabnahme.
Bei einem stummen Kanal zeigt eine horizontale CC-Linie lediglich dessen zuletzt
übermittelten Zustand, keinen neu gespielten Klang; die Gate-Zeile macht das sichtbar.

## GUI-Korrekturen

Der Editor zerstörte sein eigenes CC-Callout, sobald das Kanal-Popup als oberstes
modales Fenster erschien. Der Timer prüft nun, ob das Elternfenster überhaupt
noch im Modal-Stack steht (`isCurrentlyModal(false)`), statt nur dessen obersten
Platz. Die vorhandene sichere Eigentümerschaft bleibt erhalten.

Im Custom-Feld schützt ein gedrückter Mauszustand den Dragentwurf vor dem
2-Hz-Dokumentrefresh. Erst Mouse-up übernimmt die tatsächlich gewählte Position.
Der Drop prüft aktives Feld, Originalpunkt und Dokumentrevision; ein zwischenzeitlich
konkurrierender Punktedit wird nicht stillschweigend überschrieben. Andere Punkte,
musikalische Material-ID und die vorhandene Voronoi-Geometrie bleiben erhalten.

Die Merkliste zeigt sechs Zeilen, scrollbar und neueste zuerst. Auswahl, Hinzufügen
und Vergessen beziehen sich auf die stabile Material-ID. ZURÜCK ist oben rechts
vergrößert; SPEICHERN/LADEN liegen getrennt. Punktname ist mehrzeilig, zeigt bei
nicht aktivem Editieren den Anfang; Herkunft und vollständige Namen besitzen
zusätzliche Tooltips. Viertelraster unterstützt die Orientierung im weiterhin
quadratischen Feld. Die vorhandene Custom-Spielansicht besitzt bereits dieses
Orientierungsraster. Beschriftungen verwenden UTF-8/Umlaute, beide Themes bleiben
unterstützt. Gespeichertes Dateiformat und LIVE-Feldgeometrie sind unverändert.

## Gezielte Nachweise

- 32/32 tatsächliche Engine-A/B-Renderings über acht Stile und je 32 Takte:
  geordnete Note-ons/offs, Velocity, Kanal und Ausgang exakt wie `74e7db5`.
- Neue vollständige Note-/CC-Ausgabe bei 128 und 512 Samples auf musikalischen
  Ticks gleich. Zwei Fälle besitzen eine unabhängig auch im Referenzstand
  nachgewiesene Rundung von höchstens einem Sample; kein neuer Schedulerumbau.
- 17/17 lokale Funktions-/Regressionstests bestanden: Ausdruck, acht Stile,
  Custom, Dichte, Harmonie halten, Alternative/Zurück inklusive GUI, Zustand,
  Notenbesitz, Bass-Live/Export, CC-Ausgabe/Reset und LIVE.
- Expression-Kerntests: sechs Gesten, verbundene Verlängerung/Phrasenwechsel,
  eigene melodische Bögen, geteilte Kanäle und Bereiche, Szenenende, Transport,
  3/8, 5/8, 7/8, Blockgrößen und keine Heap-Allokationen im geprüften Audiopfad.
- Tatsächlicher OS-Maus-/Dropdown-/Dragtest bestanden: alle16 Kanäle,
  Projektwiederherstellung, zwei Themes/Skalierungen, stabiler Dragentwurf über
  mehr als vier 2-Hz-Timerperioden, exakter Drop und unveränderte andere Punkte.
  Die Bildkontrolle ergab zusätzlich einen UTF-8-Mittelpunkt und Checkbox-Kontrast
  im hellen Theme; diese beiden Darstellungsdetails sind korrigiert und im abschließenden
  erfolgreichen GUI-Lauf ebenfalls geprüft.
- Echter LIVE-Test mit zwei Instanzen: 9/9 Gruppen bestanden, unveränderte
  Schnittstelle, Custom-Geometrie und unabhängige Instanzen.
- Gemeinsamer Windows-Testbuild **f981bfa** vollständig bestanden:29/29 gezielte
  CTest-Gruppen,9/9 echte LIVE-Gruppen, pluginval Strictness8,7/7 Paketprüfer-Tests,
  Paketstruktur/CRC/x64/Version. Nativer GUI-Test95,77 Sekunden; gesamte gezielte
  CTest-Abnahme306,28 Sekunden. [Windows-Ergebnis](auftrag11/validation/WINDOWS_RESULT.json)
  und [vollständiges Originalprotokoll](auftrag11/validation/WINDOWS_LOG.txt).
- Produkt-Source und Daten sind identisch zum gesicherten Stand; spätere Commits
  ergänzen nur Nachweise/Dokumentation. Ein vorheriger Windows-Versuch46962789380
  wurde für die Korrektur des Testtreibers vorzeitig abgebrochen, nicht als Erfolg gewertet.

[Download und kurze Hörtestanleitung](TESTBUILD_11.md). Der zusätzliche lokale
Cloud-Rückdownload ist vom signierten Artefaktspeicher mit „Forbidden“ abgewiesen;
Paketprüfung im Windows-Runner und tatsächlicher Upload sind unabhängig bestätigt.
Die praktische musikalische Abnahme bleibt beim Anwender. Keine weiteren Funktionen
begonnen; Entwicklungsstopp auf diesem Stand.

Keine allgemeine Architekturuntersuchung, kein vollständiger Linux-/Sanitizerzyklus.
Keine Änderung von Notenmaterial, Dichteentscheidungen, Harmonien, Profilvokabular,
Custom-Dateiformat oder Partnerrepository. Verbindlicher Auftrag: [REQUEST.md](auftrag11/REQUEST.md).
