# Material- und Übernahmeauswertung Auftrag 05

Drei feste XYZ-Punkte je Stil: (0,20 / 0,40 / 0,30), (0,45 / 0,75 / 0,65), (0,80 / 0,90 / 0,90). D, 100 BPM, 4/4, 64 Takte, Variation 3, Abwechslung 0,60, Hauptmelodie EIN. Nullbasierte Taktpositionen. ALT bei 8/16/40, ZURÜCK bei 24/48. Keine erzwungenen Quellen.

## Tatsächlich ausgeführte Entscheidungen

| Stil | ALT übernommen / 9 | Zurück übernommen / 6 | Übernahme nach Anforderung (Takte) | Unterschiedliche A/B-Paare / 3 |
|---|---:|---:|---|---:|
| Neutral | 8 | 6 | 1.00–1.00 | 3 |
| Barry | 9 | 5 | 1.00–1.00 | 3 |
| Herrmann | 9 | 2 | 1.00–2.00 | 3 |
| Williams | 9 | 6 | 1.00–1.00 | 3 |
| Morricone | 9 | 6 | 1.00–1.00 | 3 |
| DarkSynth | 9 | 3 | 2.00–2.00 | 3 |
| Goldsmith | 9 | 4 | 1.00–2.00 | 3 |
| PopRock80s | 9 | 4 | 1.00–1.00 | 3 |

Die angenommenen Entscheidungen enthalten jeweils einen strukturellen Materialunterschied **und** einen tatsächlich unterschiedlichen physischen Notenverlauf im zweitaktigen Prüfzeitfenster. Ablehnungen bleiben Ablehnungen; keine künstliche Erfolgsquote. Eine Rückkehr kann an neuer Harmonik, nicht mehr geeigneter Quelle oder fehlendem tatsächlich unterschiedlichen Einsatz scheitern. Verlauf wird dann nicht verbraucht.

Von zwölf abgelehnten Rückkehranfragen scheitern drei ausschließlich an der tatsächlichen Materialzulassung, fünf zusätzlich am hörbaren Unterschied und vier ausschließlich am hörbaren Unterschied im Prüfzeitfenster. Die jüngste Identität darf bei ZURÜCK wiederverwendet werden; ein „bereits besucht“-Fingerprint ist hier kein Ablehnungsgrund. Auch eine zur aktuellen natürlichen Entwicklung vorübergehend äquivalente oder erst später unterschiedliche Rückkehr wird wegen des begrenzten Nachweisfensters nicht als hörbarer Erfolg ausgegeben. Das ist eine konkrete Grenze dieser ersten Umsetzung, keine Behauptung, alle zwölf früheren Ideen seien grundsätzlich musikalisch unmöglich.

## Erschließbarkeit gegenüber Experten-Variation

Vergleich tatsächlicher Quelleninhalte je Rolle, nicht bloß Quell-IDs oder Gesamt-MIDI-Prüfsummen. A und B vereinen drei XYZ-Punkte, Experten-Spalte vereint 16 Variationen **nur am mittleren Punkt**. 64 Takte je Lauf. Daher keine prozentuale Vollständigkeits-/Überlegenheitsaussage aus den Anzahlen ableiten. Momentaufnahmen an Taktgrenzen sind eine Untergrenze und können kurze zwischenzeitliche Figuren übersehen.

| Stil | Reale Inhaltsreferenzen A / B | B zusätzlich zu A | Experten-Inhalte nicht in B-Stichprobe | Stock-Figurfamilien B / Experten | Unaufgelöste Referenzen in B* |
|---|---:|---:|---:|---:|---:|
| Neutral | 3 / 3 | 0 | 15 | 13 / 10 | 4 |
| Barry | 3 / 3 | 0 | 0 | 8 / 2 | 9 |
| Herrmann | 31 / 35 | 6 | 15 | 0 / 0 | 12 |
| Williams | 3 / 3 | 0 | 15 | 9 / 8 | 13 |
| Morricone | 3 / 3 | 0 | 15 | 5 / 4 | 4 |
| DarkSynth | 27 / 32 | 7 | 28 | 3 / 1 | 8 |
| Goldsmith | 31 / 28 | 5 | 15 | 2 / 2 | 7 |
| PopRock80s | 3 / 3 | 0 | 15 | 16 / 16 | 5 |

*Unaufgelöste Referenzen werden ausdrücklich **nicht** als erwiesene musikalische Inhaltsunterschiede gezählt. Stock-Figurfamilien besitzen eigene Musterkennungen, aber keinen vollständigen notenbezogenen Inhaltsfingerabdruck. Geplante Harmonieinhalte sind in den JSON-Daten separat ausgewiesen und nicht automatisch als gehört gezählt.

ALTERNATIVE erschließt vorhandene Harmoniewahlen, automatische Begleitfiguren, koordinierte Gruppen und geeignete Schicht-/Sequencerquellen. Die Struktur- und tatsächliche MIDI-Prüfung verhindert einen bloß kosmetischen Wechsel. Sie garantiert keine vollständige Ersetzung aller Entscheidungen der 16 Variationen. Besonders gespeicherte Originalmotive werden bewusst nicht durch eine neue alternative Motividentität ersetzt. **Deshalb bleibt die Experten-Variation erhalten.** Kein vorhandenes Vokabular wurde gelöscht oder exklusiv an den Button gebunden. Ohne Bedienung bleiben Auswahl und natürliche Entwicklung bytegleich; die automatische Vielfalterschließung ist weiterhin das nachfolgende Arbeitspaket.

Reproduktion: `AlternativeProbe` bauen, dann `python3 scripts/analyze_alternatives.py --probe /pfad/AlternativeProbe --output /tmp/alternatives`. Alle 24 A/B-Paare und die 128 Expertenläufe werden neu erzeugt. Offline wartet der Testhost außerhalb der Audiocallbacks auf den Hilfsthread; dies ist keine Zusicherung rechtzeitiger Berechnung unter beliebiger Betriebssystemlast.
