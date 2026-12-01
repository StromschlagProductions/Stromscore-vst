# Auftrag 06A – tatsächliche Materialien und natürliche Entwicklung

Referenz `aa93e9c`/`359f73c`; Produkt `110c378`. D,100 BPM,4/4,48 kHz, unbegrenzter Modus ohne Fahrt/Aufbau, Variation1, Abwechslung10%. Hauptmelodie und Dialog aktiviert; Hauptmelodie-Motiv EIN, Dialog-Motiv AUS (freie Dialoglinie). Der tatsächliche Plugin-Prozessor wird separat mit seinen Motivschaltern geprüft; die bereits abgeschlossene Neutral-Einzelbeobachtung ohne Hauptmelodie verwendet ebenfalls freie Dialoglinien. Alle Zahlen beschreiben Generator-MIDI, keine unbekannten externen Patches und keine bestandene musikalische Hörabnahme.

## Vergleichsumfang

- 64 kurze A/B-Paare à8 Takte: je Stil drei feste Innenpositionen, zwei ruhige Randpositionen, langsame/schnelle XYZ-Fahrt und wiederholte Rückkehr zur selben Stimmung.
- 48 lange A/B-Paare à128 Takte: je Stil drei feste Positionen, langsam/schnell und Rückkehr.
- 8 A/B-Paare à64 Takte mit drei ALT- und zwei BACK-Anforderungen.
- Zusätzlich8 A/B-Paare à32 Takte bei 50% Abwechslung.
- 128 Referenzläufe über je 16 Takte:16 Expertenvariationen am mittleren XYZ pro Stil.
- 64 zusätzliche kurze Renderings mit neuem Code im expliziten Diagnosemodus bytegleich zur Referenz. Separater vollständiger736-Fall-Vergleich ebenfalls bytegleich.

Lange XYZ-Fahrten verwenden .5+.43·sin(Phase), Intensität mit0,8rad und Unruhe mit2rad Versatz; Perioden64 beziehungsweise8 Takte. Wiederholtes Anfahren: mittlere Stimmung, achtTakte hohe Stimmung, wieder mittlere Stimmung. Kontrollwerte haben feste10ms-Zeitpunkte, unabhängig von Audioblockgrenzen.

## Tatsächlich beigetragene Inhalte und Spielweisen

Die Vereinigung unten umfasst dieselben sechs128-Takt-Kontexte pro Modus. Inhalt = kanonische Referenz, deren physische Angriffe im jeweiligen Rollenkanal nachgewiesen wurden; kein Beweis, dass jede Note einer Quelle vollständig gespielt wurde. Stock-Figurfamilien besitzen eigene semantische Musterkennungen und werden separat geführt. Unaufgelöste Referenzen zählen ausdrücklich nicht als bekannte Inhaltsvielfalt. Harmonieanker werden nur bei passender Quellen-ID aus demselben kohärenten Beobachtungsframe aufgelöst.

| Stil | Bekannte Beitragsinhalte A/B | Stock-Figurfamilien A/B | Neue Inhalte in B gegenüber A | Geänderte kurze A/B-Paare /8 |
|---|---:|---:|---:|---:|
|Neutral|3/4|22/22|4|6|
|Barry|4/4|12/11|0|4|
|Herrmann|41/46|2/2|8|6|
|Williams|2/3|11/11|3|6|
|Morricone|3/4|5/5|4|6|
|Dark Synth|61/104|6/8|53|7|
|Goldsmith|66/75|2/2|16|6|
|80s Pop-Rock|4/6|22/23|6|3|

Kein Optimierungsziel einer möglichst hohen Zahl. Unterschiedliche neue Entscheidungen können sich auch in weniger verschiedenen Figuren äußern. Stille beziehungsweise unveränderte Ergebnisse in ruhigen oder engen Situationen sind gültig. Konkrete Intervalle, Einsatz- und Dauerwerte stehen in den vollständigen CSV-/MIDI-Dateien; die Rohdaten enthalten auch die tatsächlichen Quellenbeiträge.

## Erschließbarkeit gegenüber den bisherigen16 Variationen

Bewusst enger Vergleich am selben mittleren XYZ: Auto128 Takte gegenüber16 Referenzvariationen je 16 Takte (=256 Takte). Unterschiedliche Laufzeiten und Vorgeschichten erlauben **keine Vollständigkeitsquote**. Die Mengen geben konkrete noch nicht belegte Zugriffe an; sie beweisen keine prinzipielle Nichterreichbarkeit.

| Stil | Auto-Beitragsinhalte | Referenz16-Vereinigung | Davon nicht in Auto-Stichprobe | Stock-Familien Auto/Referenz16 |
|---|---:|---:|---:|---:|
|Neutral|1|16|16|10/10|
|Barry|1|1|0|2/2|
|Herrmann|9|24|16|0/0|
|Williams|1|16|16|5/5|
|Morricone|1|16|16|4/4|
|Dark Synth|32|39|17|1/1|
|Goldsmith|21|21|10|2/2|
|80s Pop-Rock|1|14|14|4/4|

Insbesondere die erste Motivoriginalwahl und manche freien Hook-/Linienmöglichkeiten werden hier nicht vollständig ersetzt. Das bestehende Motivgedächtnis bindet reale Originale und wird nicht für statistische Vielfalt umgeräumt. Deshalb bleiben die alten Expertenzugriffe verfügbar. ABWECHSLUNG bleibt als musikalischer Eignungsbereich erhalten; die125-Punkte-Kandidatenanalyse aus Auftrag02 bei 10/50/100% ist weiterhin gültig, weil Pool und XYZ-Gewichte unverändert sind. Keine größere Kandidatenmenge als Ersatz einer musikalischen Strategie eingeführt.

## Dauer harmonischer Pläne bei statischem XYZ

Diese Tabelle beschreibt ausgewählte **harmonische Planabschnitte**, nicht die vollständige musikalische Identität oder lückenlos gehörte Akkorde. Gleichzeitige Motive, Schichten und Figuren können ihre Lebensdauer über Planwechsel hinweg behalten. Drei feste Innenpositionen, je 128 Takte.

|Stil|Planwechsel A/B (je Position)|Planabschnittsdauer B: Minimum/Median/Maximum in Takten|
|---|---|---|
|Neutral|8/7; 7/4; 0/0|8/16/128|
|Barry|7/7; 5/10; 0/0|8/8/128|
|Herrmann|0/0; 7/5; 0/0|8/24/128|
|Williams|7/8; 7/11; 0/0|8/8/128|
|Morricone|0/0; 0/0; 0/0|128/128/128|
|Dark Synth|7/7; 7/3; 8/8|8/16/56|
|Goldsmith|0/0; 19/25; 0/0|2/4/128|
|80s Pop-Rock|10/9; 0/0; 0/0|8/16/128|

Eine dauerhafte harmonische Stasis kommt weiterhin vor. Normale Wendungs-/Phrasengrenzen bleiben bestehen; es gibt keinen neuen Timer, der nachN Takten eine vollständige Interpretation ersetzt. Die Daten allein beweisen weder subjektive Zusammengehörigkeit noch eine vollständige neue Langform. Rollenfenster, Motivwiederkehr, Schichtzyklen und unabhängige Sequencer bleiben die vorhandenen Entwicklungsverfahren.

## Alternative und Rückkehr

Statisches mittleres XYZ,64 Takte, ALT nach8/16/40 und BACK nach24/48. Reaktionen werden über tatsächliche Übernahmezustände gezählt; keine Mindestquote.

|Stil|ALT A/B angenommen /3|BACK A/B angenommen /2|
|---|---:|---:|
|Neutral|3/3|1/1|
|Barry|3/3|2/2|
|Herrmann|3/3|1/2|
|Williams|3/3|2/2|
|Morricone|3/2|2/2|
|Dark Synth|3/3|1/2|
|Goldsmith|3/3|2/2|
|80s Pop-Rock|2/1|2/1|

A und B enthalten verschiedene natürliche Materialentscheidungen. Die Erfolgszahlen sind deshalb kein isolierter Beweis der BACK-Korrektur. Deren gezielte Annahme-/Ablehnungstests vergleichen denselben gespeicherten Plan: gültig zugelassene Pause/Äquivalenz akzeptiert, unpassende Quellen weiterhin abgelehnt. Die tatsächlichen Pluginprüfungen decken den gemeinsamen neuen Pfad einschließlich State und Live/Export ab.

## Offene musikalische Bewertung

- Keine vollständige Abdeckung aller Stimmen-/Template-Kombinationen nachgewiesen; keine Materialien gelöscht oder allein an ALTERNATIVE gebunden.
- Automatische Themenablösung und vollständige freie Hook-/Voicing-/Liniensteuerung bleiben offen.
- Die bestehende harmonische Phrasenorganisation ist noch keine vollständig eigenständige Identitäts-/Langformentscheidung.
- Ob Wiederverwendungspräferenz und vorhandene Grenzen musikalisch besser zusammenwirken, muss der Anwender hören. Intervall-/Rhythmusfiguren, Quellenbeiträge und Notenbilanzen sind überprüfbare Befunde, keine endgültige Qualitätsnote.

## Entwicklung innerhalb eines statischen Kontexts

Mittleres XYZ .45/.75/.65, 128 Takte, B Automatik. Die Tabelle zählt verschiedene tatsächlich gespielte Zweitaktfiguren je Rolle als Einsatz-/Dauer-/Intervallfolgen. Absolute Registerversetzung und Velocity erzeugen keine neue Figur. Eine Zahl größer eins kann auch aus zulässigen Pausen, Harmonieanpassung und der bestehenden Rollenkoordination entstehen; sie beweist keine neue Themenidentität oder bessere Musik. Diese vorhandene natürliche Entwicklung wurde nicht durch einen neuen periodischen Identitätswechsel ersetzt.

|Stil|LF/KF|LB/KB|AR|GS|HM|
|---|---:|---:|---:|---:|---:|
|Neutral|4/3|1/7|36|5|2|
|Barry|0/4|0/2|26|6|3|
|Herrmann|2/1|2/2|19|4|2|
|Williams|0/22|0/17|56|8|4|
|Morricone|6/0|1/0|28|4|6|
|Dark Synth|4/0|0/19|22|21|6|
|Goldsmith|7/2|2/38|42|3|2|
|80s Pop-Rock|0/8|0/4|30|3|6|

Die Variation entsteht hier weiterhin aus vorhandener Motivwiederkehr/-variation, harmonischer Realisierung, Stock-Figuren, Schichtmodulen und stilabhängigen Perioden. Neu ist die gemeinsame quellbezogene Auswahlpräferenz an diesen Entscheidungen. Noch nicht neu modelliert ist eine übergreifende, stilabhängige vollständige Identitätslebensdauer über mehrere harmonische Vorlagen.
