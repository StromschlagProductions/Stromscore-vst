# Profilübergreifende Übergabeprüfung vor M6

M5/c716dd9 ist technisch vorläufig akzeptierte Grundlage, noch nicht vollständig musikalisch abgenommen. Die musikalisch abgenommenen Referenzen einschließlich M4/03d62ff bleiben erhalten. Prüfung auf neuem Branch `develop/musical-morphing-m6`; keine Produktänderung in diesem Untersuchungsschritt.

## Tatsächlich ausgeführte Untersuchung

1215 normale Generatorläufe, je64 Viertel/16Takte (insgesamt19440Takte), D/100BPM/4/4, Seed23, AUTO/Follow, DICHTE100, HM und Motive aktiv, ohne Aufbau/Endszene, Standardkanäle und freie Register. Acht feste Profile und ein gemischtes CUSTOM-Feld aus tatsächlich gehörtem/gemerktem Material aller acht Profile. Keine injizierten Katalog-/Quellenindizes. Langsame und schnelle horizontale/vertikale/diagonale Fahrten, Gegenrichtungen, Sprünge, wiederholte Umkehr sowie statische Kontrollposition; nächster Schlag, Takt und Viertaktraster; Z0/50/100.

Alle neun Ausgänge werden physisch gemessen: Note-ons, komplette Gates, erste/letzte Artikulation, klingende Rollenansprüche im125/1000-Viertel-Abstand und nächste Artikulation nach einem Verdachtsfenster. Quellengebundene tatsächlich vorgesehene Schicht-Gates werden zusätzlich mit den physischen Ansprüchen verglichen. Aktive lange/kurze Partner sind getrennt erfasst; eine stille Kurzrolle bei gehaltenem Langverbraucher ist kein Verlust der musikalischen Bass-/Flächenfunktion. Note-Bilanzen, Überlauf und Audioallokationen sind zusätzliche Sicherheitsprüfungen, keine musikalischen Erfolgskriterien.

[Gesamtergebnisse](handover/RESULTS.zip), [Rohereignisse und Zustandsausschnitte](handover/RAW.zip), [Rollenstatistik](handover/SUMMARY.json). Kein umfassender Linux-/Sanitizer-Zyklus. Diese Messung verwendet den tatsächlichen Generator, noch keinen Nachweis des Studio-One-Klangverhaltens. Swing, Register, Mute/Solo und Transport besitzen bereits die gesicherten M5-/CarrierHandovers-/MaterialHandovers-/RoleReentry-Regressionen; M6 erhält zusätzliche gezielte Plugin-/Exportprüfungen.

## Einzelprüfung der Verdachtsfenster

17 Rollenläufe ergeben74 verdächtige Messpunkte. Sie werden nicht stillschweigend als Fehler oder absichtliche Pause etikettiert: [ursprüngliche Kandidaten](handover/CANDIDATES.json), [vollständige Nachklassifikation](handover/CLASSIFICATION.json), [detaillierte Wiederholungen](handover/DETAILS.zip).

Acht Messpunkte: Eine neue Goldsmith-Schicht wird sehr spät im bestehenden notierten Gate ausgewählt. Beispiel X70%, Y langsam absteigend, Taktwechsel, Z50: LB50 zuletzt bei q8, Freigabe q11,75. Bis einschließlich Snapshotq11,75 ist die bisherige Quelle0 aktiv; erst danach wird JG-B023/92023 vorbereitet. Bei q11,875 sind nur90Ticks des aktuellen notierten Gates übrig, unter der240Tick-Mindestdauer des Instruments. Der vorhandene Wiedereinstieg verwirft diese zu kurze Restnote korrekt. Keine zusätzliche Pause verlängern oder einen unzulässigen Mikroanschlag erzwingen. LF/KF-Kurzreste zeigen denselben Schutz. Die quellengenauen Angaben stehen im Detailbeleg.

66 Messpunkte: Im bisherigen CUSTOM-Pfad endet eine alte vollständige rhythmische Zelle am letzten passenden Zellende vor dem eingestellten Übernahmetermin. Beispiel JG-B011/92011 im Viertaktraster: letzte Anschläge q44/q44,5, Ende des zuletzt vollständig passenden Zyklusq45,5, vereinbarte Materialübernahmeq48. Anschläge einer neuen alten Zelle abq45,5 sind ausdrücklich gesperrt, weil deren vollständiger Zyklus überq48 reichen würde. Die tatsächliche `retireAt`- und `completeCell`-Historie belegt diese Herkunft; das sind keine verpassten Dispatcher-Einsätze. Kürzere angefangene Zellen und melodische Vordergrundfenster besitzen ebenfalls ihre vorhandenen Regeln.

Solche hörbaren Atemräume können bei großen Wechselrastern deutlich sein. Das ist eine musikalische Abwägung der vorhandenen vollständigen Figuren, keine in diesem Test bewiesene technische Übergabestörung. Sie werden transparent ausgewiesen und nicht durch permanente Bass-/Arp-Füllung kaschiert. Ein nächster-Schlag-Wechsel hat einen entsprechend kleineren zeitlichen Übernahmebudgetrahmen. Nicht jede Ruhephase von HM/GS/TU/ST besitzt einen dauerhaften Gateplan; deren Aktivität wird daher gemessen, aber nicht pauschal als Pflichtanschlag assertiert.

Eine zusätzliche Kontrollmessung nach Umsetzung von M6 führt die diagnostischen Planungsabfragen auf einer Zustandskopie aus.1215 Ereignisvergleiche einschließlich CC gegen M5 bleiben identisch; für diese Fallmatrix beeinflusst die ursprüngliche Beobachtung die physische Aufführung nicht. Siehe `regression/OBSERVATION_CONTROL.json` und `ObservationProbe.cpp`. Zeitvergleiche verwenden17 signifikante Stellen, nicht die gerundete normale Tabellenanzeige.

**Ergebnis:** Kein zusätzlicher eindeutig nachgewiesener Programmfehler aus diesen74 Messpunkten; keine spekulative Runtime-Korrektur. Alle physischen Bilanzen bestehen. Das ist kein Beweis, dass jede mögliche Parameter-/Instrumentenkombination musikalisch überzeugt oder alle seltenen Aussetzer ausgeschlossen sind. Es gibt insbesondere keinen Anlass, die bestehenden Instrumenten- oder Ganzzellenschutzprüfungen zu lockern.

## Reproduktion

`HandoverAuditProbe PROFIL WEG WECHSEL Z` erzeugt normale MIDI-Ereignisse und Instrument-/Quellen-/Übergabezutände. PROFIL0–7 sind die festen Stile,8 ist das tatsächlich gemerkte Mischfeld. WEG0–8 sind langsame/statische/sprung-/umkehrbezogene Verläufe,9–14 schnelle Gegenstücke; die konkrete Geometrie steht im Werkzeug. `audit.py PROBE` erzeugt den breiten Beleg, `classify.py PROBE` wiederholt gezielt die17 Kandidaten. Der Test-Friend wird wie bei den bestehenden Ausführungstests ausschließlich offline durch ExecutionFixtures.py ergänzt. Produktdaten und Performer bleiben unverändert.
