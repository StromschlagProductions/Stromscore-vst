# Ereignis- und Harmoniebeispiele mit Dauern

D/100 BPM; Zeit und Dauer in Viertelnoten. Tatsächlich ausgegebene MIDI-Noten, nicht die bloße Sollfigur. Physische Gemeinsamtonbindung kann die Dauer eines einzelnen Note-on über mehrere harmonische Felder verlängern. Bei einem Ende durch Materialübergabe ist genau dieses tatsächliche Ende angegeben.

## Shore – kleine untere Fahrt, Seed 23

| Rolle | q | Dauer q | MIDI | Velocity | Quelle | Harmonie |
|---|---:|---:|---:|---:|---|---|
| LF | 0.0000 | 16.0000 | 45 | 41 | 0 | 100001 |
| LF | 0.0000 | 24.0000 | 50 | 41 | 0 | 100001 |
| LF | 0.0000 | 24.0000 | 57 | 41 | 0 | 100001 |
| LF | 0.0000 | 8.0000 | 62 | 60 | 101010 | 100001 |
| LF | 0.0000 | 16.0000 | 69 | 41 | 0 | 100001 |
| LB | 0.0000 | 16.0000 | 38 | 49 | 0 | 100001 |
| LF | 8.0000 | 32.0000 | 65 | 42 | 0 | 100001 |
| LB | 16.0000 | 8.0000 | 38 | 62 | 101032 | 100004 |
| LB | 24.0000 | 8.0000 | 34 | 62 | 101032 | 100004 |
| LB | 32.0000 | 7.0000 | 38 | 62 | 101032 | 100004 |
| LB | 39.0000 | 1.0000 | 38 | 52 | 0 | 100004 |
| LB | 40.0000 | 8.0000 | 42 | 52 | 0 | 100004 |
| HM | 48.0000 | 5.0000 | 69 | 55 | 0 | 100004 |
| HM | 53.0000 | 8.0000 | 69 | 55 | 0 | 100009 |
| HM | 61.0000 | 3.0000 | 70 | 56 | 0 | 100009 |
| HM | 64.0000 | 1.0000 | 69 | 56 | 0 | 100015 |
| HM | 64.0000 | 1.0000 | 76 | 69 | 0 | 100015 |
| HM | 65.0000 | 1.0000 | 74 | 62 | 0 | 100009 |
| GS | 73.0000 | 3.0000 | 70 | 56 | 0 | 100009 |
| GS | 76.0000 | 0.0000 | 69 | 56 | 0 | 100004 |
| GS | 176.0000 | 5.0000 | 69 | 55 | 0 | 100004 |
| GS | 181.0000 | 8.2500 | 69 | 55 | 0 | 100009 |
| GS | 193.0000 | 1.2500 | 74 | 62 | 0 | 100009 |
| GS | 194.0000 | 6.0000 | 66 | 62 | 0 | 100009 |

Erste tatsächlich wirksame harmonische Felder:

| Beginn q | Ende q | Wendung | Slot (0-basiert) | Grundton-PC in D | Typ | Bass-PC in D |
|---:|---:|---|---:|---:|---|---:|
| 0.00 | 8.00 | 100001 | 0 | 2 | JGSet0_7 | 2 |
| 8.00 | 16.00 | 100001 | 1 | 2 | Min | 2 |
| 16.00 | 24.00 | 100004 | 0 | 2 | Min | 2 |
| 24.00 | 32.00 | 100004 | 1 | 10 | Min | 10 |
| 32.00 | 40.00 | 100004 | 2 | 2 | Min | 2 |
| 40.00 | 48.00 | 100004 | 3 | 6 | Min | 6 |
| 48.00 | 53.00 | 100004 | 0 | 2 | Min | 2 |
| 53.00 | 61.00 | 100009 | 0 | 2 | Maj | 2 |
| 61.00 | 64.00 | 100009 | 1 | 3 | Maj | 2 |
| 64.00 | 65.00 | 100015 | 0 | 2 | Sus2 | 2 |
| 65.00 | 73.00 | 100009 | 0 | 2 | Maj | 2 |
| 73.00 | 76.00 | 100009 | 1 | 3 | Maj | 2 |

## X-MAS – kleine untere Fahrt, Seed 23

| Rolle | q | Dauer q | MIDI | Velocity | Quelle | Harmonie |
|---|---:|---:|---:|---:|---|---|
| LF | 0.0000 | 24.0000 | 53 | 41 | 0 | 110002 |
| LF | 0.0000 | 136.0000 | 57 | 41 | 0 | 110002 |
| LF | 0.0000 | 8.0000 | 62 | 41 | 0 | 110002 |
| LF | 0.0000 | 16.0000 | 64 | 41 | 0 | 110002 |
| LB | 0.0000 | 8.0000 | 38 | 60 | 111032 | 110002 |
| AR | 7.5178 | 0.4822 | 57 | 60 | 111094 | 110002 |
| LF | 8.0000 | 8.0000 | 60 | 42 | 0 | 110002 |
| LB | 8.0000 | 8.0000 | 41 | 60 | 111032 | 110002 |
| AR | 8.6422 | 0.3578 | 60 | 54 | 111094 | 110002 |
| AR | 9.0000 | 0.5000 | 57 | 60 | 111094 | 110002 |
| AR | 9.5000 | 0.5000 | 64 | 50 | 111094 | 110002 |
| AR | 10.0000 | 0.5000 | 60 | 54 | 111094 | 110002 |
| AR | 10.5000 | 0.5000 | 57 | 60 | 111094 | 110002 |
| LF | 16.0000 | 4.0000 | 58 | 58 | 111010 | 110002 |
| LB | 16.0000 | 4.0000 | 34 | 50 | 0 | 110002 |
| LB | 20.0000 | 4.0000 | 34 | 60 | 111032 | 110002 |
| LB | 24.0000 | 6.0000 | 33 | 60 | 111032 | 110002 |
| LB | 30.0000 | 8.0000 | 38 | 51 | 0 | 110004 |
| HM | 46.0000 | 8.0000 | 69 | 55 | 0 | 110004 |
| HM | 54.0000 | 8.0000 | 69 | 56 | 0 | 110004 |
| HM | 62.0000 | 8.0000 | 69 | 56 | 0 | 110006 |
| HM | 64.0000 | 2.0000 | 76 | 69 | 0 | 110006 |
| HM | 66.0000 | 1.0000 | 74 | 62 | 0 | 110006 |
| HM | 67.0000 | 5.0000 | 81 | 62 | 0 | 110004 |
| GS | 174.0000 | 8.0000 | 69 | 55 | 0 | 110004 |
| GS | 182.0000 | 8.0000 | 69 | 56 | 0 | 110004 |

Erste tatsächlich wirksame harmonische Felder:

| Beginn q | Ende q | Wendung | Slot (0-basiert) | Grundton-PC in D | Typ | Bass-PC in D |
|---:|---:|---|---:|---:|---|---:|
| 0.00 | 8.00 | 110002 | 0 | 2 | MinorAdd9 | 2 |
| 8.00 | 16.00 | 110002 | 1 | 5 | Maj7 | 5 |
| 16.00 | 24.00 | 110002 | 2 | 10 | Maj7 | 10 |
| 24.00 | 30.00 | 110002 | 3 | 9 | Sus4 | 9 |
| 30.00 | 38.00 | 110004 | 0 | 2 | Min | 2 |
| 38.00 | 46.00 | 110004 | 1 | 2 | MinMaj7 | 2 |
| 46.00 | 54.00 | 110004 | 2 | 2 | Min7 | 2 |
| 54.00 | 62.00 | 110004 | 3 | 2 | Min6 | 2 |
| 62.00 | 67.00 | 110006 | 0 | 2 | Add9 | 2 |
| 67.00 | 75.00 | 110004 | 0 | 2 | Min | 2 |
| 75.00 | 83.00 | 110004 | 1 | 2 | MinMaj7 | 2 |
| 83.00 | 91.00 | 110004 | 2 | 2 | Min7 | 2 |

## Americana – kleine untere Fahrt, Seed 23

| Rolle | q | Dauer q | MIDI | Velocity | Quelle | Harmonie |
|---|---:|---:|---:|---:|---|---|
| LF | 0.0000 | 8.0000 | 45 | 41 | 0 | 120001 |
| LF | 0.0000 | 8.0000 | 62 | 41 | 0 | 120001 |
| LF | 0.0000 | 8.0000 | 74 | 41 | 0 | 120001 |
| LF | 0.0000 | 8.0000 | 81 | 41 | 0 | 120001 |
| LB | 0.0000 | 16.0000 | 38 | 49 | 0 | 120001 |
| AR | 0.0000 | 1.0000 | 45 | 52 | 121084 | 120001 |
| AR | 1.5000 | 1.0000 | 74 | 46 | 121084 | 120001 |
| AR | 3.0000 | 1.0000 | 62 | 48 | 121084 | 120001 |
| AR | 5.0000 | 1.5000 | 81 | 44 | 121084 | 120001 |
| AR | 7.0000 | 1.0000 | 62 | 42 | 121084 | 120001 |
| LF | 8.0000 | 4.0000 | 46 | 42 | 0 | 120001 |
| LF | 8.0000 | 8.0000 | 65 | 42 | 0 | 120001 |
| AR | 8.0000 | 1.0000 | 46 | 52 | 121084 | 120001 |
| LB | 16.0000 | 4.0000 | 37 | 50 | 0 | 120003 |
| LB | 20.0000 | 4.0000 | 36 | 50 | 0 | 120003 |
| LB | 24.0000 | 2.0000 | 35 | 51 | 0 | 120003 |
| LB | 26.0000 | 18.0000 | 38 | 51 | 0 | 120005 |
| LB | 44.0000 | 4.0000 | 38 | 58 | 121102 | 120006 |
| HM | 52.0000 | 4.0000 | 69 | 55 | 0 | 120006 |
| HM | 56.0000 | 4.0000 | 69 | 56 | 0 | 120006 |
| HM | 60.0000 | 3.0000 | 69 | 56 | 0 | 120006 |
| HM | 63.0000 | 2.0000 | 69 | 56 | 0 | 120009 |
| HM | 64.0000 | 1.0000 | 62 | 69 | 0 | 120009 |
| HM | 65.0000 | 2.0000 | 69 | 62 | 0 | 120009 |
| GS | 74.0000 | 4.0000 | 69 | 56 | 0 | 120006 |
| GS | 180.0000 | 4.0000 | 69 | 55 | 0 | 120006 |
| GS | 184.0000 | 4.0000 | 69 | 56 | 0 | 120006 |
| GS | 210.0000 | 0.8389 | 69 | 55 | 0 | 120006 |

Erste tatsächlich wirksame harmonische Felder:

| Beginn q | Ende q | Wendung | Slot (0-basiert) | Grundton-PC in D | Typ | Bass-PC in D |
|---:|---:|---|---:|---:|---|---:|
| 0.00 | 8.00 | 120001 | 0 | 2 | JGSet0_7 | 2 |
| 8.00 | 12.00 | 120001 | 1 | 10 | Sus2 | 2 |
| 12.00 | 16.00 | 120003 | 0 | 2 | Min | 2 |
| 16.00 | 20.00 | 120003 | 1 | 9 | Maj | 1 |
| 20.00 | 24.00 | 120003 | 2 | 2 | Min7 | 0 |
| 24.00 | 26.00 | 120003 | 3 | 11 | HalfDim | 11 |
| 26.00 | 34.00 | 120005 | 0 | 2 | MinorAdd9 | 2 |
| 34.00 | 42.00 | 120005 | 1 | 5 | Maj7 | 2 |
| 42.00 | 44.00 | 120005 | 2 | 7 | Min6 | 2 |
| 44.00 | 52.00 | 120006 | 0 | 2 | Min9 | 2 |
| 52.00 | 56.00 | 120006 | 1 | 2 | Min7 | 2 |
| 56.00 | 60.00 | 120006 | 2 | 2 | Min6 | 2 |


## Getrennter echter Alt-/Neukontext-Befund

Die zusätzliche horizontale X-MAS-Fahrt (128 Takte, Seed 23, UNRUHE 0; extra/before/p9-w7-s23-m0) liefert einen vom früher zurückgezogenen Messfehler unabhängigen Befund: Bei q=33 wird unter XM-H46 (D-add9) MIDI 64/E mit Velocity 54 angeschlagen. Bei q=35 wechselt die tatsächlich ausgeführte Harmonie auf XM-H28, Slot 0/D-maj7; E gehört nicht zu diesem Akkord und es ist kein oberes Pedal für H28 definiert. Der alte LF-Ton endet erst bei q=37. Es handelt sich um einen realen zwei Viertelnoten langen Alt-/Neukontext-Überhang, nicht um eine melodische Durchgangsnote auf HM/GS. Weitere solche Momente ergeben insgesamt 64 Snapshots in den ergänzenden Vorher-Fahrten. Die entsprechenden revidierten Fahrten enthalten keine nicht autorisierten alten LF-Kontexte. Die neue H46-Timeline-Bindung vermeidet den unnötigen Wechsel zwischen generativem und Quellenverbraucher; eine getrennte Ownership-Regression prüft die explizite Bereinigung alter LF-Claims unabhängig von den veränderten natürlichen Auswahlwegen. Die A/B-Fahrt allein isoliert diese beiden Wirkungen nicht.

Die vorherigen 66+66 Fälle und dieser zusätzliche Befund sind getrennt zu lesen: Dort waren die angeblichen unberechtigten Töne aufgrund des Diagnosekontexts beziehungsweise expliziter Pedallizenzen zu verwerfen; dieser konkrete H46/H28-Fall wird mit korrigiertem Settings-Kontext, tatsächlichen MIDI-Ereignissen und gültigem Zielakkord nachgewiesen. Daraus wird keine Behauptung über alle denkbaren Übergänge abgeleitet.
