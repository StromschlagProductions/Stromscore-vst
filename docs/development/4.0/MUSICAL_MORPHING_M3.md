# M3 – Barry-Feld: schrittweise organische Erweiterung

## Verbindliche Grundlage

Der Anwender akzeptiert M1/M2 nach ihren erfolgreichen technischen Prüfungen als vorläufige Entwicklungsbasis. Eine separate praktische Hörabnahme von M2 wird zurückgestellt. **Dies ist keine musikalische Hörfreigabe von M2.** Die positiv gehörte Referenz bleibt `3c1ced0`; der geprüfte M2-Testbuild `1930d5d` wird zusätzlich vollständig unter `accepted/musical-morphing-1930d5d/` archiviert. Beide Referenzen bleiben unverändert. V9 und Rhythmuscache-Korrektur bleiben enthalten, V11 ausgeschlossen.

## Interne Schritte

1. Vorhandene Farbstimmenfamilie auf zeitlich deckungsgleiche Akkordfelder erweitern: Schluss-Terzumfärbung H10/H36, heller Add9-/Maj7-/♯11-Bereich. Nicht veränderte Felder und gemeinsame physische Töne erhalten. Keine unautorisierte Zwischenfarbe.
2. Vorhandene AUTO-Performer für passende Artikulations-/Texturentwicklungen im mittleren und intensiven Barry-Bereich verwenden. Kein zweiter Notenproduzent. Manuelle Eingriffe behalten Vorrang; neue reine Farbwege übernehmen nicht automatisch den Bass.
3. Normale Feldwege, Umkehr und Sprünge bei UNRUHE 0/50/100 gegen Nichtstun, M2 und die gehörten Referenzwege messen. Gute reguläre Wechsel erhalten. Erst nach substanzieller Abdeckung gemeinsamer Windows-DEV-Hörbuild.

Andere Stile und CUSTOM bleiben unverändert; keine Bedienelemente, zusätzlichen Wartefenster oder neue Materialerhaltung. Noch keine endgültige neue musikalische Qualitätsaussage ohne Anwenderhörtest.

## M3.1 – Feldbezogene Farbentwicklung

Die bestehende `colour_voice`-Operation trägt jetzt eine offline aus den tatsächlichen Quellen abgeleitete Slotmaske. Alle beteiligten Felder müssen denselben Grundton, Bass und dieselbe Dauer haben; unveränderte Felder werden nicht überschrieben. H10/H36 färbt ausschließlich die letzte Terz um. Hinzu kommen H03/H04 (None gegen große Septime, ausdrücklich nächste Lage statt erfundener Zwischencluster) und H04/H42 (♯11 hinzufügen/zurücknehmen). Dafür werden keine neuen Akkordtypen oder Katalogeinträge angelegt.

Die Zusatzangabe `guide_motion` unterscheidet schrittweise Führung, ausdrücklich zugelassene nächstliegende Farbtonbewegung und das Hinzufügen/Entfernen einer Farbe. Die vorhandene Stimmführung bleibt zuständig. Neue reine Farbwege reservieren keinen Bass; die frühere F1-Haltebassentscheidung bleibt allein für die gehörte Referenzfamilie erhalten. Bei einem tatsächlich anders strukturierten eintretenden Verlauf wird der vorhandene kontextuelle Harmonieeintritt benutzt; deckungsgleiche Felder behalten ihre Phase. Kein kopierter Slotindex.

35 Datenprüfungen, zwölf Tonarten für das tatsächliche Schlussfeld, drei neue Farbwege bei Z0/50/100 und Umkehr/Sprüngen/Blöcken64–1024 sowie Notenbilanz und manueller Bass bestehen. Die bisherigen vollständigen Prototypprüfungen bestehen weiterhin. **108 vollständige Referenz-/reguläre Kontrollströme einschließlich CC über zwölf Tonarten sind exakt gleich zum unabhängig erhaltenen M2-Renderer.** Nachweise unter `morph-m3/step1/`. Neue musikalische Qualität bleibt bis zur gemeinsamen Hörabnahme vorläufig.
