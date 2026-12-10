# Begrenzter N02-Versuch – verworfen

**Ergebnis: keine Übernahmeempfehlung.** Der Patch N02A entfernt die23 beabsichtigten Ersatzanschläge, verändert aber in einer bestehenden Barry-Referenz spätere CC-Dynamikkurven. Das genügt nicht dem geforderten musikalischen Bestandsschutz. Der Laufzeitpatch wurde vollständig zurückgenommen. Der Kopf dieses experimentellen Branches enthält wieder exakt die Source von a2358685.

Branch: `experiment/musical-painter-4.1-n02`, Grundlage a065c6ba. Testpflege liegt unabhängig auf `maintenance/musical-painter-4.1-test-oracles` (Commit73aaafab). Der aktuelle4.1-Produktbranch, installierbare Build, GUI und Version wurden nicht verändert. Kein Windows-/Plugin-Build.

## Eng begrenzte Hypothese N02A

In einer normalen unbegrenzten Aufführung ohne Aufbau und ohne Szenenende lässt sich der bereits vorhandene Hysterese-Abschaltentscheid desselben Termins vor einer harmonischen Ersatzartikulation lesend berücksichtigen. Dazu verwendete der Versuch einen kleinen gemeinsamen reinen Helfer für die **unveränderten** bestehenden Freigabebedingungen. Nur im Ersatzpfad wurde der ohnehin unzulässige alte Ton entfernt, aber kein neuer für die im gleichen Termin endende Rolle erzeugt.

Keine Veränderung der normalen `noteOn`-Zulassung, kein Eingriff in `dialogueMayLead`/N01, keine neue Schwelle, kein neues Zeitmodell, keine globale Umordnung und kein nachträglicher MIDI-Filter. Aufbau und begrenzte Szenen waren ausdrücklich aus dem Versuch ausgenommen, damit keine weiterklingende Ein-/Ausblendung mit einer sofort endenden Rolle verwechselt wird.

Der Quellversuch umfasste15 zusätzliche Zeilen und die Wiederverwendung einer bestehenden Bedingung; er ist ausschließlich als [REJECTED_N02A.patch](REJECTED_N02A.patch) dokumentiert. **Nicht anwenden oder als freigegebenen Fix übernehmen.** [Prüfsumme und Reproduktion der tatsächlich gemessenen privaten Header](REJECTED_PATCH_CHECK.json).

## Prüfung gegen vorhandene Referenzen

Alle13 tatsächlichen Aufnahmen mit den23 N02-Vorkommen wurden wiederverwendet, einschließlich statischer/manueller Einstellungen, fehlender Hauptmelodie und Fortsetzen/Neustart. Die bestehenden CoreTrace-Settings und Zeitschritte wurden unverändert für eine eingefrorene a2358685-Basis und den Kandidaten verwendet. Beide Konsolenproben wurden gleich kompiliert. Es wurde kein Plugin neu gebaut.

Die vollständigen **geordneten Notenströme der Basis entsprechen13/13 den bereits archivierten tatsächlichen Prozessoraufnahmen**. Das ist keine bloße Zählstatistik. Der eigenständige Generator führt nicht die nachgelagerten Processor-Sicherheitscontroller aus; deshalb wird eine ungeprüfte vollständige Bytegleichheit seiner Rohdatei mit dem Plugin nicht behauptet. Insbesondere fehlen im Gegenbeispiel nur die neun CC123-All-Notes-Off-Meldungen des Processors am Stop. Sämtliche eigentlichen Noten- und musikalischen CC-Ereignisse der Basis stimmen in diesem Gegenbeispiel geordnet vollständig mit dem wirklichen Prozessorverlauf überein. Kein Originalmitschnitt wurde dafür verändert. [Paritätsdaten](screen/ACTUAL_PARITY.json).

- Alle23 N02-Note-on/off-Paare entfallen.
- Alle übrigen Note-ons, Velocities und Notenenden in diesen13 Verläufen bleiben unverändert.
-12/13 Verläufe besitzen bis auf die erwarteten Paare dieselben Ereignisse mit identischen Zeitpunkten und Werten.
- Der zusätzlich strenge Vergleich der vollständigen Ereignisreihenfolge besteht nur6/13: in sechs weiteren Fällen ändert sich die Reihenfolge gleichzeitiger CC-/Notenereignisse. Die Reihenfolge der regulären Noten untereinander bleibt in allen13 Fällen erhalten. Auch diese Umordnungen werden nicht als Bytegleichheit ausgegeben.
- **Ein Barry-Verlauf verletzt die CC-Neutralität:**82 entfallene und91 hinzugekommene CC-Ereignisse auf dem Hauptmelodiekanal9. Es handelt sich nicht um eine zusätzliche Notenkorrektur oder geänderte Nutzereinstellung.

[Alle Vergleichsdifferenzen](screen/RESULTS.json), [Verdikt](screen/VERDICT.json), [Befehle/Binärprüfsummen](screen/BUILD.json), [Quellheaderprüfsummen beider Proben](screen/CANDIDATE_SOURCE.json). Die komprimierten vollständigen Vorher-/Nachher-Dateien liegen im selben Verzeichnis.

## Konkretes Gegenbeispiel

Fall `reference-s1-p8-z0-seed23-b64-j0`: John Barry, Seed23,64Takte, 100BPM/48kHz,256Samples, UNRUHE0, vorhandener XY-Sprungpfad. Unter anderem entfällt der HM-Phantomanschlag bei q92 / Sample2649600. Bei einem **späteren regulären Einsatz** q104 / Sample2995200 erklingt in beiden Fassungen unverändert A3 (MIDI69), Velocity78. Die aktuelle echte Prozessoraufnahme und die eingefrorene Basis liefern dort auf Kanal9 CC1=104, der Kandidat CC1=89. CC11 ist an genau diesem Zeitpunkt in beiden Fassungen101; sein späterer Verlauf weicht ebenfalls ab.

[Direkt belegter MIDI-/CC-Ausschnitt](screen/CC_COUNTEREXAMPLE.json). Es geht folglich nicht nur um das Verschwinden einer nicht klingenden Note oder eine unwichtige Messabweichung am gleichen Sample. Der spätere musikalische Ausdruck ist verändert.

## Ursache und Bewertung

Die bisherige Ersatzartikulation ist intern nicht wirkungslos: `noteOn` aktualisiert die vorhandene `ExpressionGesture` über `attack`, einschließlich Noten-/Phrasenbezug, Verbindung und Artikulationszustand. `cut` gibt den Anspruch frei, setzt diese musikalische Erfahrung aber nicht pauschal zurück. Das bloße Vermeiden des Anschlags verändert damit den Eingangszustand späterer Ausdrucksplanung, obwohl die regulären Tonhöhen und Notenzeiten hier gleich bleiben.

Zusätzlich hängt die vorhandene Ausgabeordnung von CC gegenüber Anschlägen davon ab, welche tatsächlichen Note-on-Ereignisse am selben Offset vorliegen (`orderExpressionAtAttacks`). Deshalb kann schon das Weglassen einer Ersatzattacke die Reihenfolge gleicher Zeitpunkte verändern, ohne andere Ereigniswerte zu ändern. Es wird keine neue Ausgabeordnung zur Kompensation implementiert.

Diese vorhandene Kopplung erklärt die konkrete Nebenwirkungsfläche. Nicht behauptet wird, jede einzelne interne Referenzkurvenwahl im abweichenden Folgeabschnitt separat isoliert zu haben. Der gemessene CC-Gegenbeweis reicht bereits zur Ablehnung. Es wird keine künstliche Phantom-Ausdrucksgeste, keine zusätzliche Rücksetzung und keine andere Kompensationslogik eingebaut, um den kleinen Notenpatch nachträglich passend zu machen.

## N01 und U01

N01 wurde nicht bearbeitet; der Versuch enthielt keinerlei Änderung der Dialogentscheidung oder ihrer Ausführungsreihenfolge. Die regulären Notendifferenzen der geprüften13 Fälle beschränken sich exakt auf die N02-Paare. Nach Rücknahme ist die vollständige Produkt-Source wieder a2358685; die248 N01-Ereignisse bleiben ohnehin unverändert.

Der vollständige Goldsmith-U01-Kontrollverlauf `unavailable-s6-z0-p9` wurde zusätzlich gegen Basis und Kandidat ausgeführt, einschließlich q76 und Folgeblock: **vollständige Core-MIDI-/CC-Ausgabe identisch**, keine zusätzliche LF-Artikulation. Die Basisnoten entsprechen der tatsächlichen Prozessoraufnahme. [Kontrollbeleg](screen/GOLDSMITH_CONTROL.json). Dieser einzelne bestandene Ausschlusstest hebt die nachgewiesene Barry-CC-Abweichung nicht auf.

## Abschluss und bewusste Grenze

Der Versuch wird verworfen. **Kein Runtime-Patch wird zur Übernahme empfohlen.** Die23 N02-Vorkommen bleiben im gültigen4.1-Stand erhalten, ebenso die zurückgestellten248 N01-Vorkommen. Es gibt keine nachträgliche MIDI-Unterdrückung und keine Mindestnotendauer.

Nach dem konkreten Gegenbeispiel wurde keine vollständige1.649-Fälle-Neuabnahme, kein Windows-Build und keine neue Paketprüfung erzwungen. Sie könnten den gescheiterten Neutralitätsnachweis dieses Kandidaten nicht ersetzen. Der gewonnene Nachweis und der verworfene Patch bleiben separat erhalten; Source/Data/GUI/Version des Produktstands und der installierbare Build sind unverändert.

## Reproduktion des verworfenen Versuchs

`python3 docs/research/musical-painter-restfehler-4.1/followup/n02_screen.py` materialisiert a2358685 in privaten Headerverzeichnissen, wendet den archivierten Patch **nur dort** an und prüft die13 Referenzfälle. Er verändert den Git-Arbeitsbaum nicht. Die zusätzlichen U01-/Paritäts-/CC-Ausschnitte und das gespeicherte Verdikt sind archivierte Prüfnachweise; ein kompletter Pluginaufbau ist nicht erforderlich.
