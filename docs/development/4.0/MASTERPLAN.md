## Verbindlicher Entwicklungsrhythmus ab 1. Dezember 2026

[Anwenderentscheidung](DEVELOPMENT_RHYTHM.md): Funktionen umsetzen, geänderte Bereiche gezielt lokal prüfen und Git-Zwischenstände sichern. Umfassende CI-/Sanitizer-Zyklen und Windows-Testbuilds nur an ausdrücklich beauftragten gemeinsamen Meilensteinen. Frühere obligatorische Abschlussvorgaben sind insoweit ersetzt. Musikalische und technische Qualitätsanforderungen bleiben bestehen. Nach dem gesicherten06A-Abschluss unmittelbar06B umsetzen.

# STROMSCORE 4.0 – Entwicklungsfahrplan

Stand: 01.12.2026. Leitprinzip: **Mehr musikalische Intelligenz, mehr musikalische Tiefe und gleichzeitig weniger notwendige Bedienhandlungen.** STROMSCORE bleibt ein Underscoring-Instrument für Hörspiele; spätere Live-Begleitung ist ein zusätzliches Ziel.

## Auftrag 01 – ursprünglicher Implementierungsumfang

Einheitliche Stilauswahl mit Neutral, John Williams, John Barry, Jerry Goldsmith, Bernard Herrmann, Ennio Morricone, Dark Synth und 80s Pop-Rock. Vollständige bestehende Strategien und musikalische 3.0-Substanz erhalten. Genre-Buttons entfallen; keine weiteren kreativen Bedienelemente ändern. 3.0 bleibt unveränderte Referenz. Danach praktische Anwenderabnahme.

## Verbindlich vorgemerkte Folgepakete – noch nicht implementiert

Die nachstehenden Anforderungen werden vollständig aus dem Anwenderauftrag übernommen. Sie erteilen in Auftrag 01 keinen zusätzlichen Implementierungsauftrag. Auswahlentscheidungen für Alternative/Identität sollten vor Harmony Lock und Merken abgestimmt werden; Präsenz und rollenbezogener Ausdruck benötigen getrennte musikalische Abnahmen. Die Remote-Schnittstelle setzt definierte Zustandsdaten voraus. STROMSCHLAG LIVE bleibt ein eigenes Projekt.

### 7. Masterplan für STROMSCORE 4.0 hinterlegen

Zusätzlich ein deutschsprachiges Entwicklungsdokument für die nachfolgenden Arbeitspakete im Repository anlegen.

Die folgenden Punkte vollständig festhalten, jedoch noch nicht implementieren:

**A – Variation und Abwechslung**

Die bisherigen Regler VARIATION 1–16 und ABWECHSLUNG sind musikalisch schwer vorhersehbar und werden im praktischen Einsatz kaum gezielt bedient.

Untersuchen, wie das gesamte vorhandene musikalische Potenzial durch intelligente interne Auswahl und einen bewusst ausgelösten ALTERNATIVE-Button zugänglich gemacht werden kann.

Der Anwender bevorzugt momentan niedrige Abwechslungswerte um 10 %. Höhere Werte wirken teilweise zu unvorhersehbar und musikalisch unzusammenhängend.

Kein Verlust musikalischen Vokabulars. Keine bloße Ersetzung der Regler durch willkürliche Konstanten.

**B – Musikalische Identität und Entwicklung**

Eine Spielart soll eine erkennbare musikalische Identität besitzen und sich innerhalb dieser Identität bereits über wenige Takte organisch weiterentwickeln können.

Keine willkürlichen Wechsel zwischen grundlegend unterschiedlichen musikalischen Ideen.

Natürliche Entwicklung, Alternative, Harmony Lock und das spätere Merken von Lieblingsspielarten müssen aufeinander abgestimmt werden.

**C – Musical Texture Transitions**

Organische Übergänge beim Bewegen im XYZ-Feld.

Besonderer konkreter Untersuchungsfall: Bei Dark Synth wirken die Wechsel zwischen langen Basstönen und kurzen rhythmischen Bassfiguren teilweise abrupt und musikalisch unzusammenhängend.

Rhythmische Kontinuität, Phasenbezug, Abschluss begonnener Figuren, gehaltene Töne und koordinierte Rollenwechsel untersuchen.

Keine unnötige Verzögerung bei bewusst drastischen Stimmungsveränderungen.

**D – Harmony Lock**

Die aktuelle harmonische Wendung soll festgehalten werden können, während der Anwender weiterhin durch das XYZ-Feld fährt und die übrige musikalische Ausgestaltung verändert.

Das Festhalten einzelner Akkorde ist als zusätzliche Möglichkeit zu untersuchen.

**E – Globale musikalische Dichte (Auftrag 07)**

Ein globaler musikalischer Dichteregler soll dramaturgische Intensität und musikalische Vordergründigkeit voneinander trennen.

Das gesamte XYZ-Feld muss auch bei niedriger Dichte als dezentes Underscoring unter Sprache nutzbar sein.

Beispielsweise soll eine triumphale oder extrem bedrohliche Stimmung auch bei 15–20 % Dichte ihren Charakter behalten, jedoch wesentlich sparsamer ausgestaltet werden.

Dies ist ausdrücklich kein Lautstärkeregler und keine bloße Skalierung von CC-Werten.

Die Engine soll charaktertragende musikalische Elemente erhalten und weniger notwendige Elemente intelligent reduzieren.

**F – Automatic Orchestral Expression**

Individuelle musikalische CC1-/CC11-Phrasierung für die einzelnen Instrumentenrollen.

Natürliche Atembewegungen, dynamische Bögen innerhalb gehaltener Töne und Akkorde sowie musikalisch sinnvolle Legato-Phrasierung.

Keine gleichförmigen globalen Lautstärkeschwankungen oder künstliches Pumpen.

**G – Merken und Custom Style Builder**

Tatsächlich gehörte musikalische Lieblingsspielarten erfassen und zuverlässig wiederherstellen.

Retrospektives Merken untersuchen, damit eine gerade gehörte Spielart auch dann noch gesichert werden kann, wenn sich die Musik bereits weiterentwickelt hat.

Lieblingsspielarten aus unterschiedlichen Stilprofilen sollen in einem eigenen Custom-XY-Feld frei platziert, benannt, automatisch verteilt und musikalisch sinnvoll miteinander verbunden werden können.

Die Unruhe-Dimension bleibt nutzbar.

Keine starren MIDI-Loops, sondern reproduzierbare musikalische Identitäten mit weiterhin lebendiger Entwicklung.

Mehrere persönliche Custom-Felder sollen speicherbar sein.

**H – Bidirektionale Remote-Schnittstelle**

Vorbereitung einer späteren Verbindung zu STROMSCHLAG LIVE.

Übertragung der tatsächlichen Custom-Feldbelegung, Stimmungsbezeichnungen, XYZ-Werte, Dichte und relevanter musikalischer Zustände.

Fernsteuerung dieser Parameter mit zuverlässiger Rückmeldung.

Keine Netzwerkoperationen im Echtzeit-Audiothread.

**I – STROMSCHLAG LIVE**

Separates zukünftiges Projekt für eine Museumspräsentation im März 2027 und weitere Live-Veranstaltungen.

Lokale iPad-Browseroberfläche, Windows-Server, Storyboard Player, Cue-Editor und Kommunikation mit Studio One Pro.

Studio One bleibt für sämtliche Audioaufgaben verantwortlich.

Dieses Projekt ist nicht Bestandteil des aktuellen Implementierungsauftrags.

**J – Spätere Stilprofile**

Action Synth und Space Synth als mögliche zukünftige Erweiterungen vormerken. Noch keine Umsetzung.


Keines der Pakete A–J wird ohne folgenden Entwicklungsauftrag eigenständig umgesetzt.

## Auftrag 02 – Untersuchung und Konzept, keine Implementierung

Die Untersuchung auf Referenz `5a17f8f` ist unter [INVESTIGATION_02.md](INVESTIGATION_02.md) dokumentiert. Reproduzierbare Auswahl-/MIDI-Analysen und Dark-Synth-Übergangsspuren liegen unter [auftrag02](auftrag02/README.md). Produktcode und musikalisches Verhalten sind unverändert; die praktische Abnahme von Auftrag 01 bleibt offen.

Empfehlung zur gemeinsamen Bewertung: zunächst eine begrenzte Bass-Texturübergabe als Auftrag 03, danach beschlossene musikalische Identität und darauf abgestimmte Alternative, Entwicklung, Harmony Lock, Präsenz und Merken. Diese Empfehlung ist noch keine Freigabe zur Implementierung. Die Anforderungen A–J bleiben vollständig erhalten.

## Auftrag 03 – begrenzte gemeinsame Bassübergabe

Technisch abgeschlossen; praktische musikalische Hörabnahme offen. [Implementierung, konkrete Ereignisfolgen und Grenzen](IMPLEMENTATION_03.md), [Prüfnachweise](auftrag03/QUALIFICATION.json), [A/B-Hörpaket](auftrag03/MIDI_AB.zip). Gemeinsame Übergabsicht mit bisheriger/gewünschter Quelle, musikalischer Phase, Grund, Dringlichkeit und Übernahmetick. Zunächst ausschließlich Dark Synth Auto-Bass: geeignete Zellen abschließen, sinnvollen vollständigen Eintritt prüfen, echte gehaltene Noten ohne unnötigen Neuanschlag übernehmen und vorhandenen Notenbesitz/Pedalplan respektieren.

Produkt `2492ea7`; Windows 77/77 + pluginval 8, Linux Kern 74/74 ASan/UBSan und Prozessor 24/24 regulär + 24/24 instrumentiert bestanden. 135 statische/andere Stilfälle unverändert; vollständiger Stilvergleich 728 bytegleiche und acht beabsichtigte reine Bassänderungen. Keine Umsetzung von Alternative, Harmony Lock, Präsenz, Merken, Custom Builder oder weiteren Paketen. Nach technischer Übergabe Entwicklungsstopp zur Hörabnahme.

## Auftrag 04 – musikalische Identität und Realisierung

[Implementierung und Diagnosevertrag](IMPLEMENTATION_04.md), [Auftrag](auftrag04/REQUEST.md). Gemeinsame lesende Beschreibung beschlossener Quellen/Harmonik, Entwicklung, vorhandener Notenansprüche und tatsächlicher Kern-MIDI-Beiträge. Kein neuer Auswahlalgorithmus und keine GUI-Änderung. Stabile Datenreferenzen und tatsächliche Motivmaterialien bleiben von Phasen, Varianten, Velocity und Transport getrennt. Keine automatische vollständige Spielartklassifikation aus einer einzelnen Inhaltskennung.

Implementierung auf `3c93d0a`; 736 strikte MIDI-Vergleiche zu Auftrag 03 sowie 24×128-Takt-Produktionsverläufe unverändert. Technisch abgeschlossen: Kern 76/76 ASan/UBSan, Prozessor 24/24 Release +24/24 ASan/UBSan, lokale 26/26 und Linux-VST3 bestanden. Kein neuer Windows-Hörtestbuild; auf den nächsten Auftrag warten. Empfohlenes Folgepaket 05: explizite passende Alternative und Rücknahme einer beschlossenen Interpretation mit validiertem Übernahmevertrag. Noch keine Umsetzung von Alternative/Zurück, Harmony Lock, Präsenz, Merken, Custom oder Remote. Auftrag 03 bleibt ohne musikalische Hörabnahme; Auftrag 04 verändert dessen Musik nicht.

## Auftrag 05 – musikalische Alternativen und gezielte Rückkehr

ALTERNATIVE und ZURÜCK auf dem gemeinsamen Kern implementiert; [Bericht und Grenzen](IMPLEMENTATION_05.md), [verbindlicher technischer Prüfstand](auftrag05/QUALIFICATION.json), [Höranleitung](auftrag05/MIDI_LISTENING.md). Produktquellen `359f73c`. Explizite Materialwahl statt Änderung des Variation-Parameters; tatsächliche Eignungs-/Inhalts-/MIDI-Prüfung auf instanzeigenem Hilfsthread, feste musikalische Übernahme, achtstufiger Entscheidungsverlauf ohne Zurückspulen. XYZ und natürliche Entwicklung bleiben maßgeblich. Alle bisherigen Quellen erhalten; Experten-Variation bleibt hinter „…“, weil vollständiger Ersatz noch nicht nachgewiesen ist.

736/736 unveränderte Note-/CC-Vergleiche ohne neue Bedienung und 24/24 kontinuierliche 64-Takt-A/B-Paare mit tatsächlichen Unterschieden. Windows 84/84, pluginval8 und Paketprüfung; Linux Kern 80/80 ASan/UBSan und tatsächlicher Prozessor 26/26 Release + 26/26 ASan/UBSan vollständig bestanden. Inventare/XML auf Auslassungen geprüft. Keine musikalische Hörabnahme behaupten. Keine Implementierung der anschließenden intelligenten Abwechslung, von Harmony Lock, Präsenz, Merken, Custom oder Remote. Nach technischer Übergabe Entwicklungsstopp zur Anwender-Hörabnahme.

## Auftrag 06A – automatische Erschließung, abgesicherter Zwischenstand

[Umsetzung und Grenzen](IMPLEMENTATION_06A.md), [verbindlicher Auftrag](auftrag06A/REQUEST.md), [Anwenderergänzung und Klarstellung](auftrag06A/USER_SUPPLEMENT.md), [Materialbefunde](auftrag06A/MATERIAL_ANALYSIS.md), [CPU-Messungen](auftrag06A/PERFORMANCE.md), [MIDI-Höranleitung](auftrag06A/MIDI_LISTENING.md). Musikalischer Kern `110c378`, abschließende reine GUI-Korrektur `1182adf`; endgültige Prüfzuordnung in [QUALIFICATION.json](auftrag06A/QUALIFICATION.json).

Gemeinsame automatische Auswahl verwendet tatsächliche gehörte kanonische Materialbeiträge und eine begrenzte Nutzungsgeschichte statt einer rotierenden globalen Variation. Eignungsräume und Profilgewichte bleiben, bestehende musikalische Grenzen, Sequencerlebensdauern und Originalmotive werden respektiert. Kleine passende XYZ-Bewegungen können eine explizite Idee behalten. BACK verlangt weiterhin gültige tatsächliche Materialzulassung, aber keinen neuen kurzfristigen hörbaren Unterschied. ALT behält seinen Unterscheidbarkeitsnachweis. SPIELART zeigt Status im vorhandenen Platz; laufender GUI-Timer aktualisiert Status und ZURÜCK.

Vollständige Ablösung von VARIATION/ABWECHSLUNG **noch offen**: harmonische Auswahlbreite, bestimmte Ausführungs-/Voicing-/Linien-/Hookentscheidungen und begründete Ablösung etablierter Motivoriginale sind noch nicht vollständig autonom ersetzt. Deshalb vorläufige Diagnose-/Expertenzugriffe erhalten. Sie sind keine Dauerlösung: Nach erfolgreicher musikalischer Ablösung beide einschließlich versteckter nummerierter Wahl vollständig aus der GUI entfernen. ABWECHSLUNG-Fläche für spätere PRÄSENZ reserviert, noch keine Implementierung. Der zufällige 8-%-Momentanwert ist ausdrücklich keine Präferenz und kein Optimierungsziel; keine weiteren Sonderuntersuchungen dazu.

Keine allgemeine Form-/Orchestrierungsengine und keine konstante Sucharbeit im normalen Ablauf. Bereits bekannte, teils nicht reproduzierbare Verarbeitungsspitzen bleiben ohne harte 64-/128-Sample-Garantie dokumentiert. Die endgültige musikalische Kohärenz und Zurückhaltung muss der Anwender hören; keine Qualitätsabnahme aus Material- oder Notenzahlen ableiten. Keine Umsetzung von Harmony Lock, Präsenz, Expression, Merken, Custom Builder oder Remote. Nach technischer Übergabe Entwicklungsstopp zur Hörabnahme.

06A ist nach dem geänderten Entwicklungsrhythmus abgeschlossen: unveränderter musikalischer Kern84/84 ASan/UBSan; finaler Prozessor26/26 regulär+26/26 ASan/UBSan; lokal26/26 und LinuxVST3; Windows88/88, pluginval8 und Paketprüfung. Wiederholung des unveränderten Kerns nach42/42 fertigen Fällen auf ausdrückliche neue Vorgabe beendet, nicht als vollständiger zusätzlicher Erfolg gezählt. Prüfmanifest und Windows-Link inauftrag06A. Die vollständige musikalische Ablösung der bisherigen Bedienregler bleibt Gegenstand von06B, das anschließend ohne weitere Rückfrage beginnt.

## Auftrag 06B – Bedienungsbereinigung und Harmonie halten

[Implementierung und Grenzen](IMPLEMENTATION_06B.md), [verbindlicher Auftrag](auftrag06B/REQUEST.md), [gezielter Prüfstand](auftrag06B/QUALIFICATION.json), [Materialvergleich mit MIDI](auftrag06B/MATERIAL_COMPARISON.md), [Durchgangsvergleich](auftrag06B/PASSING_COMPARISON.md). Implementiert auf `d1808d3`, `ccbc78b`, `a176a34`.

Die verbleibenden normalen Variations-/Abwechslungszugriffe verwenden tatsächlichen harmonischen Kontext, musikalische Position und zweckgetrennte Entscheidungen. Kataloge und Profilgewichte erhalten. Alle 407 stilbezogenen Anker zugänglich, begrenzte reale Produktionsvergleiche aller acht Stile dokumentiert; keine exhaustive Hörabnahme aller Vorlagen behauptet. Originalmotive bleiben bewusst erhalten, keine Motivablösung für bessere Statistiken.

VARIATION, ABWECHSLUNG, Expertenmenü, AUTO/EXPERT und DURCHGÄNGE aus GUI und Host-Parameterliste entfernt. Automatische Durchgänge nur im passenden harmonischen Kontext; HARMONIE HALTEN bindet tatsächliche Folge/Farben/Komponenten mit fortlaufender Zeit und State. ALTERNATIVE und ZURÜCK berücksichtigen die Bindung. Katalog-Tonartwechsel transponiert, eigene Grundtöne bleiben absolut. SPIELART im laufenden Timer; TAKT/SWING/208×208 unverändert. Präsenz-Platz frei, noch keine Präsenz.

Fünf gezielte lokale Gruppen bestanden, einschließlich tatsächlichem Prozessor, Live-/Exportgleichheit, GUI, zwölf Tonarten und Transport-/Blockgrößenprüfungen. Nach geändertem Entwicklungsrhythmus kein neuer vollständiger CI-/Sanitizer-/Windows-Zyklus. Musikalische Hörabnahme und umfassender gemeinsamer Qualifikationsmeilenstein offen. Vorhandenes 06A-Windows-Paket enthält 06B nicht. Keine Folgefunktionen implementiert; anschließend auf nächsten Auftrag warten.

## Auftrag 07 – globaler DICHTE-Regler

Verbindliche Bezeichnung **DICHTE**; PRÄSENZ ist nur noch der historische Arbeitsname älterer Aufträge. [Implementierung](IMPLEMENTATION_07.md), [Prüfstand](auftrag07/QUALIFICATION.json), [MIDI-Vergleiche](auftrag07/MUSICAL_COMPARISON.md). Runtime `9fb16f5`, `1efb03e`, `f54236d`.

0–100 %, neuer Instanzstandard 100 %. Umfang vollständiger musikalischer Einheiten und Rollen unabhängig von XYZ-Energie, Velocity und CC-Werten. Tatsächliche Sequencer-/Gruppen-/Motiv-/Bass-/Arpeggiozyklen, notwendige Harmoniekomponenten und Pedale respektiert. Keine starre Rollenquote oder permanente Rollensperre. Manuelle Entscheidungen und Solo haben Vorrang. Parameter und Projektzustand über APVTS, tatsächliche Live-/Export-Gleichheit geprüft. Exakte ehemalige ABWECHSLUNG-Position, beide Themes; unverändertes quadratisches XYZ-Feld.

Drei abschließende gezielte Gruppen bestanden; bereits bestandene unveränderte GUI-/100-%-ALT-/Lock-Prüfungen wiederverwendet. 32 bytegleiche 100-%-Referenzfälle, 128 echte Dichte-Produktionsfassungen aller acht Stile, maximale Y/Z bei 0 %, vollständige Motive und harmonische Komponenten, Automation/Transport/Blockgrößen/Register/Notenbilanz. Keine vollständigen CI-/Windows-/Sanitizerzyklen oder Installationspakete. Musikalische Hörabnahme weiterhin offen.

Bereit für Auftrag 08 – MERKEN und Custom Style Builder. Noch keine Implementierung dieses Folgeauftrags; Expression, Remote und weitere vorgemerkte Funktionen bleiben unverändert im Fahrplan.


## Vormerkung nach M6.2: ORCHESTRAL COLOURS

Später die musikalische Machbarkeit optionaler Tremolo- und Glissando-Rollen (Harfe und weitere geeignete Instrumente) anhand vorhandenen Materials untersuchen. Seltene dramaturgische Einsätze, keine mechanische Wiederholung. Vorhandene DRUMS auf Kanal10 berücksichtigen;11/12 sind mögliche zusätzliche Ausgänge, keine beschlossene Belegung. [Projektentscheidung und Grenzen](ACCEPTED_REFERENCE_121671b.md). In M6.2 keine Implementierung; ebenso kein Vorgriff auf M6.3 oder M7.
