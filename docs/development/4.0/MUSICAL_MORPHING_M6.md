# M6 – Übergabeprüfung und persönliche CUSTOM-Nachbarschaften

M5/c716dd9 ist technisch vorläufig akzeptierte Grundlage, keine nachträglich erklärte vollständige musikalische Abnahme. Sein Originalinstaller ist [dauerhaft archiviert](accepted/musical-morphing-c716dd9/). Frühere musikalisch abgenommene Referenzen, V9 und Rhythmuscache-Korrektur bleiben erhalten; V11 bleibt ausgeschlossen. Das offizielle Release4.0 wird nicht verändert.

## Profilübergreifende Übergabeprüfung

1215 normale Läufe, acht Profile und tatsächlich gemerktes gemischtes CUSTOM-Material, neun getrennte MIDI-Ausgänge, langsame/schnelle Gegenfahrten, Diagonalen, Sprünge, Umkehr, unterschiedliche Wechselraster und Z0/50/100.19440Takte pro Vergleichsstand. Physische Gates, letzte/nächste Artikulation und tatsächlich bestehende Rollenansprüche werden geprüft, nicht nur Anschlagszahlen/Bilanzen.

Die74 Verdachtsmesspunkte sind einzeln geklärt: acht zu kurze Rest-Gates neu gewählter Quellen unter der Instrumentenmindestdauer und66 Enden vollständiger alter CUSTOM-Zellen vor dem vereinbarten größeren Übernahmetermin. Kein weiterer eindeutig nachgewiesener Übergabeprogrammfehler in dieser Fallmatrix; keine pauschalen Tonverlängerungen oder Füllnoten. Das schließt nicht jede denkbare seltene Parameterkombination oder musikalisch störende Pause aus. [Vollständiger Bericht und Rohbelege](morph-m6/HANDOVER_AUDIT.md).

Die nachgewiesene Erfassungsabweichung beim Merken wurde separat korrigiert: Ein alter Kurzanschlag konnte aufgrund der Ausgangsreihenfolge eine jüngere gehaltene Spielweise überschreiben. Jetzt zählt die tatsächlich gehörte Chronologie (3b4011e). Auch eine wirklich zugelassene, noch klingende gebundene Übernahme kann gemerkt werden; ein nur ausgewählter oder abgewiesener Plan zählt nicht. Dafür wird kein zusätzlicher Note-on erzeugt. [Isolierter Nachweis](morph-m6/capture-fix/REPORT.md), [gebundener M6-Fall](morph-m6/local/CHECKPOINT.md).

## Erster praktisch spielbarer M6-Umfang

**MORPHING BERECHNEN** im vorhandenen CUSTOM Field Builder bereitet geeignete Nachbarschaften aus den vollständigen gespeicherten Materialidentitäten und ihren tatsächlichen Feldpositionen vor. Keine fest programmierten Wendungs-ID-Paare und keine Neuauflösung einer Ursprungs-ID als vollständiger Ersatz für gespeichertes Material. Es werden nur passende lokale Beziehungen aufgenommen; alle anderen Übergänge bleiben regulär.

Musikalisch wirksam sind zunächst einfache, tatsächlich gehörte Bass-/Flächenartikulationen: beispielsweise gehalten → Halbe → gespeicherte Achtel. Die vorhandenen Performer, Wechseltermine und physischen Notenbesitzer werden benutzt. Keine zusätzliche Spiel-Latenz oder neue Materialhaltesperre. UNRUHE0 genügt; UNRUHE bleibt unabhängig. Laufende komplexe Sequenzen, Motive, Schichten und manuelle Eingriffe werden nicht in beliebige Stock-Figuren umgeschrieben.

**Dies ist Textur-Morphing mit regulären gespeicherten Harmoniewechseln, keine allgemeine harmonische CUSTOM-Interpolation.** Akkordfolgen, Farben und Dauern des erreichten Punkts bleiben seine tatsächlich gespeicherten Daten. Chromatische Zwischenharmonien oder verbindliche Gemeinsamtonabsichten werden aus beliebigem Mischmaterial noch nicht erfunden.4/4 ist der erste aktivierte Umfang; andere Taktarten, ausdrücklich eigene Akkordfolge und HARMONIE HALTEN behalten reguläres CUSTOM-Spiel. Kein Vorgriff auf M7/Importarchitektur.

Die Vorbereitung wird mit Feld und Projekt gespeichert, beim Publizieren/Laden außerhalb des Audiothreads geprüft und nach relevanten Feldänderungen verworfen. Ein unvorbereitetes/verändertes Feld bleibt spielbar. Namen allein invalidieren sie nicht. Vorbereitungsberechnung, Vektorverwaltung und Freigabe bleiben auf dem Dokumentenschreiber; die vorhandene unveränderliche Publikation wird weiterverwendet. Keine neue Punktgrenze. Reale Dokumenten-Rundläufe mit3bis100positionierten Punkten bestanden. [Architektur und Grenzen](morph-m6/IMPLEMENTATION.md), [Prüfdetails](morph-m6/TESTS.md).

## Musikalische Beispiele

[Hörpaket mit zwei Felddateien und zwölf MIDI-Dateien](morph-m6/M6_LISTENING.zip), [verständliche Anleitung](morph-m6/HOERANLEITUNG.txt). Beide Felder verwenden dieselben fünf tatsächlich gemerkten Neutral-/Williams-/Pop-/Goldsmith-/Morricone-Spielarten. Das Pluginfeld hat vier geeignete Beziehungen; Goldsmiths gespeicherte Schichten verwenden reguläre Übergänge. Das unabhängig aufgenommene Core-Testfeld besitzt fünf Beziehungen.

Beispiel vertikale Fahrt bei D/100BPM/4/4, Z0: Beide Aufführungen spielen Bassnote50 bei q0–8 und46 bei q8–16. Regulär bleibt43 bei q16–24 gehalten; mit Vorbereitung erklingt43 bei q16/18/20/22 mit jeweils1,75Viertelnoten Gate. Danach erfolgt die reguläre Harmonieübernahme. Ein Viertelnotenatemraum q25–26 des neu beginnenden Halbenmusters wird ausdrücklich ausgewiesen. Es werden keine natürlichen Pausen versteckt durch längere Töne gefüllt.

Die sechs A/B-Paare umfassen Vorwärts/Rückwärts, schnellen Zweitaktweg, vertikale/diagonale Fahrt und statische Kontrolle. AR/TU/ST/GS/HM sind in sämtlichen Paaren identisch; das statische Paar ist einschließlich CC vollständig identisch. Diese Daten zeigen tatsächlich ausgeführte Unterschiede, keine musikalische Qualitätsabnahme. Spielgefühl und Klangqualität müssen in Studio One gehört werden.

## Technischer Abschluss

Produktquellstand: e779537. Gemeinsamer Windows-Prüf-/Buildcommit: ebc9dac (nachfolgende Commits dokumentieren Belege, ohne Source-/Daten-/Prüfprogrammänderung).

Lokal: zwölf gezielte CTest-Gruppen, neue M6-Core-/Pluginprüfungen, zwölf echte Plugin-/MIDI-Dateiexportfälle mit CC/Swing/Z, zwölf Tonarten, Blockvergleich, Stop/Seek/Rücksprung/Mute, Dokumentenpublikation bei laufendem128-Sample-Prozessor, beide Builder-Themes, C++-/C-Heap-Wachen und vollständige sichere Notenfreigabe. Zusätzlich1215 Note-on/off- und1215 Note-/CC-Vergleiche gegen M5 identisch. Die Diagnose verwendet volle Zeitpräzision; eine eigene1215-Fall-Kontrolle mit Planungsabfragen auf einer Zustandskopie bestätigt unveränderte physische Ausgabe. Kein vollständiger Linux-/Sanitizer-Zyklus.

Abgeschlossen:67/67 gezielte Windows-Gruppen ohne Fehler/Skip,9/9 echte LIVE-Gruppen, pluginval Strictness8 SUCCESS,7/7 Paketprüfer-Tests. Gesamtlauf47667127639 grün. Das tatsächlich heruntergeladene ZIP wurde zusätzlich unabhängig geprüft; [Prüfbelege und Paketlink](morph-m6/windows/VERIFICATION.json). [Dauerhaft gesicherter Originalinstaller](morph-m6/windows/Stromscore-v4.0-DEV-ebc9dac-Windows-VST3.zip), SHA256 `482b26fa93baffc3fb1753b05c2ae1aadc8dc457cb5422aecee247ca0e9d7fc6`. Kein offizielles Release, kein Tag. Jetzt Entwicklungsstopp zur praktischen Hörabnahme; keine nächste Entwicklungsphase begonnen.
