# STROMSCORE – Musikalische Ursachenanalyse und Wiederherstellung der dynamischen Spielbarkeit

## 1. Ausgangssituation

Bei weiteren praktischen Hörtests mit STROMSCORE 4.0 ist dem Anwender eine unerwünschte musikalische Entwicklung aufgefallen.

Die Veröffentlichung von 4.0 bleibt davon unberührt. Es besteht kein Anlass für einen Release-Stopp, eine Rücknahme der Veröffentlichung oder Änderungen am bestehenden Release.

Die folgenden Untersuchungen dienen der gezielten musikalischen Verbesserung des aktuellen Entwicklungsstands.

## 2. Beobachtungen des Anwenders

- Bewegungen über das XY-Feld führen inzwischen häufig nur noch zu geringen hörbaren Veränderungen.
- Selbst beim Durchfahren großer Bereiche des Feldes bleibt der musikalische Gesamteindruck teilweise nahezu unverändert.
- Auch bei einem eingestellten Wechsel zum nächsten Schlag ist die musikalische Reaktion häufig nicht deutlich genug wahrnehmbar.
- Melodien laufen weiter, obwohl der Anwender eine andere musikalische Situation erzeugen möchte.
- Akkorde und harmonische Strukturen erscheinen zunehmend gleichförmig.
- Zu viele musikalische Elemente beziehungsweise Töne scheinen über Wechsel hinweg erhalten zu bleiben.
- Unterschiedliche Komponisten- und Stilprofile, beispielsweise John Barry und John Williams, klingen subjektiv zunehmend ähnlich.
- Frühere Entwicklungsstände reagierten nach Einschätzung des Anwenders deutlich lebendiger und abwechslungsreicher auf Bewegungen im XY-Feld.
- Das freie musikalische Spielen mit STROMSCORE hat dadurch an Reiz verloren.

Der Anwender versteht und unterstützt grundsätzlich die Absicht hinter den zuletzt eingeführten Mechanismen zur musikalischen Kohärenz, Tonbindung und Kontinuität.

Das tatsächlich hörbare Gesamtergebnis stellt jedoch in wesentlichen Bereichen subjektiv eine Verschlechterung dar.

## 3. Grundsätzliche Zielsetzung

STROMSCORE ist kein autonomer Komponist, der möglichst ungestört ein langfristiges musikalisches Werk entwickeln soll.

Es ist in erster Linie ein interaktiv steuerbares Kompositions- und Underscoring-Werkzeug für Hörspiele, filmische Szenen und das freie musikalische Spielen.

Der Anwender muss jederzeit auf eine veränderte dramaturgische Situation reagieren können.

Wenn beispielsweise eine ruhige Hörspielszene plötzlich in eine bedrohliche Situation übergeht, muss STROMSCORE entsprechend dem eingestellten Wechselraster eine deutlich wahrnehmbare musikalische Veränderung ermöglichen.

Musikalischer Zusammenhang ist erwünscht. Er darf aber nicht auf Kosten folgender Eigenschaften entstehen:

- Dynamische Steuerbarkeit
- Musikalische Abwechslung
- Stilistische Eigenständigkeit
- Harmonische Vielfalt
- Spontaneität
- Experimentierfreude
- Unmittelbar wahrnehmbare Reaktion auf Benutzereingaben

Die bisherige Entwicklung soll nicht pauschal rückgängig gemacht werden.

Vielmehr soll herausgearbeitet werden, welche neuen Mechanismen tatsächlich musikalisch wertvoll sind und welche in ihrer derzeitigen Form zu unerwünschten Nebenwirkungen führen.

## 4. Vollständigen musikalischen Signalweg untersuchen

Untersuche den tatsächlichen Ablauf von der Benutzereingabe bis zur MIDI-Ausgabe:

XY-Position → stilistische und musikalische Zielsetzung → Materialauswahl → Kompositionskern → Harmonieplanung → Stimmführung → Motivik → Tonbindungen → Sequencer → MIDI-Ausgabe.

Identifiziere sämtliche Mechanismen, die eine neue musikalische Absicht:

- Abschwächen
- Verzögern
- Umdeuten
- Durch vorheriges Material überlagern
- Vollständig unterdrücken

Untersuche ausdrücklich auch, ob eine intern korrekt erfolgte Materialänderung am MIDI-Ausgang überhaupt noch deutlich wahrnehmbar ist.

## 5. Kumulative musikalische Stabilisierung untersuchen

Analysiere insbesondere das Zusammenwirken folgender Mechanismen:

- Harmonische Anker
- Harmonische Materialerhaltung
- Akkordauswahl und Auswahlgewichte
- Begrenzte Stimmführung
- Motivgedächtnis
- Motivwiederkehr und Variation
- Melodische Kontinuität
- Automatische Materialentwicklung
- Tonbindungen
- Phasentreue Sequencer
- Wechselraster
- Benutzerprioritäten
- Stilübergreifender Kompositionskern

Prüfe, ob die Kombination mehrerer grundsätzlich sinnvoller Mechanismen zu einer übermäßigen musikalischen Beharrung führt.

Hinterfrage dabei auch die bisherigen Architekturentscheidungen kritisch.

Ein Mechanismus muss nicht allein deshalb erhalten bleiben, weil seine Entwicklung aufwendig war oder seine isolierten technischen Tests erfolgreich sind.

Entscheidend ist seine tatsächliche musikalische Wirkung im Gesamtsystem.

## 6. Tonbindungen differenziert bewerten

Untersuche besonders sorgfältig die zuletzt eingeführten beziehungsweise erweiterten Tonbindungen.

Dabei ist zwischen unterschiedlichen musikalischen Rollen und Funktionen zu unterscheiden:

- Lang gehaltene Flächen
- Kurze Flächen
- Bass
- Arpeggios
- Gegenstimmen
- Melodien
- Tupfer und Akzente
- Rhythmische Sequenzen

Es ist keinesfalls selbstverständlich, dass ein theoretisch möglicher gemeinsamer Ton bei einem Materialwechsel tatsächlich gehalten werden sollte.

Eine erneute Artikulation desselben Tons kann musikalisch durchaus sinnvoll und sogar notwendig sein.

Untersuche insbesondere:

- Ob zu viele Töne gleichzeitig weitergeführt werden.
- Ob Töne über mehrere Wechsel hinweg bestehen bleiben.
- Ob dadurch neue Akkorde und Harmonien weniger deutlich wahrgenommen werden.
- Ob melodische und rhythmische Phrasen zu stark an vorheriges Material gebunden bleiben.
- Ob die Tonbindung bei verschiedenen Rollen unterschiedlich sinnvoll ist.
- Ob autonome musikalische Übergänge und aktive Benutzereingriffe unterschiedlich behandelt werden sollten.
- Ob die physische Möglichkeit einer Tonbindung derzeit mit ihrer musikalischen Sinnhaftigkeit gleichgesetzt wird.

Tonbindungen sollen eine musikalische Gestaltungsmöglichkeit sein, kein grundsätzlich zu maximierendes Optimierungsziel.

## 7. Harmonie und Akkordvielfalt untersuchen

Prüfe ausdrücklich, ob STROMSCORE tatsächlich weniger unterschiedliche Akkorde und harmonische Verläufe erzeugt als frühere Entwicklungsstände.

Unterscheide zwischen:

- Tatsächlich verringerter harmonischer Vielfalt
- Wiederholter Auswahl gleicher Akkorde
- Zu ähnlichen Akkordfolgen
- Zu ähnlichen Voicings
- Übermäßiger Nutzung gemeinsamer Töne
- Fehlender Bassbewegung
- Subjektiver Gleichförmigkeit durch zu wenige Neuanschläge

Untersuche, ob die harmonische Auswahl durch Ankerbildung, Materialerhaltung, Stimmführung oder andere nachgelagerte Mechanismen zunehmend eingeschränkt wird.

Es reicht nicht aus, lediglich festzustellen, dass intern unterschiedliche Akkordbezeichnungen verwendet werden.

Die tatsächlich erzeugte musikalische Wirkung ist entscheidend.

## 8. Reaktionsfähigkeit des XY-Feldes untersuchen

Führe reproduzierbare Untersuchungen mit unterschiedlichen Benutzereingriffen durch:

- Kleine Positionsänderungen
- Mittlere Positionsänderungen
- Große Positionssprünge
- Wechsel zwischen gegenüberliegenden Feldbereichen
- Kontinuierliches Durchfahren des Feldes
- Wiederholte Richtungswechsel
- Stilwechsel
- Unterschiedliche Wechselraster

Ermittle, wann die neue musikalische Absicht intern wirksam wird und wann sie tatsächlich am MIDI-Ausgang umgesetzt wird.

Prüfe insbesondere, ob ältere musikalische Zustände unbeabsichtigt Vorrang vor aktuellen Benutzereingaben erhalten.

Untersuche auch, ob kontinuierliche Bewegungen über das XY-Feld aus technischen oder konzeptionellen Gründen weniger wirksam sind als einzelne Positionssprünge.

Das Ziel ist keine erzwungene musikalische Änderung bei jeder kleinsten Bewegung, sondern eine nachvollziehbare und musikalisch wirksame Steuerbarkeit über das gesamte Feld.

## 9. Stilistische Differenzierung untersuchen

Vergleiche insbesondere John Barry und John Williams, anschließend auch sämtliche übrigen vorhandenen Stilprofile.

Untersuche:

- Unterschiede der ursprünglichen Stildefinitionen.
- Tatsächlich ausgewähltes harmonisches Material.
- Akkordvokabular und Akkordfolgen.
- Melodische Eigenschaften.
- Rhythmische Eigenschaften.
- Registerverteilung und Bassbewegung.
- Charakteristische musikalische Rollenverteilung.
- Auswirkungen des gemeinsamen Kompositionskerns.
- Auswirkungen der nachgelagerten Stabilisierungsmechanismen.

Prüfe, ob stilistische Unterschiede bereits bei der Materialauswahl zu gering sind oder erst im weiteren Verlauf der Verarbeitung eingeebnet werden.

Die umfangreiche bisherige Erforschung der Komponistenprofile soll sich tatsächlich im erzeugten musikalischen Ergebnis widerspiegeln.

## 10. Vergleich mit früheren Entwicklungsständen

Nutze die Git-Historie ausdrücklich als Grundlage der Ursachenforschung.

Untersuche geeignete frühere Entwicklungsstände vor und nach Einführung relevanter Mechanismen.

Berücksichtige insbesondere:

- Einführung und Erweiterung des gemeinsamen Kompositionskerns.
- Änderungen der harmonischen Materialplanung.
- Änderungen der Stimmführung.
- Einführung und Erweiterung der Motivmechanismen.
- Änderungen der automatischen Materialentwicklung.
- Einführung und Erweiterung der Tonbindungen.
- Änderungen der phasentreuen Sequencer.
- Änderungen der Verarbeitung aktiver Benutzereingriffe.

Ermittle möglichst konkret, welche Entwicklungsschritte zur beobachteten Verschlechterung beigetragen haben.

Wenn sinnvoll, einzelne Mechanismen ausschließlich innerhalb kontrollierter Diagnose- und Vergleichstests isolieren oder deaktivieren, um ihre tatsächliche Wirkung beurteilen zu können.

Keine pauschale Rückkehr zu einem älteren Entwicklungsstand.

Ziel ist es, die musikalisch positiven Eigenschaften früherer Versionen mit den tatsächlich sinnvollen Verbesserungen der aktuellen Version zu verbinden.

## 11. Musikalische Unterschiede objektiv erfassen

Verwende mehrere Seeds, verschiedene Feldpositionen und kontrollierte Testbedingungen.

Erfasse unter anderem:

- Akkordidentität und Akkordqualität
- Harmonische Funktionen
- Harmonische Vielfalt
- Tonklassenüberschneidungen
- Bassbewegung
- Registerverteilung
- Anzahl tatsächlich neu angeschlagener Töne
- Anteil weitergeführter Töne
- Dauer weitergeführter Töne
- Melodische Intervallstruktur
- Motividentität
- Rhythmische Veränderung
- Aktivität der einzelnen musikalischen Rollen
- Reaktionszeit auf Benutzereingaben
- Unterschiede zwischen den Stilprofilen

Vergleiche nicht ausschließlich die internen Planungsdaten, sondern insbesondere die tatsächlich erzeugten MIDI-Ereignisse.

Berücksichtige, dass maximale musikalische Veränderung ebenso wenig das Ziel ist wie maximale musikalische Kontinuität.

Die Messungen dienen der Diagnose und dürfen nicht zu neuen starren musikalischen Optimierungszielen führen.

## 12. Angestrebtes musikalisches Verhalten

Als konzeptionelle Orientierung gilt:

**Ohne Benutzereingriff:** Zusammenhängende, abwechslungsreiche und stilistisch eigenständige musikalische Entwicklung.

**Bei kleinen Eingriffen:** Behutsame, musikalisch nachvollziehbare Veränderungen.

**Bei deutlichen Eingriffen:** Entsprechend wahrnehmbare Veränderungen des musikalischen Materials.

**Bei grundlegender Neuorientierung:** Die Möglichkeit eines klaren musikalischen Wechsels innerhalb des gewählten Wechselrasters.

**Bei Stilwechseln:** Wahrnehmbare Unterschiede in der musikalischen Identität.

Diese Orientierung ist nicht als starre Zuordnung zwischen geometrischer Entfernung im XY-Feld und einer mathematisch erzwungenen Anzahl geänderter Noten zu verstehen.

Die musikalische Zielsetzung des jeweiligen Feldbereichs bleibt entscheidend.

## 13. Erwarteter Untersuchungsbericht

Liefere einen fundierten Bericht mit:

1. Nachgewiesenen Ursachen der beobachteten musikalischen Gleichförmigkeit.
2. Beteiligten Mechanismen und konkreten Quellcodestellen.
3. Reproduzierbaren Vergleichsergebnissen.
4. Erkenntnissen aus früheren Entwicklungsständen.
5. Bewertung der tatsächlichen harmonischen Vielfalt.
6. Bewertung der stilistischen Differenzierung.
7. Bewertung der Reaktionsfähigkeit des XY-Feldes.
8. Bewertung der musikalischen Auswirkungen der Tonbindungen.
9. Konkreten, priorisierten Korrekturvorschlägen.
10. Vorschlägen für aussagekräftige musikalische Regressionstests.

Ordne die untersuchten Mechanismen nach Möglichkeit folgenden Kategorien zu:

- Musikalisch sinnvoll und unverändert beibehalten.
- Musikalisch sinnvoll, aber derzeit zu restriktiv oder zu stark gewichtet.
- Nur in bestimmten musikalischen Situationen sinnvoll.
- In der aktuellen Form musikalisch kontraproduktiv und gegebenenfalls zurückzunehmen.

## 14. Weiteres Vorgehen

Zunächst gründliche Ursachenforschung und kontrollierte Vergleichstests durchführen.

Noch keine umfangreichen Produktänderungen, neuen Bedienelemente oder zusätzlichen musikalischen Steuerungsmechanismen implementieren.

Insbesondere nicht versuchen, die Auswirkungen einer übermäßigen Stabilisierung durch eine weitere zusätzliche Systemschicht zu kompensieren.

Nach Vorlage des Untersuchungsberichts wird gemeinsam entschieden, welche bestehenden Mechanismen angepasst, vereinfacht, eingeschränkt oder teilweise zurückgenommen werden.

Anschließend sollen gezielte Änderungen in überschaubaren Schritten mit praktischen Test-Builds und Hörtests erfolgen.

Die Veröffentlichung von STROMSCORE 4.0 bleibt unberührt.

Das eigentliche Ziel dieser Weiterentwicklung ist die Wiederherstellung eines lebendigen, abwechslungsreichen, musikalisch überzeugenden und unmittelbar spielbaren STROMSCORE, mit dem der Anwender gerne experimentiert und arbeitet.