# Transport: zwei gezielte Zustandskorrekturen

5. Dezember 2026. Grundlage: DEV `89c3a07` und die akzeptierte [Untersuchung](TRANSPORT_BEHAVIOR_AUDIT.md), Dokumentationscommit `e3421f0`. Korrekturcommit: `ded32cc`. Das offizielle Release 4.0 bleibt unverändert.

## Alter harmonischer Eintritt nach Rücksprung

Im bestehenden Wiederanlauf-/Seek-Zweig wird jetzt geprüft, ob das Ziel **vor** `wendungTime` liegt. Nur dann werden der ungültige zukünftige Eintritt und ein gegebenenfalls übersprungener Anfangspräfix verworfen. Die Wendung erhält den bereits vorhandenen absoluten Phrasenbezug des Ziels und `chordBase=0`. Negative Vorlaufpositionen installieren dabei keinen negativen unabhängigen Harmoniezyklus.

Die bisherige harmonische Materialauswahl bleibt bestehen. HARMONIE HALTEN behält dieselbe gebundene Wendung und deren Farben; die konkrete Vorlage definiert weiterhin den ersten Akkord. Ein gültiger Eintritt vor dem Ziel wird nicht neu gesetzt. Die Korrektur startet deshalb weder jede Fortsetzung noch jeden Loop grundsätzlich von vorne.

Das ist eine Reparatur des unzulässigen Zeitankers, **keine Einführung einer neuen Stop-/Resume-Semantik**. Die gewöhnliche positionsbezogene Phrasenrekonstruktion bleibt bis zu einer gesonderten Entscheidung erhalten.

Die ursprünglichen Feldfahrt-/Rücksprungfälle ergeben jetzt:

| Fall | Slot 2 vorher erreicht bei PPQ | Nachher | Vorgesehene Öffnungsdauer |
|---|---:|---:|---:|
| Neutral 1017, Hold EIN | 40 | 8 | 8 Viertel / 2 Takte |
| Williams 40057, Hold EIN | 28 | 8 | 8 Viertel / 2 Takte |
| Carpenter 60033, Hold AUS oder EIN | 32 | 8 | 8 Viertel / 2 Takte |
| Goldsmith 90061, Hold AUS oder EIN | 32 | 8 | 8 Viertel / 2 Takte |

Die nicht betroffenen Neutral-/Williams-Vergleiche ohne Hold erreichen weiterhin PPQ 8. Im Datensatz ist der jeweilige exakte Slotanfang als `chord_start` in 960-PPQ-Ticks gespeichert; der Beobachtungszeitpunkt selbst liegt einen Diagnoseblock später.

## Folgeakkordkontext vor der ersten Ausgabe

`updateNextChord()` verwendet dieselbe vorhandene Bestimmung des Folgeakkords wie zuvor der reguläre Renderer. `chase()` ruft diese unmittelbar nach der Zielharmonie und **vor** Pedal-, Figuren- und gehaltenen Notenausgaben auf. Nach dem begrenzten rhythmischen Rückblick wird der Zielkontext erneut hergestellt, damit keine zuvor besuchte Akkordposition zurückbleibt. Der reguläre Renderer verwendet denselben kleinen Setter.

Es gibt keinen pauschalen Moll-Ersatz, keine neue CC-Kurve, keine Bereichsänderung und keinen zusätzlichen Planungszustand. Die tatsächliche Harmonie liefert Grundton und Typ des nächsten Akkords. Dadurch kann der erste Flächenanschlag seinen Ausdruck nicht mehr aus dem Folgeakkord der vorherigen Aufführung ableiten.

Im ursprünglichen Morricone-Fall EM-H014 stimmen der kalte Einstieg und der Wiederanlauf bei PPQ 5,5 jetzt im vollständigen geprüften Noten-/CC-Ausschnitt überein. Der zuvor abweichende erste CC1 auf Kanal 1 ist **41/41 statt 41/51**. Diese Zahlen gehören zu den damaligen direkten Diagnosebereichen; die individuellen Plugin-Kanalbereiche bleiben unverändert. Die musikalische Bedeutung eines korrekt bestimmten Folgeakkords wird von den bestehenden Ausdrucksregeln ausgewertet.

## Gezielter Nachweis

Die beiden neuen Tests scheitern separat an der unveränderten Referenz: ungültiger Akkordanfang beziehungsweise falscher Folgeakkord. Mit der Korrektur bestehen sie:

- `TransportHarmonyAnchor`: 1.536 tatsächlich entstandene zukünftige Eintritte, alle acht Stile, zwölf Tonarten und 4/4 sowie 3/8, 5/8, 7/8. Warme Sprünge, STOP/PLAY und Hold werden gekreuzt. Nach dem Rücksprung sind Slot, Zeitgrenzen und ursprünglicher Akkordgrundton korrekt; die notierte nächste Akkordgrenze wird erreicht. Zusätzlich: gültige Eintrittsphasen bleiben erhalten, mittiger Einstieg stimmt mit frischem Chase desselben gehaltenen Materials überein, zukünftiger Innenpräfix und negativer Vorlauf.
- `TransportChaseContext`: 768 Kombinationen aus acht Stilen, zwölf Tonarten, vier Taktarten und Swing 0/.6. Kalter Einstieg, zwei absichtlich veraltete Cachewerte und Reset liefern bytegleiche erste Noten-/CC-Fenster und die tatsächliche nächste Harmonie. Der Diagnoseeingriff betrifft nur die Testkopie. Reale Ausgabe und CC-Daten müssen vorhanden sein; bloße Stille gilt nicht als Gleichheitsnachweis.
- Vollständige physische Note-on/off-Zuordnung, Freigabe am STOP und C++-Allokationswächter werden in den neuen Fällen mitgeprüft.
- Bestehende Tests `MaterialHandovers`, `RoleReentry`, `HarmonicResponsiveness`, `MusicalOpening`, `HarmonyLock`, `MusicalExpression`: **6/6 bestanden**. Diese schließen vorhandene Register-/Ownership-, Motiv-/Arp-Koordination, Zeitraster, Blockpartitionen und Rollenwiedereinstiege ein.
- 32 ausgewählte lineare beziehungsweise ununterbrochen fortlaufende Ereignisfenster aus allen acht Stilen besitzen weiterhin dieselben vollständigen Noten-/CC-Fingerprints wie die Referenz. Das ist ein gezielter Vergleich, keine Behauptung bytegleicher Ausgabe für absichtlich korrigierte Seeks.

Die beiden neuen CTest-Prüfungen sind auch in den vorhandenen gezielten Windows-DEV-Workflow aufgenommen. Dessen Inventar enthält künftig 41 statt 39 Prüfungen. Es wurde für diesen Auftrag **kein Windows-/CI-Lauf ausgelöst**.

Der neu gebaute lokale Prozessor besteht zusätzlich **3/3** vorhandene gezielte Tests: `ProcessorMusicalOpening` mit **48** tatsächlichen APVTS-/Live-/Exportfällen, `ProcessorExpression` mit acht echten stilübergreifenden Noten-/CC-/Exportvergleichen sowie `ProcessorRoleReentry`. Zusammen mit den beiden neuen Tests sind **11/11** gezielte Prüfungen bestanden. Nachweis und Rohprotokolle stehen unter [transport-fixes](transport-fixes/VERIFICATION.json). Es wird keine vollständige globale oder Sanitizer-Abnahme behauptet.

## Unverändert und noch nicht entschieden

Keine Änderung an Harmonikdaten, Profilgewichten, Materialentwicklung, Motivverfahren, Rollenreservierungen, manuell gewählten Spielweisen oder MIDI-Ownership. Die musikalische Öffnung und die bisherigen Aussetzer-/Wiedereinstiegskorrekturen bleiben erhalten. Bei einem korrigierten ungültigen Zeitanker ändern sich zwangsläufig die daraus abgeleiteten Akkord-/Figurenzeiten. Bei Chase kann sich der zuvor falsch aus altem Kontext berechnete CC-Einstieg ändern.

STOP startet weiterhin nach dem bisherigen Muster eine neue Szene mit neu aufgebautem regulärem Motivgedächtnis. Ein Wiedereinstieg nach absoluter Phrasenposition wird nicht durch einen allgemeinen Slot-1-Befehl ersetzt. Die weitergehende Änderung ist ausschließlich als [Entscheidungsvorlage](TRANSPORT_SEMANTICS_DECISION.md) ausgearbeitet.

Kein neuer Bedienparameter, keine GUI-Änderung, keine zweite Zeitbasis oder Transportarchitektur. Kein Release, kein Tag und kein neues Installationspaket. Die Korrektur und die Entscheidungsunterlagen werden lokal gesichert; kein Push in diesem Auftrag.
