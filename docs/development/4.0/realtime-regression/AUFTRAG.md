# STROMSCORE – Kritische Echtzeit-Performance-Regression

## 1. Entwicklungsstopp für weitere musikalische Erweiterungen

Der Anwender hat den aktuellen DEV-Build `ebc9dac` in Studio One Pro 8 getestet.

Die musikalische Entwicklung und das organische Spielgefühl werden ausdrücklich positiv bewertet.

Allerdings ist eine schwerwiegende, zuvor nicht beobachtete Performance-Regression aufgetreten.

M6.2, weitere Morphing-Erweiterungen und M7 werden bis zur Klärung zurückgestellt.

## 2. Konkrete Anwenderbeobachtungen

- Bisher praktisch keine sichtbare CPU-Auslastung durch STROMSCORE, selbst bei sehr schnellen und intensiven XY-Bewegungen.
- Jetzt sporadische CPU-Spitzen von 90–100 Prozent.
- Studio One identifiziert ausdrücklich STROMSCORE als Verursacher.
- Deutliches Knacken, Knistern, Stocken und Wiedergabeunterbrechungen.
- Mehrfach reproduziert bei Bernard Herrmann.
- Ebenfalls mehrfach beobachtet bei John Williams.
- Besonders auffällig im unteren linken Bereich des XY-Feldes.
- Konkreter beobachteter Bereich bei Herrmann: Färbung ungefähr 17 Prozent, Intensität ungefähr 30–37 Prozent.
- Schnelle Feldbewegungen in anderen Stilprofilen verursachen nach bisheriger Beobachtung keine vergleichbaren Probleme.
- Das Problem scheint daher möglicherweise von bestimmten musikalischen Zuständen oder Übergängen abhängig zu sein, nicht allein von der Bewegungsgeschwindigkeit.

Die Ursache ist noch unbekannt.

## 3. Performance-Regressionsanalyse

Vergleiche insbesondere:

- M3: `67fa5c1`
- M4: `03d62ff`
- M5: `c716dd9`
- M6: `ebc9dac`

Ermittle, ab welchem Entwicklungsstand die außergewöhnlichen Verarbeitungszeitspitzen auftreten.

Beginne mit einem direkten Vergleich von M4, M5 und M6 bei Williams und Herrmann.

Verwende normale öffentliche Plugin-Steuerung und tatsächliche Audioprozessoraufrufe, nicht ausschließlich isolierte Generatorfunktionen.

## 4. Gezielte Reproduktion

Untersuche besonders den unteren linken Feldquadranten bei Williams und Herrmann.

- X ungefähr 0–40 Prozent.
- Y ungefähr 0–45 Prozent.
- Detaillierte Untersuchung rund um X17/Y30–37.
- Langsame Bewegungen.
- Hektische Bewegungen.
- Wiederholte Richtungswechsel.
- Kleine Bewegungen innerhalb einzelner Morphing-Bereiche.
- Wiederholtes Überqueren von Materialgrenzen.
- Statisches Verbleiben an auffälligen Positionen.
- Unterschiedliche musikalische Seeds, Akkordphasen und Figuren.
- UNRUHE 0, 50 und 100.

Anschließend sämtliche anderen Profile und CUSTOM als Kontrollgruppen untersuchen.

## 5. Tatsächliche Echtzeit-Performance messen

Nicht nur durchschnittliche CPU-Auslastung oder gesamte Testlaufzeit erfassen.

Entscheidend sind:

- Maximale Verarbeitungszeit einzelner Audioblöcke.
- 95., 99. und 99,9. Perzentil.
- Anzahl und Ausmaß von Echtzeitbudgetüberschreitungen.
- Häufung außergewöhnlich langsamer Audioblöcke.
- Konkrete musikalische Zustände bei Lastspitzen.
- Aufrufhäufigkeit und Laufzeit beteiligter Funktionen.

Verwende produktionsnahe optimierte Builds.

Insbesondere 44,1 und 48 kHz sowie typische Audiopuffer von 64, 128, 256, 512 und 1024 Samples berücksichtigen.

Bei 48 kHz und 128 Samples stehen für einen vollständigen Audioblock nur ungefähr 2,67 Millisekunden zur Verfügung.

STROMSCORE muss davon weiterhin nur einen sehr kleinen Anteil beanspruchen.

## 6. Mögliche Ursachen untersuchen

Ergebnisoffene Untersuchung insbesondere folgender Bereiche:

- Morphing-Projektion.
- Harmonische Materialauswahl.
- Schicht- und Figurenvalidierung.
- Vollständige Sequenz- und Periodenprüfungen.
- Wiederholte Eignungsprüfungen identischer Quellen.
- Unnötige Neuberechnungen innerhalb eines Audioblocks.
- Wiederholte Materialwechsel an Feldgrenzen.
- Rechenintensive Such- und Kombinationsverfahren.
- Speicherallokationen und Freigaben.
- Synchronisation, Sperren und konkurrierende Threads.
- Unbegrenzte oder außergewöhnlich aufwendige Schleifen.
- CUSTOM-Publikation und gespeicherte Morphing-Vorbereitung.

Keine dieser Ursachen ohne Messnachweis als bestätigt behandeln.

## 7. Verbindliche Anforderungen an die Korrektur

Die musikalisch erfolgreiche Entwicklung darf nicht geopfert werden.

Insbesondere keine:

- Pauschale Reduzierung der Morphing-Beziehungen.
- Zusätzlichen Wartezeiten.
- Verlangsamungen der XY-Reaktion.
- Neuen musikalischen Totzonen.
- Künstlichen Haltesperren.
- Verschlechterungen der musikalischen Übergänge.
- Einschränkungen schneller Live-Steuerung.

Rechenintensive, nicht zeitkritische Vorgänge gegebenenfalls vorberechnen, zwischenspeichern oder aus dem Audiothread verlagern.

Die Echtzeitausführung muss zuverlässig und zeitlich begrenzt bleiben.

## 8. Abschluss und Abnahme

Die tatsächliche Ursache möglichst eindeutig nachweisen und dokumentieren.

Vorher-/Nachher-Performance-Messungen liefern.

Musikalische MIDI-/CC-Referenzvergleiche durchführen, damit die Performance-Korrektur nicht unbemerkt die bisherige musikalische Qualität verändert.

Anschließend einen geprüften Windows-x64-VST3-DEV-Testbuild bereitstellen.

Eine erfolgreiche funktionale Prüfung oder pluginval allein genügt diesmal nicht.

Die praktische Performance in Studio One und die zuverlässige Live-Spielbarkeit sind das entscheidende Abnahmekriterium.

Das offizielle Release 4.0 und sämtliche bisherigen Referenzstände bleiben unverändert.