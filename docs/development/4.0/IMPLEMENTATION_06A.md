# Auftrag 06A – automatische Materialentwicklung

**Als funktionierender Zwischenstand abgeschlossen und gesichert. Keine musikalische Hörabnahme behaupten.** Referenz `aa93e9c` / Produkt05 `359f73c`; Branch `develop/stromscore-4.0`. Produktstand einschließlich GUI-Korrektur: `1182adf`, Source-Baum `b40bf4c8931dd6d97dc89099259a0b312b0c1993`. Musikalischer Kern unverändert gegenüber `110c378`; ausschließlich `PluginEditor.cpp/.h` unterscheiden sich. Die abschließende Buildzuordnung steht in `auftrag06A/QUALIFICATION.json`.

## Umfang und bewusste Grenze

Ein produktiv wirksamer gemeinsamer Auswahlpfad erschließt vorhandene Inhalte unabhängig von einer globalen Variationsnummer. Er benutzt tatsächliche Verwendung, vorhandene Eignungsräume und musikalische Auswahlgrenzen. Es ist **ein abgesicherter Zwischenstand**, kein vollständiger Ersatz aller bisher vermischten Entscheidungen von VARIATION und ABWECHSLUNG und keine neue Form-/Orchestrierungsengine.

Die Untersuchung zeigt, warum eine voreilige Entfernung falsch wäre: Das unveränderte ABWECHSLUNG-Fenster bestimmt, welche harmonischen Nachbarn überhaupt zulässig sind. Die vorhandenen Motivspeicher etablieren und schützen Originale; sie sind keine automatische Verwaltung beliebig vieler wechselnder Themen. Weitere Ausführungs-/Stimmführungs- und spezielle Hookentscheidungen benutzen weiterhin die bisherigen Expertenwerte. Diese Zugriffe und das gesamte Vokabular bleiben erhalten.

## Gemeinsame musikalische Entscheidungen

`MaterialDevelopmentPolicy` in `CompositionPolicy.h` trennt drei kleine Präferenzen: höchstens 18% Wiederverwendungsabschlag für bereits beigetragene Inhalte,1,12-fache Kontinuitätspräferenz der bestehenden passenden Harmonie und deren Bewegungshysterese von0,5 relativ zur besten Stimmungspassung. Keine neue musikalische Erlaubnis entsteht dadurch. Die Künstler verwenden zunächst dieselben Auswahlparameter innerhalb ihrer unveränderten eigenen Strategien und Vokabulare.

`MaterialExperience` hält64 begrenzte Verwendungseinträge je Generator. Das ist eine flüchtige Recency-Geschichte, keine Kataloggrenze; verdrängte Einträge bleiben auswählbar. `AdmissionReceipt` meldet ausschließlich tatsächlich ausgegebene physische Note-ons. Ungültige, gemutete, nur ausgewählte oder durch andere Eigentümer unterdrückte Figuren zählen nicht als verwendet. Mehrere Töne desselben Akkords und Anschläge derselben Figur zählen nicht automatisch als mehrere neue Materialien. Verfasstes Grundmaterial, tatsächliche Verwendung und aktuelle Ausführungsphase bleiben unterschiedliche Dinge.

Die Gewichtung gilt erst **nach** den bisherigen Harmonie-, Domänen-, Register-, Artikulations-, Rollen- und Quellenprüfungen. Nicht benutzte Materialien erhalten keinen Pflichttermin, bereits verwendete bleiben möglich. Der Zufallsanteil arbeitet direkt mit musikalischen Inhaltsreferenzen und dem jeweiligen legitimen Phrasen-/Figurenkontext; keine automatisch wechselnde globale Variationsnummer wird gesetzt.

Harmonische Grundstruktur und Begleitrezepte werden getrennt berücksichtigt. Alias-IDs mit gleichem Inhalt kaufen keinen zusätzlichen Auswahlvorteil. Bei gleicher Harmonie müssen verschiedene verfasste Pad-/Bass-/Arp-Rezepte und Pop-Hook-Grundformen trotzdem unterscheidbar bleiben. Die kanonische Motivquellenkennung ignoriert reine Registerversetzung und unbenutzte Auflösungsfelder; die Identität des gespeicherten **tatsächlich gespielten** Motivs wird dadurch nicht ersetzt.

## Wirksame Verbraucher und ihre Grenzen

| Bereich | Tatsächliche Anbindung | Erhaltene musikalische Bindung |
|---|---|---|
| Harmonie/geliehener Stil | `developmentPick()` bewertet den unveränderten XYZ-/Profil-Kandidatenraum anhand Inhalt, bisherigem harmonischem Beitrag und Kontinuität. | XYZ bleibt vorrangig; eigene Akkordfolgen werden nicht ersetzt. Bestehende Wendungs-/Phrasengrenzen bleiben maßgeblich. |
| Automatischer Bass/ARP | Vorhandene je zwei Standardfiguren eines Begleitrezepts werden inhaltsbezogen gewählt und phrasenweise gecacht. | Keine nach dem ersten Anschlag ständig umspringende Auswahl; manuelle Figuren und bestehende Intensitätsregeln haben Vorrang. |
| Williams-Rhythmus | Bestehende Zweitaktvorlagen werden als ganze Zellen gewählt, einschließlich der vorhandenen Option ohne verfasste Zusatzfigur. | Keine künstliche Mindestaktivität; alte Notation, Instrumentenprüfung und melodische Reservierungen bleiben. |
| Verfasste Motive | Kompatible Williams-/Schichtvorlagen werden ohne Variationsnummer als alleinigen Zugang nach ihren Inhalten gewichtet. Freie Einführungen bekommen eine pro Szene stabile Rhythmus-/Konturwahl. | Gespielte Präfixe und vollständige Originale behalten ihre Provenienz. Keine neue automatische Themenersetzung; Barry nutzt weiterhin seine vorhandene XYZ-Auswahl. |
| Schichtfiguren | Vorhandene Gruppen und einzelne spielbare Quellen benutzen inhaltsbezogene Auswahlpräferenzen. | Koordinierte Gruppen, Perioden, autorisierte Dissonanzen, komponentenbezogene Harmonik und Notenbesitzer unverändert. |
| Unabhängige Sequencer | Eignungsgeprüfte Quellen und Ereignisse verwenden eigene Inhalts-/Kontextschlüssel. Die Quellenrevision hängt im Automatikpfad nicht mehr von der Variationsnummer ab. | Eine passende laufende Sequenz wird nicht wegen neuer statistischer Auswahlchancen ersetzt. Dark-Synth-Bassübergabe und eigene Zykluslängen bleiben. |
| AR-/GS-Paarung | Ein bereits musikalisch geplanter passender Partner kann die vorhandene Komplementfigur bevorzugen. | Kein pauschales Vierfachgewicht für alle Paarquellen, kein „jede dritte Variation“-Zugang und keine Pflicht zur Doppelbesetzung. |

Dies erzeugt **keinen periodischen automatischen ALTERNATIVE-Aufruf** und setzt keine vollständige Interpretation, Szene oder Motivhistorie nach einem festen Zeitintervall zurück. Die bisherigen harmonischen Phrasen-/Wendungsentscheidungen existieren aber weiterhin. Eine vollständige eigenständige Identitätslebensdauer über mehrere unterschiedliche harmonische Vorlagen ist in diesem Zwischenstand noch nicht neu modelliert. Bestehende Motivwiederkehr, Rollenfenster, Williams-Arp-Phrasierung, Herrmann-Module und Dark-Synth-Schichtentwicklung liefern weiterhin die eigentliche zeitliche musikalische Entwicklung.

## XYZ, explizite Entscheidungen und Rückkehr

Die Neuaufnahme einer Alternative benutzt weiterhin den strikten bestehenden Kandidatenraum. Eine bereits übernommene, weiterhin passende Entscheidung darf bei kleinen XYZ-Bewegungen erhalten bleiben; Beibehaltung und Neuaufnahme sind getrennte Bedingungen. Unpassende Harmonik und geänderte harte Benutzerbedingungen verlieren dadurch keinen Schutz. Deutliche Bewegungen lösen weiterhin die bestehenden musikalischen Übergänge aus.

`AlternativeSearch::finishCandidate()` verlangt bei ZURÜCK die tatsächliche Zulassung der gespeicherten Quellen/Materialentscheidung, **keinen zusätzlichen hörbaren Unterschied in zwei Takten**. Eine Pause oder vorübergehend äquivalente natürliche Entwicklung ist kein eigener Rückkehrfehler mehr. Bei ALTERNATIVE bleibt der Nachweis tatsächlich unterschiedlicher musikalischer Ausgabe verbindlich. Keine Lockerung von Register, Harmonie, Monophonie, festen Triggern oder expliziten Benutzervorgaben.

Automatische Entwicklung trägt keine zusätzlichen Benutzerentscheidungen in den achtstufigen Rückkehrverlauf ein. Das Motivgedächtnis wird weder durch die Auswahlgeschichte ersetzt noch beim Durchlaufen neuer Auswahlgrenzen gelöscht.

## Bedienung und Projektzustand

Der tatsächliche Plugin-Prozessor startet mit automatischer Materialentwicklung. Die Kern-`Settings` behalten für eingefrorene Vergleichsprogramme einen ausdrücklichen Diagnosepfad. Beide benutzen denselben Generator, dieselben Planer, Scheduler und Notenbesitzer; keine parallele Legacy-Kompositionsengine.

Im bestehenden „…“-Expertenmenü kann die Automatik oder eine bisherige Variation zum Vergleich gewählt werden. Der Auswahlmodus wird als nichtkreative Projektproperty gespeichert. Es gibt keinen zusätzlichen regulären Regler. Die vorhandene SPIELART-Überschrift zeigt kompakt AUTO/EXPERT beziehungsweise PRÜFT, WARTET, OK oder ein negatives Ergebnis. Aktualisierung und ZURÜCK-Freigabe erfolgen im laufenden GUI-Timer, nicht beim Öffnen der Drum-Ansicht. Vollständige Statusbedeutungen stehen im Tooltip, ohne neues Textfeld. TAKT und SWING bleiben an derselben Stelle. das XYZ-Feld bleibt208 × 208. **ABWECHSLUNG bleibt vorläufig regulär sichtbar**, weil sein harmonischer Eignungsraum noch nicht durch eine belastbar geprüfte autonome Strategie ersetzt ist. Nach erfolgreicher musikalischer Ablösung müssen sowohl ABWECHSLUNG als auch die nummerierte Expertenwahl vollständig aus der GUI entfernt werden; keine versteckte Dauerlösung. Die frei werdende Fläche bleibt für PRÄSENZ vorgemerkt, ohne diesen Regler jetzt zu implementieren.

GUI-/State-/Preview-Übergaben benutzen kohärente Wertkopien einschließlich Auswahlmodus. Wird unmittelbar nach Umschalten in den Expertenmodus gespeichert, darf eine noch nicht aktualisierte Auto-Idee nicht als dessen Zustand mitgespeichert werden. Keine GUI-Abfrage der Engine-Thread-API.

## Technischer und musikalischer Nachweis

Die endgültigen Ergebnisse und Source-/CI-/Paketzuordnung stehen in `auftrag06A/QUALIFICATION.json`. Auf dem musikalischen Stand sind 84/84 eindeutige Kernprüfungen in vier disjunkten ASan-/UBSan-Gruppen und jeweils 26/26 tatsächliche Prozessortests regulär und instrumentiert bestanden; die Inventare/XML wurden auf Auslassungen, Doppelzählung und übersprungene Fälle abgeglichen. Der nachgereichte GUI-Stand besteht lokal erneut alle 26 Prozessortests und den Linux-VST3-Build sowie in CI 26/26 reguläre und 26/26 ASan-/UBSan-Prozessortests. Windows88/88, pluginval Strictness8 und Paketprüfung sind bestanden. Die neue Anwenderentscheidung bündelt Vollprüfungen künftig an ausdrücklich beauftragten Meilensteinen. Deshalb wurden die zwei letzten redundanten Kernvergleiche des Wiederholungslaufs beendet; dessen bereits bestandene42/42 Kerntests sind dokumentiert, aber keine84/84-Vollwiederholung behauptet. Der unveränderte musikalische Kern bleibt durch den vorherigen vollständigen84/84-Lauf abgedeckt.

Die neuen Kern-/Alternativegruppen und tatsächlichen Prozessortests umfassen unabhängige Instanzen, State-Moduswechsel, Transport, ungerade Takte, zwölf Transpositionen, Mute/manuelle Muster/Follow/Register/geteilte Kanäle und Live-/Export-Gleichheit. Ein zusätzlicher Test vergleicht denselben tatsächlichen Ausgangszustand mit und ohne gespeicherte Nutzungsgeschichte und weist einen Einfluss auf spätere zulässige Materialwahl nach. Zwei bewusst auf einen alten Variationshash beziehungsweise `pick()` fixierte Prozessortestfälle laufen ausdrücklich im Diagnosemodus; ihre harten Assertions bleiben. Andere tatsächliche Prozessortests prüfen standardmäßig die neue Automatik. Die GUI-Prüfung lässt den echten Message-Loop laufen und prüft neun Statuszustände, Verlauf und AUTO/EXPERT in beiden Themes ohne Öffnen der Drum-Ansicht.

Die musikalischen Renderings vergleichen konservative 10% Abwechslung mit der Referenz, zusätzlich50%, kurze8-Takt-Verläufe und128-Takt-Langläufe, statische Positionen, langsame/schnelle Bewegungen und erneutes Anfahren einer Stimmung. Tatsächlich beigetragene Quelleninhalte, vollständige physische MIDI-Ereignisse und gespielte Intervall-/Einsatz-/Dauerfiguren werden getrennt von ausgewählten Harmonie-IDs ausgewertet. Fehlende Inhaltsauflösungen werden nicht als zusätzliche Vielfalt verkauft. Die Erschließbarkeit der16 Expertenvariationen wird gesondert geprüft; keine Vollständigkeitsbehauptung aus mehr MIDI-Prüfsummen oder Noten.

Performance: gleiche Compileroptionen `-O2 -DNDEBUG`, wiederholte sequenzielle Messungen bei 48 kHz und64/128/256/512/1024 Samples, statische und schnelle Verläufe, zusätzliche128-Takt-Läufe sowie manuelle Vergleichsfälle mit exakt gleichem MIDI. Keine automatische Proberender-Suche im Audiothread oder periodisch ausgelösten Hintergrundsuchen. Einzelne teils nicht reproduzierbare Spitzen treten auch in05 auf; daraus keine kausale Optimierungs- oder harte Echtzeitgarantie ableiten. Rohwerte und zusätzliche Einordnung werden separat dokumentiert. Keine allgemeine Performance-Komplettüberarbeitung in diesem Auftrag.

## Verbleibende Aufgaben bis zur vollständigen Reglerablösung

Konkrete Verbraucher und ihre noch offenen Entscheidungen: [REMAINING_ACCESS.md](auftrag06A/REMAINING_ACCESS.md).

1. Eigenständige musikalische Kriterien für harmonische Auswahlbreite und langfristige Kontinuität anhand der Hörbeispiele bestimmen; nicht einfach einen größeren oder festen Kandidatenraum einsetzen.
2. Noch variantenbezogene Ausführungs-/Voicing-/Linienentscheidungen und spezielle freie Pop-Hook-Zugriffe vollständig erfassen und ohne Verlust gezielter Möglichkeiten ersetzen.
3. Für neue Motivoriginale nach bereits etablierter Einführung eine eigene musikalische Begründung entwickeln. Aktuell bleiben Originale bewusst geschützt; weder Zwangsrotation noch eine neue allgemeine Themenverwaltung einführen.
4. Die verschiedenen stilistischen Arten von Stasis und Entwicklung weiter praktisch abnehmen. Materialvielfalt, Harmonieplan-Wechsel und hörbare Kohärenz sind unterschiedliche Abnahmegrößen.

Keine Umsetzung von Harmony Lock, Präsenz, Expression, Merken, Custom Builder oder Remote. Kein Release/Tag; Version4.0 DEV. Nach Abschlusscommit und Push folgt der ausdrücklich erteilte Auftrag06B. Der [neue Entwicklungsrhythmus](DEVELOPMENT_RHYTHM.md) ersetzt frühere obligatorische Vollprüfungs-/Buildvorgaben.

## Verbindliche Bedienziel-Klarstellung

Die spätere vollständige Entfernung von ABWECHSLUNG und nummerierter Expertenwahl bleibt das Ziel. Beide sind im jetzigen Zwischenstand nicht vollständig musikalisch ersetzt, deshalb noch vorläufig zugänglich. Dies ist ausdrücklich keine geplante versteckte Dauerbedienebene. Die heutige Abwechslungsfläche ist für PRÄSENZ reserviert, ohne Implementierung dieses Folgeauftrags.

Der zwischendurch genannte Wert 8 % war laut Anwender zufällig. Keine Auswahlpolicy, Gewichtung oder musikalische Logik wurde daran angepasst. Schon abgeschlossene Renderings wurden lediglich archiviert; weitere Sonderuntersuchungen beendet. Die Hauptbefunde beruhen auf mehreren Stimmungen und Verläufen aller acht Stile, nicht auf einer Optimierung dieses Einzelwerts.

## Gesicherter Download und Prüfstand

[Windows4.0DEV aus1182adf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46689509119/artifacts/15511967244). Inneres Paket `Stromscore-v4.0-Windows-VST3.zip`, SHA-256 `957849feeb1f3236081ad0ab40e13e36fd443a1e95b81511b8ec2ec02b681df7`. Bereits vorhandener geprüfter Build, kein Release oder Tag. [MIDI-Hörpaket](auftrag06A/analysis/DEVELOPMENT_AB_MIDI.zip), [Materialbefunde](auftrag06A/MATERIAL_ANALYSIS.md), [Performance](auftrag06A/PERFORMANCE.md), [konkret verbleibende Zugriffe](auftrag06A/REMAINING_ACCESS.md).
