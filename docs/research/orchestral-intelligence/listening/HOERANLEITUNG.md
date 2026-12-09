# Unveränderte musikalische Belege – Studio One

Diese Dateien kommen direkt aus dem eingefrorenen tatsächlichen P2-Prozessor97f5f0f. Keine Korrektur ist implementiert. Die Folgen sind weder isolierte Katalogvorspiele noch musikalisch aufgebesserte Nachbauten. Ohne hier vorhandene Sample-Libraries wurde keine akustische Qualitätsfreigabe erteilt.

## Import

100 BPM,4/4, D; MIDI960PPQ. Jede Datei besitzt einen gemeinsamen Performance-Track mit allen Kanälen, damit die ursprüngliche Reihenfolge gleichzeitig fälliger Ereignisse erhalten bleibt. In Studio One nach MIDI-Kanal auf getrennte vorhandene Instrumentenspuren verteilen. Keine zweite STROMSCORE-Instanz dieselbe Musik zusätzlich erzeugen lassen.

| MIDI-Kanal | Rolle |
|---:|---|
|1 /2|lange / kurze Fläche (KF enthält auch RISS)|
|3 /4|langer / kurzer Bass|
|5|Arpeggio/Sequencer|
|6|Tupfer|
|7|Stich (Standard Fest/Note36, kein harmonisch zu transponierender Ton)|
|8 /9|Gegenstimme / optionale Hauptmelodie|
|10|Drums – hier AUS|
|11|Piano|
|12 /13 /14|Horns / Trumpets / Low Brass|

Auf12–14 sind technische Keyswitch-Noten0–6 enthalten: C−2 bis F♯−2. Diese nur mit dem passenden bestätigten Foundations-Mapping verwenden; sie sind keine musikalischen tiefen Töne. Die einzelnen Dateien enthalten nur die tatsächlich im Verlauf anfallenden Anwahlen, nicht automatisch jede mögliche Taste. CC1/CC11 liegen auf den aktiven Kanälen mit den Standardbereichen60–127. Unpassende Libraries vorher passend zuordnen.

Datei- und vollständige Ereignis-SHA-256 unter `MANIFEST.json`. Samplepositionen wurden auf960PPQ gerundet (höchstens15Samples bei diesen Parametern). Die Original-CSV ist für gleichzeitige On/Off-Reihenfolgen maßgeblich; ein DAW-Import kann Null-Gates optisch oder akustisch anders behandeln.

## Sechs Fälle und konkrete Stellen

1. **`s1-p1-z1-seed23-b32-j0.mid`** – Barry, statisch20/20/100 %. Ab Takt1 beobachten: LF wird im selben Sample wie ihr Anfang wieder beendet, während KF/RISS beginnt. Das ist der belegte A01-Fall; ein langes Streicherpatch kann dadurch sehr wenig beitragen. Nicht einfach als beabsichtigte Pause beurteilen. Keine reparierte Vergleichsversion vorhanden.
2. **`s0-p3-z1-seed23-b32-j0.mid`** – Neutral80/60/100 %. Takt1, dritter Schlag(q2): KF/RISS sendet86/87/99, zwei Töne enden sofort vor den regulären Akkordimpulsen. Den MIDI-Editor für Kanal2 zusätzlich ansehen. Die Wirkung kann bei One-Shots und Long-Patches verschieden sein(A02).
3. **`s0-p2-z0.5-seed23-b256-j0.mid`** – Neutral50/50/50 %,256Takte. Takt17(q64): breiter Piano-D7♭9-Akzent. Prüfen, ob dies als virtuelle orchestrale Geste erwünscht ist; als streng zweihändiger Griff ist die Handweite nicht eingehalten(B01). Takt93(q368) beginnt ein24Viertel langer Horn-C3; q400/432 wiederholt. Horn-CC bleibt87/127, im Gegensatz zur bewegten LF(B02/D01). Auf dem tatsächlichen Hornpatch den langen Zusammenhang und die Atemwirkung beurteilen.
4. **`s3-p2-z0.5-seed23-b256-j0.mid`** – Williams50/50/50 %. HM am AnfangF♯4–D4–A3–F♯4, Takt5(q16) gleiches Rhythmus-/Intervallbild angepasst nach F♯; q40 und q96 weitere Wiederkehr. Auf Wiedererkennung, Veränderung der ersten Notendauer und musikalische Pausen achten, nicht auf möglichst viele Leadnoten. Der freie gedachte Ursprung ist dokumentiert; dies ist keine Behauptung einer abgespielten kanonischen JW-M-Vorlage.
5. **`s11-p2-z0.5-seed23-b256-j0.mid`** – Americana50/50/50 %. Hauptmelodie beginnt mitA3–B3–D4–F♯4–E4–D4; nach56Takten(q224) kehrt diese Folge wieder. Dazwischen andere Gedanken/Varianten. Die längere Folge, Pianoaufgabe und späteren Hornrufe im Gesamtsatz hören. q674 liegt im lyrischen Hornruf AM-H60; kurze/gebundene Elemente mit den technischen Anwahlen vergleichen.
6. **`CUSTOM-Mix5-p7-z0-j0.mid`** – normales gespeichertes Mischfeld, langsame diagonale Hin-/Rückbewegung, UNRUHE0. Verschiedene Herkunftsprofile mit tatsächlich gespeicherten Inhalten; keine ausgedachte Hörpalette. Prüfen, ob die übergebene musikalische Aufgabe trotz wechselnder Farbe erkennbar bleibt. Die Datei ist kein Vergleich mit dem sehr ruhigen Barry-Zweipunktfeld.

Notennamen0=C−2: Beispielsweise MIDI60=C3,62=D3,69=A3,78=F♯4. Ein erster Akkord muss nicht der Grundakkord einer Tonart sein. Die langen Dateien dauern je ungefähr10Minuten14Sekunden; einzelne bekannte Stellen können im MIDI-Editor aufgerufen werden. Ein kalter Start mitten in der Datei kann notwendige vorherige CC-/Keyswitchzustände nicht erhalten. Für die Artikulationsbeurteilung vom Dateianfang abspielen oder den Host entsprechende Controller/Keyswitchzustände chasen lassen.

Bitte musikalische Schlussfolgerungen mit der tatsächlichen Instrumentierung festhalten: Gesamtklang unter Sprache, wiedererkanntes Motiv, störender/erwünschter Registeranteil, konkrete Artikulation und Zeitstelle. Gleiches MIDI kann bei anderer Library andere Balance haben. Keine universelle Lautstärkeempfehlung aus den Velocityzahlen ableiten.
