# Orchestral Colours P1 – Arbeitsstand

Ausgangspunkt: a3b7b2e (Studie), musikalische Referenz 600748d / Abschluss 4478f35. Eigener Branch develop/orchestral-colours-p1; keine Änderung der unabhängigen 4.x-Linie.

## Abschluss, 9. Dezember 2026

P1 einschließlich des ergänzenden GUI-Auftrags umgesetzt und gesichert. Gegenstimme und Melodie haben wie sämtliche anderen Basiskästen 204 Pixel Höhe und identische Außenkanten. 16 tatsächliche kompakte Ansichten geprüft. Runtime **852703c**; [geprüftes Windows-Paket und Hörtestanleitung](WINDOWS.md), [Implementierungsbericht](P1.md), [Performance](PERFORMANCE.md), [MIDI-A/B](listening/README.md).

Finaler Windows-Lauf 48251746575 erfolgreich: 23/23 gezielte Gruppen, 9/9 LIVE-Gruppen, pluginval Strictness 8 und Paketprüfung. Vorheriger unveränderter Engine-Stand: 87/89, zwei veraltete Testannahmen korrigiert und im finalen Lauf bestanden. Lokal vollständiger Lauf 88/89 plus erfolgreicher korrigierter Drum-Solo-Test. Alle 89 vorgesehenen Prüfgruppen damit über die protokollierten Läufe abgedeckt, kein einzelner 89/89-Lauf behauptet. ASan/UBSan für den musikalischen Kern ohne Befund. Je 72 exakte AUS-Vergleiche mit 600748d lokal und Windows; 22 reale Live-/SMF-Vergleiche; je 396 Performancefälle lokal und Windows dokumentiert.

Verbleibend: musikalische Anwender-Hörabnahme, OC-P06/Antwort-Ownership, weitere nicht integrierte Blechkontexte und bekannte Start-/seltene Linux-Lastspitzen. Kein weiterer Entwicklungsschritt begonnen. Kein Release, kein Tag, keine Änderung an 4.x.

Die folgenden Abschnitte sind chronologische Zwischenstände; ihre damaligen offenen Abschlussprüfungen sind durch die oben verlinkten finalen Nachweise ersetzt.

## Materialprüfung, 9. Dezember 2026

Originalpaket unverändert unter docs/research/orchestral-colours/p1/canonical archiviert. Exportprüfung mit tatsächlichem Repository: 52 Studien, 4.576 Notenereignisse, null Befunde. Mutationstest: 26/26 erkannt. Vier Griffweitenhinweise sind keine Freigabe zur Änderung der Quellvoicings. Protokolle unter validation/.

## Verbindliche Oberflächenergänzung

Oberer Arbeitsbereich bleibt erhalten. Unterer Bereich mit zwei reinen Ansichtsseiten BASISORCHESTER und ORCHESTRAL COLOURS. Vier vollwertige Felder für Piano, Horns, Trumpets, Low Brass: Aktivierung, M/S, Kanal, Intensität, Oktave, Tonumfang samt Lernen, Aktivität und feste geeignete Artikulation. Nur AUTO; keine unwirksamen manuellen Spielweisen. Kompakte dauerhaft sichtbare Übersicht aller Instrumentengruppen einschließlich Drums mit direktem M/S. Beide Themes und Skalierung erhalten. Seitenwechsel verändert keine musikalischen Parameter.

## Noch offen

Abschließende Regression, erweiterte Prozessor-/Export-/CUSTOM-Prüfung, aktuelle Kontrollrenderings, Performance und gemeinsamer geprüfter Windows-Hörbuild. Keine Aussage über akustische Orchesterqualität.

## Ausgangsarchitektur – erster Kontrollnachweis

Vier zusätzliche physische Ausgänge (Standardkanäle 11–14) und vier separate Instrumentengruppen; die sechs bisherigen Textur-/Szenenindizes bleiben erhalten. Palette und Einzelaktivierungen sind standardmäßig AUS. Deaktivierte Farb-Solos nehmen nicht an der globalen Sologruppe teil. Die physische Beobachtung/Dichte-/Notenverwaltung berücksichtigt 13 Ausgänge; die vorhandenen neun Figuren-/Sequencer-Verbraucher behalten ihre Rollenidentitäten.

72 direkte Prozessorvergleiche gegen die unveränderten Quellen der Runtime 600748d sind exakt identisch einschließlich Note-on/off und CC: elf Stile plus CUSTOM, statisch und große XYZ-Fahrt, 16 Takte, Seed 23, UNRUHE 0, 64 Samples bei 44,1/48 kHz sowie 128 bei 48 kHz. Rohmessungen und Digests unter validation/off-layout/. Die initial gefundenen zusätzlichen Stop-CC123 auf unbenutzten Farbkanälen wurden beseitigt; keine Filterung der Vergleichsausgaben.

MusicalTime und PlanningTime bestanden (exakte PPQ-Grenzen, ungerade Takte, Dauern und gemeinsame MIDI-Claims). Noch kein Abschlussnachweis für aktivierte Farben.

## Erste begrenzte Verbraucher – Zwischenstand

Statische Notationsdaten: elf Piano-Zellvarianten (neun Grundzellen plus zwei originale UNRUHE-Zwillinge), 16 vollständige Blech-Harmonie-/Satzkontexte aus allen acht Blechverfahren. Keine zweite Harmonieauswahl; vorbereitete Blechstimmen werden gegen die tatsächlich gültige gemeinsame Harmonie geprüft. Gesamte Pianofiguren werden mit einer einzigen Registerverschiebung zugelassen; keine Einzeltonfaltung. Die linke Hand übernimmt einen automatischen Bass erst bei tatsächlich zugelassenem Anschlag; manuelle Basswahl und unabhängige Pedale bleiben geschützt.

Erste Kernprüfung: natürliche automatische Verläufe aller elf Stile, aktivierte Farben, zwölf Transpositionen, 64/511 Samples, Notenbilanz und Allokationswache bestanden. Fünf Piano-Zellvarianten und vier Blechkontexte wurden in diesem noch begrenzten Feldlauf erreicht. Dies ist keine Vollständigkeitsbehauptung: kontextbezogene Erreichbarkeit, Produkt-Prozessor, CUSTOM, GUI und Gesamtvalidierung stehen aus.

OC-P06 ist vorläufig zurückgestellt: Der vorhandene Antwortplan referenziert die etablierte Motividentität. Eine unabhängige neue Nachbarzelle darf dessen Fenster nicht ohne sichere gemeinsame Zuständigkeit übernehmen. Die Zelle bleibt unverändert archiviert und in den Notationsdaten enthalten, wird aber noch nicht gespielt. Generische Neutral-Hornfarben und Pop-Akkordprojektion sind noch offen.

Oberfläche wird als 1200×736-Entwurf mit zwei Instrumentenseiten und dauerhaftem Gruppenstreifen erprobt; noch keine abgeschlossene visuelle Abnahme.

## Integrationsstand – gesicherter Zwischenstand

Zwei reine Ansichtsseiten und permanenter Gruppenstreifen implementiert, beide Themes weiterverwendet. Tatsächlicher Editor gerendert; Seitenwechsel lässt alle APVTS-Werte unverändert. Neue Aktivierungen, Register, Kanal, Intensität und Oktave im Projektzustand geprüft. Version 5.0 DEV; VST3-Identität unverändert.

Generische Neutral-Hornfarben und Pop-Akkordprojektion ergänzt. Verfügbarkeit eines alten AR-/Bass-Patches ist keine Aktivierungsschwelle für Piano: Es wird ausschließlich das bereits gewählte gemeinsame Quellenbündel verwendet, mit eigener vollständiger Figurenprüfung. Kein zweiter Selektor. Die vorbereitete Satzpolyphonie und binäre Onsetsuche reduzieren wiederholte Arbeit. Umfangreiche Vorbereitung nur bei relevanter struktureller Änderung oder am bestehenden Wechselraster.

Tatsächliche Prozessorläufe in vier Konfigurationen (aus / Piano / Blech / alle) mit Diagonalfahrten und UNRUHE-Wechseln: 0 / 59 / 46 / 105 zusätzliche Anschläge, keine hängenden oder doppelten physischen Noten, keine erkannte C-/C++-Heap-Allokation im Callback. Dies ist ein Zwischenbefund des damaligen Builds, kein abschließender Leistungsnachweis.

CUSTOM/MERKEN, Interpretation, Alternative, Zustandsdateien und LIVE um die tatsächlich gehörte Satzidentität erweitert. Alte neun Rollen behalten ihre Quell-/Zufallsindizes und Identitäts-Hashes; neue Ausgänge werden nur bei tatsächlichem Inhalt ergänzt. Die v1-LIVE-Rollenliste bleibt erhalten, Farben werden als optionale Erweiterung beschrieben.

Erweiterte Kernprüfung: Mute, unspielbares Register, Palette AUS/EIN, geteilter Kanal, Transposition im Lauf und Rücksprung, 64/511 Samples exakt gleich, volle Notenbilanz. 13 vorbereitete Blechkontexte wurden mit öffentlichem gespeicherten Harmoniematerial in zwölf Transpositionen zugelassen. Dabei wurde eine P1-spezifische Fehlklassifikation der oberen Herrmann-Polychordkomponente gefunden: ausdrücklich lizenzierte Komponententöne sind keine auflösungsbedürftigen Durchgangstöne. Der Compiler kennzeichnet sie jetzt separat; der Verbraucher verlangt weiterhin den exakten, getrennten, nicht verschmolzenen Quellenkontext und tatsächliche Tonklassenverträglichkeit. Erneute Prüfung dieses Pfads läuft.

Die vollständige Windows- und Abschlussvalidierung ist noch nicht erfolgt. OC-P06 bleibt mit begründeter Antwort-Ownership-Lücke zurückgestellt. Von den Blechmöglichkeiten sind 16 exakte Quellenkontexte sowie der generische Neutral-Hornsatz vorbereitet; nicht jede zulässige Forschungskombination wird damit behauptet.

## Integrationsprüfungen bestanden

Aktueller tatsächlicher Prozessor: 22 Live-/SMF-Export-Vergleiche (elf Stile, gerade und Swing .27) einschließlich zusätzlicher Noten und CC exakt gleich auf der gemeinsamen 960-PPQ-Zeitbasis. Die gehörten CUSTOM-Identitäten der vier Ausgabekonfigurationen bestehen Validierung und vollständige Serialisierung. Neue Instrumentenseite in beiden Themes gerendert; Seitenwechsel/Bounds und Projekt-Roundtrip bestanden.

B06 wird jetzt im gezielten Zwölf-Tonarten-Test tatsächlich zugelassen (14 unterschiedliche vorbereitete Blechkontexte insgesamt erreicht). Eine lokale Dichtezulassung verwendet die tatsächlich beteiligte hörbare Blechsektion, damit bewusste individuelle Intensitätsanhebung auch bei einem Satz ohne Hornpart ihren Vorrang behält. Kein Einfluss auf Palette AUS.

Noch offen: Abschluss-Regression/aktuelle Sanitizer-Prüfung, aktuelle exakte Referenzrenderings, vollständige Performance-Matrix und geprüfter Windows-Build.

## Ergänzender GUI-Auftrag

Verbindliche Vorgabe unverändert unter GUI_AUFTRAG.md archiviert. Umsetzung: globale Instrumentenleiste direkt unter Seitenwahl, keine M/S-/Aktivitätsduplikate in Detailkästen und nur eine Parameterbindung pro M/S. Inhaltshöhen 148/176/204 Pixel, gleiche 24-Pixel-Bedienelemente mit vier Pixeln Abstand. Persönliches SZENE/FAHRT-Aufklappen außerhalb APVTS, neue Installation eingeklappt. Status und ein einziges „Szene beenden“ bleiben in der Kopfzeile erreichbar. Logisches Normalfenster 1200×664 eingeklappt / 1200×724 aufgeklappt; Seitenwechsel stabil, gespeicherte Breite/Skalierung bleiben maßgeblich. Größere Drum-/CUSTOM-Editoren bekommen bei Bedarf mindestens 712 Pixel Höhe und die globale Leiste oberhalb ihrer Bedienfläche.

Die musikalischen Generatorquellen sind seit e74a835 unverändert. Ein früherer Windows-Lauf prüft diesen musikalischen Stand; er ist noch kein Abschlussbuild der nachgereichten GUI. Die neue Oberfläche wird gerade gebaut; 16 tatsächliche Ansichten (Seiten × Faltung × Themes × 1200/960 Pixel Breite) und Neutralität aller APVTS-Werte werden gezielt geprüft. Noch keine visuelle Abnahme dieses kompakten Entwurfs behauptet.


## Kompakte GUI und letzter Anwenderwunsch

Alle sechs Basisinstrumente haben jetzt dieselbe Kastenhöhe von 204 Pixeln, einschließlich Gegenstimme und Melodie. Ihre Bedienelemente bleiben kompakt oben angeordnet. Unveränderte Fensterhöhen 664/724; keine musikalische Änderung. 16 aktuelle tatsächliche Renderings vollständig unter screenshots/compact/. Seiten/Faltung/Themes/1200-960 Pixel, Persistenz, keine APVTS-Änderung und Projekt-Roundtrip bestanden.

72 aktuelle Palette-AUS-MIDI-/CC-Paare sind erneut exakt zur Runtime 600748d (validation/off-final). 56 natürliche Prozessor-MIDI-Dateien mit/ohne Farben erzeugt (listening/). Die zusätzliche Prüfung mit Piano auf Drum-Kanal 10 und Mute/Rückkehr besteht ohne hängende/doppelte physische Noten oder Callback-Allokation. Die musikalischen Generatorquellen sind seit e74a835 unverändert. Abschluss-CTests, getrennte Performance und finales Windows-Paket noch offen.
