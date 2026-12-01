# DICHTE – musikalische Produktionsvergleiche

128 tatsächlich erzeugte Fassungen: acht Stile × vier XYZ-Kontexte × Dichte 0/25/60/100 %. Jeweils 16 Takte, D, 100 BPM, 4/4, 48 kHz, ohne Aufbau und ohne Szenenende. Hauptmelodie aktiv; deren Motivfunktion EIN, Gegenstimme mit freier Linie. Die tatsächliche Prozessorprüfung ergänzt beide Motivschalter, Harmony Lock und ALTERNATIVE/ZURÜCK.

Kontexte aus dem bestehenden Produktionsprobe: P0=(0,20/0,40/0,30), P1=(0,45/0,75/0,65), P2=(0,80/0,90/0,90), P5=kontinuierliche Sinusfahrt durch XYZ mit 64 Takten Periodenlänge, identische zeitgestempelte Eingaben. Zusätzlich prüft `CompositionDensityMaximum` alle acht Stile bei **Y=100 %, Z=100 %, DICHTE=0 %**.

## Unveränderte vollständige Ausgestaltung

**32/32** vollständige geordnete Note-/CC-Ströme bei 100 % sind bytegleich zum eingefrorenen Ausgangsstand `d09c358` (dessen musikalische Quellen entsprechen `a176a34`). Diese Prüfung vergleicht tatsächliche Ausgabe, keine Notenzahl oder bloße Auswahlstatistik. Alle bestehenden Datenbibliotheken und Profilgewichte sind unverändert.

## Hohe dramaturgische Intensität bei geringer Dichte

P2, jeweils dieselben XYZ-Eingaben und externen Instrumente verwenden. „Ausgänge“ zählt tatsächlich gleichzeitig klingende MIDI-Ziele zeitlich gewichtet, nicht aktivierte GUI-Gruppen oder nur geplante Quellen. LF/KF und LB/KB sind getrennte Ziele. Kein gewünschter Zahlenwert wurde vorgegeben oder nachträglich erzwungen.

| Stil | Note-ons bei 100 % | Note-ons bei 0 % | Mittlere klingende Ausgänge 100→0 % | Gesamte Stille bei 0 % |
|---|---:|---:|---:|---:|
| Neutral | 411 | 71 | 3.621→1.152 | 0.0 % |
| John Barry | 718 | 280 | 2.73→1.367 | 0.0 % |
| Bernard Herrmann | 348 | 122 | 2.676→1.848 | 0.0 % |
| John Williams | 707 | 243 | 2.488→0.691 | 44.531 % |
| Ennio Morricone | 365 | 153 | 3.488→2.25 | 0.0 % |
| Dark Synth | 422 | 170 | 2.172→1.483 | 0.0 % |
| Jerry Goldsmith | 354 | 154 | 3.98→2.553 | 0.0 % |
| 80s Pop-Rock | 737 | 126 | 3.293→0.395 | 56.25 % |

Komplexe harmonische Komponenten können auch bei 0 % mehrere Stimmen benötigen. Andere Spielarten schaffen größere vollständige Pausen. Geringe Notenzahl, maximale Stille oder eine bestimmte Auslastung sind keine Qualitätsziele. Keine der 128 Fassungen war über den gesamten Lauf vollständig stumm. Alle Note-ons/Note-offs wurden bilanziert.

## Kontinuierlicher Dichtebereich bei mittlerem XYZ

| Stil | Note-ons 0 % | 25 % | 60 % | 100 % |
|---|---:|---:|---:|---:|
| Neutral | 110 | 217 | 343 | 479 |
| John Barry | 316 | 369 | 449 | 516 |
| Bernard Herrmann | 196 | 237 | 327 | 358 |
| John Williams | 343 | 465 | 584 | 653 |
| Ennio Morricone | 46 | 122 | 161 | 236 |
| Dark Synth | 109 | 235 | 339 | 468 |
| Jerry Goldsmith | 283 | 364 | 517 | 705 |
| 80s Pop-Rock | 141 | 220 | 409 | 722 |

Der Parameter ist stufenlos. Die Musik besteht weiterhin aus vollständigen diskreten Gedanken; sie wird nicht auf eine lineare Notenquote skaliert. Im frei entwickelten Verlauf kann sich eine zuvor ausgesparte Figur auf die spätere Materialerfahrung auswirken. Deshalb müssen einzelne Rollen in einem kurzen Ausschnitt nicht monoton mehr Noten besitzen.

## Erhaltung tatsächlicher Figuren und Harmonik

Eine zusätzliche tatsächliche Auto-Arp-Prüfung senkt Dichte während einer laufenden Kontur: Deren verbleibende MIDI-Noten bleiben bis zum berechneten vollständigen Konturende identisch. Bei Rücksprung in eine zuvor mit 100 % gehörte Region bleibt kein alter Weiterlaufanspruch erhalten; am neuen Ort gilt die aktuelle Dichte.

Die fokussierte Kernprüfung weist bei 0 % zwei vollständig ausgegebene Motivwiederkehren über 32 Takte nach; das gespeicherte Original behält die Identität `12141351452132690542`. Verglichen wird die tatsächlich ausgeführte Notenzahl jedes angenommenen Vorkommens mit dessen vorhandenem vollständigen Variantenplan. Nicht angenommene Vorkommen werden nicht zu Fragmenten und nicht als gehört eingetragen.

Eine regulär automatisch ausgewählte, **nicht verschmolzene** Herrmann-Polychordvorlage erhält ihre LF-/AR-Komponenten: gleiche Noten, Einsatzzeiten, Dauern und Velocity bei 0/100 %. Gleichzeitige Stop-Note-offs verschiedener physischer Noten werden dafür normalisiert, da deren interne Freigabereihenfolge durch andere ausgesparte Rollen variieren darf. Kein erzwungener Katalogindex; eine bereits verschmolzene Vorlage wäre kein Nachweis einer eigenständigen AR-Komponente.

Unter identischer gebundener Harmonik bleiben die CC-Ereignisse exakt gleich. DICHTE verändert weder ihre Formeln noch die Ausdrucksbereiche. Im freien Betrieb können spätere natürliche Harmoniewechsel nach unterschiedlichem tatsächlich gehörtem Verlauf unterschiedlich ausfallen. Die Messdaten enthalten deshalb die vollständigen harmonischen Verläufe und nicht nur deren Anzahl.

## Hörvergleich

[DENSITY_MIDI.zip](validation/material/DENSITY_MIDI.zip) enthält 32 vollständige Dateien: alle acht Stile, P1/P2, jeweils 0 und 100 %. `D0` und `D1` bezeichnen normalisierte Dichtewerte, nicht unterschiedliche Variationsnummern. Gleiche Patches, Kanäle und Lautstärken verwenden; Fassungen nacheinander hören. Die unterschiedliche Präsenz soll durch Figuren und Freiräume entstehen, nicht durch einen Lautstärkeabgleich verschleiert werden. Insbesondere die erhaltenen Farben, vollständige Zellen, gehaltene Töne und melodischen Pausen vergleichen.

[Rohdaten](validation/material/DENSITY_RAW.zip), [alle Messwerte](validation/material/SUMMARY.json). Die Zahlen beschreiben Generator-MIDI, nicht den Klang externer Patches und keine bestandene musikalische Anwenderabnahme.

## Reproduzieren

Die beiden bestehenden/neuen Produktionsprobes werden mit identischen Einstellungen kompiliert. Das Referenzverzeichnis liegt außerhalb des Arbeitsbaums; kein Branchwechsel erforderlich:

```sh
mkdir -p /tmp/stromscore07-reference
git archive d09c358 Source | tar -x -C /tmp/stromscore07-reference
c++ -std=c++17 -O2 -DNDEBUG -pthread -I/tmp/stromscore07-reference/Source tools/development_probe.cpp -o /tmp/stromscore07-before
c++ -std=c++17 -O2 -DNDEBUG -pthread -ISource tools/density07_probe.cpp -o /tmp/stromscore07-after
python3 scripts/check_density07.py --before /tmp/stromscore07-before --after /tmp/stromscore07-after --output /tmp/stromscore07-results
```

Dies sind gezielte musikalische Vergleichsrenderings. Kein neuer kompletter CI-, Windows- oder Sanitizerzyklus.
