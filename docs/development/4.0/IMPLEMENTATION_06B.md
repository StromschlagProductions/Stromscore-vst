# Auftrag 06B – automatische Materialwahl und Harmonie halten

Stand: 1. Dezember 2026. Basis: abgeschlossener Auftrag 06A (`1fd0330`); Implementierungscommits `d1808d3`, `ccbc78b`, `a176a34`. Ausschließlich `develop/stromscore-4.0`, Version **4.0 DEV**.

## Ergebnis

Die normale Bedienung benötigt keine nummerierte Variation, keinen Abwechslungswert und keinen Automatik-/Expertenmodus mehr. Die Engine verwendet tatsächliche Stimmung, Stil, harmonisches Material, musikalische Position und den bereits vorhandenen gehörten Verlauf. ALTERNATIVE und ZURÜCK bleiben freiwillige Eingriffe. Das gesamte bestehende Vokabular und seine Profilgewichte bleiben erhalten; keine neuen Vorlagen, Aktivitätsquoten oder zusätzlichen kreativen Regler.

Der neue Schalter **HARMONIE HALTEN** hält die tatsächlich gewählte Folge samt automatisch gewählter Akkordfarben fest. Die harmonische Zeit läuft weiter. XYZ steuert weiterhin die musikalisch zulässige Ausgestaltung. Die praktische musikalische Abnahme dieses veränderten Auswahlverhaltens steht aus.

## Welche Abhängigkeiten abgelöst wurden

| Bisherige Steuerstelle | Neue normale Entscheidung | Wesentliche Codeverweise |
|---|---|---|
| Abwechslung: harmonischer Kandidatenraum | Lokaler Eignungsraum aus tatsächlichen XYZ-Ankern, Abstand benachbarter Anker und Mehrdeutigkeit der aktuellen Position; vorhandene Distanzfunktion, Profilgewichte und Nutzungsgeschichte bleiben | `ScoreEngine.h`: `keepRatio`, `candidates`, `pickWendung` |
| Variation: Szeneneinstieg und Cache | Kontext der tatsächlich verfügbaren Rollen, Stimmung und Stil; kein Variationswert im normalen Cache-Schlüssel | `entryMode`, `autoEntry` |
| Variation: lokale rhythmische Ausführung, Velocity-Jitter, eigene Akkordlage und Bassentscheidungen | Zweckgetrennte deterministische Schlüssel aus tatsächlichem harmonischem Inhalt, Seed und musikalischer Position | `musicalChoice`, `hashInt`, `jitter`, `prepareVoicingPlan` |
| Variation: melodische Zielwahl und freie Pop-Hooks | Derselbe reale musikalische Kontext mit getrennten Entscheidungsschlüsseln; gespeicherte Originalmotive werden nicht neu ausgewürfelt | `counterTarget`, `leadHook`, `motifFor` |
| Variation: Pop-Besetzungszyklen | Kontextbezogene Phase des vorhandenen Besetzungsverfahrens | `padDisposition` |
| Variation: Schichtphasen und Echooperationen | Tatsächliche Quelle, Ursprung und Ereignisposition; bestehende vollständige Figuren und ihre Lebensdauer bleiben | `LayerAdapter.h`, `SequenceAdapter.h` |
| Globale DURCHGÄNGE-Freigabe | Konkrete harmonische Eignung und tatsächliches Zeitfenster statt dauerhafter EIN-/AUS-Stellung | `allowsPassingHarmony`, `passingInSpan`, `locate`, Bass-/Begleitverbraucher |

Dies ist keine automatisch rotierende Variationsnummer und kein fest programmierter Ersatzwert für Abwechslung. Interne Referenztests können den bisherigen Diagnosepfad weiterhin ausdrücklich benutzen. Er hat keinen GUI-, Host- oder gespeicherten Modusschalter. Die tatsächliche Plugin-Verarbeitung verwendet die automatische Materialentwicklung.

Die verbleibende Diagnosebezeichnung `Settings::variation` bezeichnet ausschließlich Referenzeingaben. Ein isolierter Vorschlagsindex der Alternative-Suche ist keine globale Kompositionsvariation: Er wird nicht als solche in die laufende Engine übernommen.

## Harmonie halten: musikalischer und technischer Vertrag

`HarmonyLock.h` beschreibt harmonisches Material, keine MIDI-Schleife: stabile Quellen-ID, Stil, Akkorde, Grundtöne, Basstonvorgaben, Dauern und tatsächlich eingefrorene Färbung. `lockedProjection` verwendet weiterhin denselben Generator, dieselbe harmonische Zeitleiste und dieselbe Notenverwaltung. Die ursprüngliche Quellen-ID erhält die Zuordnung zu komponierten Komponenten und Oberstimmenbindungen.

- Beim Einschalten wird die tatsächlich gehörte Folge mit ihrer bisherigen Färbung gebunden. Ohne vorherige Wiedergabe wird die erste gültige Folge gebunden.
- Keine neue Wendung, Ruhemodus-Ersetzung oder zusätzliche Durchgangsharmonie ersetzt die gebundene Folge. Rollen dürfen aufgrund ihrer Eignung und Benutzervorgaben pausieren.
- Rhythmus, Bassspielweise, Textur, Intensität und Unruhe bleiben veränderbar. Figuren müssen weiterhin zur gebundenen Harmonik und zu den Instrumentenfähigkeiten passen.
- Ein Tonartwechsel transponiert eine gebundene **Katalogfolge**. Gehaltene physische Noten werden über den bestehenden warmen Chase sicher freigegeben und passend neu ausgeführt; alte absolute Pedalnoten werden nicht versehentlich übernommen.
- **Eigene Akkordgrundtöne bleiben absolut**, entsprechend der bestehenden Benutzerfunktion. Die gespeicherte eigene Folge wird deshalb absolut gehalten und nur für den gemeinsamen harmonischen Verbraucher relativ projiziert. Ein Tonartwechsel transponiert diese Benutzervorgabe nicht.
- Ein Stilwechsel bindet die erste gültige Folge des neuen Stils. Eine explizite Bearbeitung eigener Akkorde bindet das neue Material. Keine versteckte Bindung an einen fremden Stil.
- Entsperren beendet die Materialbindung; die normale Harmonieentwicklung übernimmt an ihren vorhandenen musikalischen Grenzen, ohne die Szene zurückzuspulen.
- Projektzustand speichert das tatsächliche Material. Ungültige gespeicherte Lock-Daten werden abgelehnt; ein vorhandener ungültiger Lock-Eintrag deaktiviert die Bindung statt stillschweigend anderes Material festzuhalten.
- ALTERNATIVE sucht bei gebundener Katalogharmonie nur deren zulässige andere Ausgestaltung. ZURÜCK verlangt weiterhin passende Quellen und Harmonik; eine unpassende frühere Idee wird abgelehnt. Kein Zurückspulen von Motivcursor oder Transport.

Mailboxen übertragen feste Wertdaten zwischen Audioverarbeitung, GUI und Zustandsverwaltung. Keine neuen Dateioperationen, Audio-Thread-Sperren oder dynamischen Audio-Allokationen. Der Lock-Zustand bleibt instanzbezogen. Export nutzt das aktuelle gebundene Material und beginnt wie bisher eine neue Szene; er ist kein Mitschnitt vergangener Bedienung.

## Bedienungsbereinigung

Vollständig aus GUI **und Host-Parameterliste** entfernt: ABWECHSLUNG, nummerierte VARIATION, Experten-Variationsmenü, AUTO/EXPERT und DURCHGÄNGE. Alte Parameter und der alte Modus werden nicht erneut gespeichert. Kein verstecktes Ersatzmenü.

SPIELART zeigt weiterhin Suche, geplante Übernahme, Erfolg und Ablehnung im laufenden GUI-Timer. HARMONIE HALTEN nutzt die bisherige Durchgänge-Position. TAKT, SWING und das **208×208** große XYZ-Feld bleiben erhalten. Die ehemalige Abwechslungsfläche bleibt für spätere PRÄSENZ frei; PRÄSENZ ist nicht implementiert. Beide Themes wurden anhand tatsächlicher Editor-Aufnahmen geprüft. Das weiterhin vorhandene „…“ neben EIGENE FOLGE ist deren vorhandener Akkordeditor, kein Variationsmenü.

## Musikalische Vergleiche

[Materialvergleich](auftrag06B/MATERIAL_COMPARISON.md): 48 echte Produktionsrenderings, acht Stile × statisch/langsam/schnell × A/B, jeweils 32 Takte. Tatsächliche MIDI-Note-ons, Harmoniephasen, beitragende Quellen, konkrete Noten und ausgeglichene Notenbilanz. [32 MIDI-Hördateien](auftrag06B/validation/material/MATERIAL_AB_MIDI.zip).

[Durchgangsvergleich](auftrag06B/PASSING_COMPARISON.md): 42 Produktionsrenderings über jeweils 16 Takte, alte AUS-/EIN-Stellung gegen kontextuelle Automatik. Farbakkorde werden nicht mehr pauschal durch Dominanten ersetzt. Funktional angelegte Übergänge bleiben möglich. Vorher global unterdrückte Pop-Bass-/Begleitverfahren werden nur im tatsächlich kollidierenden Zeitfenster ausgeschlossen. Die beiden bisherigen Zustände werden nicht pauschal als musikalisch gut oder schlecht bezeichnet.

Die neue Ausgabe ist bewusst nicht bytegleich zu 06A. Höhere Notenzahlen sind kein Erfolgsziel; die Zahlen steigen oder sinken je nach Stil und Kontext. Bibliotheken, Stilgewichte und Instrumentengrenzen wurden nicht geändert. Die Beispiele erlauben einen Hörvergleich, keine automatisierte musikalische Qualitätsaussage.

## Gezielte lokale Prüfung

Fünf CTest-Gruppen auf dem finalen Quellstand bestanden, [Log und JUnit](auftrag06B/validation/targeted-final.log):

1. `AutonomousSelection`: alle **407** stilbezogenen Katalogeinträge an ihren eigenen XYZ-Ankern zugänglich; tatsächliches MIDI aller acht Stile unabhängig von sämtlichen drei alten Eingaben, zugleich 128/1024 Samples identisch.
2. `HarmonyLock`: acht Stile × zwölf Tonarten × 24 Takte; vollständiger harmonischer Inhaltsnachweis unter XYZ-Bewegung, gespeicherte Farben/Grundtöne/Dauern, Wiederherstellung und Entsperren, ausgeglichene Notenbilanz und keine Callback-C++-Allokationen. Zusätzliche bytegleiche 128/1024-Vergleiche mit Seek/Loop/Stop aller acht Stile sowie manuellen Mustern; Tonart-/Stil-/Custom-Wechsel.
3. `ProcessorHarmonyLock`: tatsächlicher Plugin-Prozessor aller acht Stile, XYZ-Fahrten, ALT/BACK bei gebundener Harmonie, Projektzustand, voneinander unabhängige Instanzen, Live-/Export-Gleichheit einschließlich Note-ons, Note-offs und CCs, sichere Notenbilanz. C-/C++-Heapwächter um die geprüften Callbacks.
4. `ProcessorAlternatives`: bestehende Alternative-/Rückkehr-/Zustands- und Exportregression.
5. `ProcessorAlternativesGui`: tatsächliche Editor-Bedienung und laufende Statusaktualisierung in beiden Themes; entfernte Host-Parameter, Lock-Anbindung und unveränderte XYZ-Geometrie.

Die fokussierte Prüfung dauerte insgesamt rund 21,5 Sekunden, zusätzlich zu den begrenzten musikalischen Vergleichsrenderings. Es wurde ausschließlich das erforderliche lokale Testprogramm kompiliert. **Keine neuen vollständigen CI-, Sanitizer-, Windows- oder Paketzyklen** gemäß [geändertem Entwicklungsrhythmus](DEVELOPMENT_RHYTHM.md). Der vorhandene 06A-Windows-Build enthält 06B nicht.

## Verbleibende Grenzen

- Kein Vokabular entfernt; alle Anker zugänglich. Die tatsächliche vollständige Aufführung jeder einzelnen Vorlage in allen Instrumentierungen, Anfangskontexten und Kombinationen ist nicht exhaustiv nachgewiesen. Die Produktionsvergleiche sind bewusst begrenzt und unterscheiden geplantes von tatsächlich ausgegebenem Material.
- Originalmotive bleiben bewusst unveränderliche Gedanken der jeweiligen Szene. Keine neue automatische Motivablösung oder umfassende Formgrammatik allein für höhere Materialstatistiken.
- Die kontextuelle Durchgangsregel ist konservativ, keine vollständige musikalische Funktionsanalyse.
- ALTERNATIVE kann mangels passender hörbarer anderer Ausgestaltung entfallen. BACK besitzt keinen unbegrenzten oder projektübergreifenden Verlauf.
- Bekannte Grenzen kalter Seek-Vorgeschichte und kleiner Audio-Blockbudgets bleiben. Keine harte 64-/128-Sample-Echtzeitgarantie neu behauptet.
- Ausführliche plattformübergreifende Qualifikation und Windows-Hörtestpaket werden am nächsten ausdrücklich beauftragten Meilenstein gebündelt. Die musikalische Hörabnahme dieses Schrittes steht aus.

Keine Folgefunktionen implementiert: PRÄSENZ, Expression, Merken, Custom Builder und Remote bleiben im Masterplan. Kein Release, kein Tag. Nach Sicherung dieses Auftrags keine weiteren Entwicklungsschritte begonnen.
