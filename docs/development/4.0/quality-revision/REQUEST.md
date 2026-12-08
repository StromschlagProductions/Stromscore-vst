# STROMSCORE – Musikalische Qualitätsrevision: Shore P2, X-MAS und Cinematic Americana

## 1. Ausgangspunkt und praktische Anwenderbeurteilung

Der gemeinsame Entwicklungsstand `c53d9ed`, Abschlusscommit `397b6d1`, wurde inzwischen vom Anwender praktisch in Studio One gespielt.

Ergebnis:

- Keine auffälligen Knackser oder Audioaussetzer.
- Keine unmittelbar erkennbaren gravierenden technischen Funktionsfehler.
- Alle drei neuen Stilprofile wirken jedoch musikalisch weniger ausgewogen, weniger organisch und weniger geschlossen als die bisherigen acht Stilprofile.
- Cinematic Americana fällt besonders negativ auf: teilweise chaotischer musikalischer Gesamteindruck, unübersichtliche Entwicklung und merkwürdige Übergänge.
- Auch X-MAS und Howard Shore wirken musikalisch noch nicht ausreichend rund.
- Der Anwender kann die Ursachen nicht eindeutig einzelnen Rollen oder Funktionen zuordnen.

Diese Rückmeldung ist als ernsthafte musikalische Qualitätsbeanstandung zu behandeln.

Die erfolgreiche technische Prüfung und vollständige Materialintegration stellen ausdrücklich noch keine musikalische Abnahme dar.

## 2. Zielsetzung

Führe eine grundlegende vergleichende musikalische und technische Qualitätsanalyse aller drei neuen Stilprofile durch.

Anschließend die tatsächlich ermittelten Ursachen unmittelbar beheben.

Howard Shore P2 ist Bestandteil dieses Entwicklungsauftrags.

Das Ziel ist nicht primär eine größere Materialmenge, sondern eine musikalische Qualität und organische Bespielbarkeit, die mindestens dem Niveau der bisherigen acht Stilprofile entspricht.

Der Anwender soll intuitiv Musik malen können, ohne ständig über musikalische Übergänge, Figuren oder einzelne Rollen nachdenken zu müssen.

## 3. Referenzmaßstab

Die bisherigen musikalisch überzeugenden Stilprofile dienen als Referenz.

Insbesondere:

- John Barry einschließlich des ursprünglich abgenommenen Musical-Morphing-Verhaltens.
- Jerry Goldsmith.
- John Williams.
- Ennio Morricone.
- Dark Synth.
- Weitere bisherige Profile.

Untersuche, wodurch deren musikalische Geschlossenheit entsteht.

Keine bloße statistische Gegenüberstellung von Materialmengen.

Vergleiche insbesondere:

- Harmonische Kontinuität.
- Musikalische Phrasenbildung.
- Stimmführung.
- Bassentwicklung.
- Rhythmische Koordination.
- Motivgedächtnis.
- Eigenständige musikalische Entwicklung.
- Zusammenspiel der Rollen.
- Übergänge bei kleinen und großen XY-Bewegungen.
- Verhalten beim Richtungswechsel.
- Verhältnis zwischen Ruhe und Bewegung.

Die bisherigen acht Profile dürfen nicht verändert oder an das Verhalten der drei neuen Profile angepasst werden.

## 4. Untersuchung gemeinsamer Ursachen

Da alle drei neuen Profile ähnlich beanstandet werden, zunächst ausdrücklich nach gemeinsamen Ursachen suchen.

Untersuche die seit Howard Shore P1 hinzugekommenen Material- und Engine-Verträge:

- Vollständige Quellvoicings.
- Halbtaktige Harmoniewechsel.
- Unterschiedliche Harmonieperioden.
- Lange und unabhängige rhythmische Zyklen.
- Vorbereitete harmonische Farbframes.
- Rhythmische Zwillingsfiguren.
- Native Motiv- und Spielzellen.
- Erweiterte Rollendauern.
- Frühe Aktivierung einzelner Rollen.
- Neue Akkordtypen.
- Texturmorphing.
- Kontextbezogene harmonische Eintrittsentscheidungen.
- Automatische Materialneuauswahl.
- Quellenbindung und Motivgedächtnis.

Nicht voraussetzen, dass jede einzelne Funktion musikalisch korrekt zusammenarbeitet, nur weil ihre isolierten technischen Prüfungen erfolgreich waren.

Insbesondere das Zusammenspiel mehrerer gleichzeitig aktiver Funktionen untersuchen.

## 5. Harmonische Geschlossenheit

Prüfe für alle drei neuen Profile:

- Harmonische Wechselhäufigkeit.
- Tatsächliche Verweildauer auf musikalischen Gedanken.
- Zusammenhängende Akkordfolgen.
- Eintritt in neue harmonische Verläufe.
- Häufigkeit von Neustarts auf dem ersten Akkord.
- Harmonische Kontinuität bei Materialwechseln.
- Bassbezüge beim Wechsel zwischen vollständigen Quellmodellen.
- Unterbrechung musikalischer Perioden.
- Unbeabsichtigte Überlagerungen alter und neuer harmonischer Kontexte.
- Verhalten halbtaktiger und ganztaktiger Modelle im direkten Wechsel.

Untersuche insbesondere `contextualEntrance`, `harmonicEntranceOffset`, `maybeSwitch` und die gemeinsame Quellenperiodenplanung.

Prüfe, ob sämtliche Kontextprüfungen tatsächlich die jeweils untersuchte Zielharmonie verwenden. Insbesondere die Verwendung von `W()` innerhalb von Prüfungen eines übergebenen Harmonieobjekts überprüfen.

Das ist zunächst ein konkreter Prüfhinweis, keine bereits bestätigte Fehlerursache.

Keine pauschale Verlängerung sämtlicher Harmonien oder zusätzliche globale Haltesperre.

## 6. Stimmführung und tatsächliche Notenausgabe

Untersuche die real ausgegebenen MIDI-Noten sämtlicher harmonischer Rollen.

Besonders wichtig:

- Unnötige Oktavsprünge.
- Sprunghafte Registerwechsel.
- Übermäßig große Innenstimmenbewegungen.
- Unnötige Neuanschläge gemeinsamer Töne.
- Widersprüche zwischen langen und kurzen Flächen.
- Widersprüche zwischen langem und kurzem Bass.
- Unbeabsichtigte Verdopplungen.
- Übermäßig dichte Akkordlagen.
- Unmusikalische Übergänge zwischen Quellvoicings und generativem Rückfall.
- Verhalten bei eingeschränkten Instrumentenregistern.

Gemeinsame Töne sollen nach Möglichkeit tatsächlich weiterklingen.

Quelltreue allein genügt nicht, wenn der Wechsel zwischen zwei quellentreuen Materialien musikalisch unbefriedigend ausfällt.

## 7. Zusammenspiel der rhythmischen Rollen

Prüfe insbesondere, ob die vielen unterschiedlichen rhythmischen Quellfiguren sinnvoll miteinander kombiniert werden.

Untersuche:

- Gleichzeitige unabhängige Zyklen.
- Metrische Schwerpunkte.
- Gegensätzliche Akzentstrukturen.
- Gleichzeitige rhythmische Verdichtung mehrerer Rollen.
- Bass- und Arpeggio-Koordination.
- Zusammenspiel von Tupfern, kurzen Flächen und Gegenstimmen.
- Neustarts oder Verschiebungen von Figuren.
- Musikalische Übergaben bei Änderung der Textur.

Einzeln korrekte rhythmische Figuren können in ihrer Kombination einen chaotischen Gesamteindruck erzeugen.

Prüfe daher vollständige musikalische Texturen und nicht nur einzelne MIDI-Ausgänge isoliert.

Keine pauschale Entfernung unabhängiger Rhythmen oder generelle Vereinfachung auf identische Standardpattern.

## 8. Musikalische Ruhe und Intensitätsentwicklung

Die ruhigen Feldbereiche sollen weiterhin reaktionsfähig und abwechslungsreich bleiben.

Untersuche jedoch, ob insbesondere bei Americana und X-MAS zu viele unterschiedliche musikalische Ereignisse bereits bei sehr niedriger Intensität gleichzeitig auftreten.

Die zuletzt abgesenkten Aktivierungsschwellen für AR und TU sind ausdrücklich zu überprüfen.

Nicht einfach die alten 25-Prozent-Schwellen wiederherstellen.

Gesucht wird eine sinnvolle musikalische Staffelung zwischen:

- Ruhe.
- Einzelnen musikalischen Gesten.
- Dezenter Bewegung.
- Mehrschichtiger Begleitung.
- Deutlicher rhythmischer Aktivität.
- Dramatischer Verdichtung.

Kleine XY-Bewegungen sollen subtile Veränderungen erzeugen und nicht unnötig mehrere musikalische Parameter gleichzeitig umwerfen.

Keine neuen Totzonen oder starren Halteschwellen.

## 9. Musical Morphing

Die musikalische Qualität der tatsächlichen Übergänge besitzt höchste Priorität.

Die vorhandenen 23 X-MAS- und 26 Americana-Texturbeziehungen sind nicht automatisch gleichbedeutend mit vollständig organischen harmonischen Übergängen.

Untersuche insbesondere, ob sich rhythmische Textur und Harmonik unabhängig voneinander so verändern, dass der musikalische Gesamteindruck auseinanderfällt.

Prüfe alle drei Profile auf:

- Organische harmonische Zwischenzustände.
- Tatsächliche Gemeinsamtonführung.
- Musikalisch sinnvolle Bassübergänge.
- Kontinuität des aktuellen musikalischen Gedankens.
- Koordination von Harmonie- und Texturentwicklung.
- Kleine und große XY-Bewegungen.
- Richtungswechsel.
- Schnelle Positionssprünge.
- Autonome Entwicklung bei unverändertem Feldpunkt.

Vorhandene geeignete harmonische Morphing-Verfahren und tatsächliche Forschungsbeziehungen stärker erschließen.

Keine obligatorischen mehrtaktigen Übergangsketten.

Keine zusätzlichen Wartezeiten oder Latenzen.

Musical Morphing muss bei UNRUHE 0 vollständig nutzbar bleiben.

Nicht jede Nachbarschaft benötigt einen speziellen Morphing-Performer.

## 10. Cinematic Americana – höchste musikalische Korrekturpriorität

Americana wurde vom Anwender als besonders chaotisch wahrgenommen.

Dieses Profil zuerst vertieft untersuchen.

Das gewünschte musikalische Ergebnis ist:

- Warmherzig.
- Nostalgisch.
- Pastorale Weite.
- Lyrisch.
- Intim.
- Sentimental.
- Musikalisch geschlossen.
- Bei Bedarf geheimnisvoll und dramatisch.

Insbesondere die ruhigen Bereiche sollen das Gefühl einer zusammenhängenden musikalischen Erinnerung oder Landschaft vermitteln.

Nicht den Eindruck einer Aneinanderreihung unabhängig voneinander ausgewählter interessanter Akkorde, Figuren und Motive.

Die Entwicklung von intimer Klaviermusik zu orchestraler Emotionalität soll musikalisch nachvollziehbar sein.

Die 71 Harmoniemodelle erhalten, sofern sie musikalisch sinnvoll verwendet werden können.

Eine begründete Überarbeitung ihrer Auswahlbeziehungen, Gewichtungen, Kontextverträglichkeit oder Feldpositionen ist ausdrücklich zulässig.

Keine künstliche Beibehaltung problematischer Kombinationen nur aufgrund der Vollständigkeit des Forschungspakets.

## 11. X-MAS – musikalische Geschlossenheit

Untersuche insbesondere:

- Spieluhrfiguren und Arpeggien.
- Ternäre und gerade Rhythmusmodelle.
- Harmonische Kontinuität der warmen und märchenhaften Bereiche.
- Koordination zwischen Tupfern und Begleitfiguren.
- Übergänge zwischen Winterstille, Magie, Geborgenheit und Festlichkeit.
- Musikalische Entwicklung bei niedriger Intensität.

X-MAS soll warmherzig, märchenhaft, verspielt und magisch wirken.

Nicht nervös, überladen oder unkoordiniert.

Das bestehende Material einschließlich der optionalen Drumfiguren erhalten.

## 12. Howard Shore P2

Führe nach der gemeinsamen Ursachenanalyse die bereits vorgesehene Shore-P2-Erweiterung durch.

Die bisherige Integration von 51 der 80 harmonischen Modelle sowie lediglich zwei speziellen Morphing-Beziehungen ist noch kein ausreichender Endstand.

Aufgaben:

- Die 29 zurückgestellten Harmoniemodelle anhand der inzwischen erweiterten Engine erneut prüfen.
- Neu verfügbare halbtaktige Harmoniewechsel berücksichtigen.
- Längere Akkordfolgen und erweiterte Akkordtypen nutzen.
- Weitere geeignete Quellvoicings erschließen.
- Die Morphing-Abdeckung substanziell erweitern.
- Die tatsächlich hörbare Motivvielfalt verbessern.
- Den dunklen, archaischen und dramatischen Feldbereich differenzieren.
- Ruhige mystische und pastorale Bereiche musikalisch geschlossen gestalten.
- Geeignete vorbereitete Farbvarianten erschließen.

Musikalische Geschlossenheit hat Vorrang vor vollständigem Materialimport.

Keine unnötige zusätzliche Engine-Komplexität allein zur Erhöhung von Materialzahlen.

## 13. Motivische Kontinuität

Alle drei Profile besitzen deutlich mehr registrierte als im bisherigen natürlichen Spiel nachgewiesene Motivformen.

Untersuche:

- Tatsächliche Motiveignung.
- Verhältnis von Quellmotiven zu generativem Rückfallmaterial.
- Motivische Wiedererkennbarkeit.
- Wiederkehr und Variation.
- Motivabbrüche.
- Motivwechsel bei harmonischer Neuorientierung.
- Koordination von Hauptmelodie und Gegenstimme.

Nicht durch Lockerung sämtlicher harmonischer Eignungsprüfungen künstlich mehr Motive erzwingen.

Ziel ist die hörbare Entwicklung musikalischer Gedanken.

## 14. Vergleichende Untersuchungsmethode

Verwende tatsächliche Engine-Ausgaben und nicht ausschließlich die gelieferten Forschungs-MIDIs.

Vergleiche unter reproduzierbaren Bedingungen:

- Statische XY-Positionen.
- Langsame Bewegungen.
- Kleine Bewegungen im unteren Feld.
- Größere horizontale und vertikale Fahrten.
- Schnelle Sprünge.
- Richtungswechsel.
- UNRUHE 0 und höhere Werte.
- Unterschiedliche Rollenbesetzungen.
- Mehrere musikalische Seeds.
- Längere zusammenhängende musikalische Verläufe.

Nutze gezielte diagnostische A/B-Vergleiche, um Ursachen voneinander zu trennen.

Untersuche beispielsweise Harmonik ohne rhythmische Quellfiguren, Rhythmik bei konstantem harmonischem Kontext und vollständiges Zusammenspiel.

Solche Diagnosekonfigurationen sind ausschließlich interne Testinstrumente.

Keine neuen Anwenderregler einführen.

Nicht allein anhand von Ereigniszahlen oder regelkonformen Tonmengen auf musikalische Qualität schließen.

Falls keine tatsächliche akustische Hörprüfung möglich ist, dies ausdrücklich dokumentieren.

## 15. Performance und Bestandsschutz

Der Anwender hat im aktuellen gemeinsamen Build keine Knackser festgestellt.

Diesen praktischen Zustand erhalten.

- Keine neuen unbeschränkten Analysen im Audiothread.
- Keine zusätzliche Latenz.
- Bisherige Performance-Optimierungen erhalten.
- Gezielte 64-Sample-Regressionsprüfungen.
- Alle bisherigen acht Stilprofile musikalisch unverändert.
- CUSTOM und M6.2 unverändert.
- Bestehendes Stilmenü unverändert.
- LIVE unverändert.
- RISS unverändert.
- Keine neuen MIDI-Ausgänge.
- Keine weiteren Stilprofile.

Seltene Linux-Lastspitzen weiterhin transparent dokumentieren.

Keine umfassende separate Performance-Entwicklungsphase ohne konkreten neuen Befund beginnen.

## 16. Entwicklungsablauf und Abschluss

1. Bestehenden gemeinsamen Hörstand vollständig sichern.
2. Gemeinsame musikalische Ursachen vergleichend untersuchen.
3. Konkrete Ursachen nachvollziehbar dokumentieren.
4. Americana und X-MAS musikalisch überarbeiten.
5. Howard Shore einschließlich P2 weiterentwickeln.
6. Gemeinsame technische und musikalische Datenprüfungen durchführen.
7. Einen neuen gemeinsamen Windows-x64-VST3-DEV-Build bereitstellen.

Keine Zwischenfreigabe nach der Analyse erforderlich, sofern keine grundlegenden ungelösten Architekturentscheidungen notwendig sind.

Keine separate Anwenderabnahme einzelner MIDI-Dateien.

Zwischenstände und isolierte Änderungen sinnvoll committen, aber dem Anwender möglichst einen gemeinsamen abschließenden Hörbuild bereitstellen.

Der Abschlussbericht soll insbesondere erklären:

- Welche Ursachen des chaotischen Gesamteindrucks tatsächlich gefunden wurden.
- Welche ursprünglichen Vermutungen nicht bestätigt werden konnten.
- Was konkret musikalisch verändert wurde.
- Wie sich die drei Profile vorher und nachher unterscheiden.
- Welche Shore-P2-Materialien zusätzlich erschlossen wurden.
- Welche Grenzen weiterhin bestehen.

Die musikalische Anwenderabnahme erfolgt anschließend erneut in Studio One.

Release 4.0 bleibt unverändert.

Der entscheidende Qualitätsmaßstab lautet:

STROMSCORE soll sich wie ein musikalisches Instrument spielen lassen, nicht wie eine zufällige Zusammenstellung einzeln korrekter musikalischer Bausteine.