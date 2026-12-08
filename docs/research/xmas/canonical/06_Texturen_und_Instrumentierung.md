# 06 · Texturprofile und Instrumentierungsempfehlungen

## Grundsatz

Alle Instrumentierungen sind **Empfehlungen**. Das Material funktioniert auch mit anderen Zuweisungen, weil es über Register, Dichte, Bewegungstyp und Tonfunktion definiert ist. Chor, Knabenstimmen, Celesta, Glockenspiel, Harfe, Solo-Horn, Solo-Trompete und Klavier sind ausdrücklich erwünscht, aber optional. Keine Perkussionsfamilie ist gesperrt:

- In ruhigen Zuständen setzen die Profile metallische Farben (Schellen, Glocken, Triangel).
- In Abenteuer, Sturm und Fest kommen Trommeln, Pauke und Becken hinzu.
- Die Drums-Rolle auf Kanal 10 bleibt vollständig nutzbar.

## Weihnachtscharakter: harmonisch, rhythmisch, instrumental

| Ebene | Was trägt | Material |
|---|---|---|
| harmonisch | Moll-Plagal, ♭VI, °7-Funkeln, Medianten, Choralschluss, Klischee-Linien | Modelle der Regionen W03–W06, W09, W16, W17 |
| rhythmisch | Schellenachtel, Galopp, Walzer (Zyklus oder Triolen), Spieluhr, Celesta-Umspielungen, 6/8-Wiege | Rhythmen Schellen-Achtel, Schlittengalopp, Walzer, Spieluhr, Celesta-Figur, Wiege |
| instrumental | Celesta, Glockenspiel, Röhrenglocken, Schlittenschellen, Harfe, Kinder-/Knabenchor, Orgel | Empfehlungen je Profil und Rolle (Tabelle unten) |

Am stärksten wirkt die instrumentale Ebene [BELEGT, Q5]. Ohne sie bleibt dank Harmonik und Rhythmus ein „Wintermärchen“-Charakter erhalten.

## Texturprofile

Jedes Harmoniemodell verweist auf ein Profil. Ein Profil blendet jede Rolle **weich** über die Intensität ein und gegebenenfalls aus. Die Werte sind **Dichten**, keine Schalter, und es gibt keine globale Schwelle:

`Dichte(Y) = max · smoothstep(ein_von, ein_voll, Y) · (1 − smoothstep(aus_von, aus_weg, Y))`

Schon zwischen Y 0,01 und 0,15 blenden in den ruhigen Profilen Tupfer, Solostimme, Arpeggio und leise Metallfarben ein. Dadurch reagiert der Bereich 0–20 % auf kleine Bewegungen.

| Profil | Name | Beschreibung | Modelle |
|---|---|---|---|
| T_schneestille | Schneestille | Fläche und Bordun, einzelne hohe Tupfer mit viel Hall; Solostimme sehr früh, aber sparsam. | H01, H02, H03, H06, H11 |
| T_spieluhr_nacht | Spieluhr-Nacht | Spieluhr- und Celesta-Figuren tragen; Fläche bleibt leise darunter. | H07, H08, H09, H10, H12, H13 |
| T_kerzenlicht | Kerzenlicht-Klavier | Enge, warme Mittellage; Klavierarpeggio und Gegenstimme, Bass atmet. | H14, H15, H16, H17, H19, H35 |
| T_bittersuess | Bittersüße Erinnerung | Lyrische Gegenstimmen; Melodie mit offenen Schlüssen; Bass bewegt sich dezent. | H04, H05, H31, H32, H33 |
| T_spukhaus | Spukhaus | Pizzicato-Schleichen, Celesta im tiefen oder schrägen Register, Stiche; Fläche dünn. | H21, H22, H23, H24, H25, H26 |
| T_walzerzauber | Walzerzauber | Walzer- oder Triolenbewegung mit Harfe und Celesta; Melodie im Vordergrund. | H27, H28, H29, H30 |
| T_familien_scherzo | Familien-Scherzo | Staccato-Holz, Tuba-Tapsen, Pizzicati, freie Stiche. | H20, H34, H36, H37, H42 |
| T_sturm | Lokomotive / Sturm | Tiefe Ostinati, Paukenwirbel, Blechstiche; Trommeln ausdrücklich erlaubt. | H38, H39, H40, H41 |
| T_hymnus | Hymnus-Tutti | Choralsatz mit Chor, Glocken und Schellen; Lage öffnet sich mit der Intensität. | H18, H43, H44, H45, H46, H47, H48, H49, H50 |

## Kurven und Instrumentierung je Rolle

| Profil | Rolle | Einblendung Y | Ausblendung Y | max. Dichte | Instrumentierungsempfehlung |
|---|---|---|---|---|---|
| Schneestille | Lange Fläche | 0,00–0,00 | – | 1,00 | gedämpfte Streicher, leiser Chor „ooh“ |
| Schneestille | Langer Bass | 0,00–0,00 | – | 0,90 | Kontrabass, Orgelpedal leise |
| Schneestille | Tupfer | 0,01–0,08 | – | 0,50 | Glockenspiel, Crotales |
| Schneestille | Hauptmelodie | 0,04–0,14 | – | 0,50 | Solo-Flöte, Solo-Klarinette, Knabenstimme |
| Schneestille | Drums | 0,06–0,18 | – | 0,25 | Windspiel, leise Glocke |
| Schneestille | Arpeggio | 0,10–0,26 | – | 0,40 | Harfe, Celesta |
| Schneestille | Gegenstimme | 0,14–0,30 | – | 0,40 | – |
| Schneestille | Stich | 0,20–0,40 | – | 0,20 | – |
| Schneestille | Kurze Fläche | 0,35–0,55 | – | 0,30 | – |
| Schneestille | Kurzer Bass | 0,38–0,58 | – | 0,30 | – |
| Spieluhr-Nacht | Lange Fläche | 0,00–0,00 | – | 0,80 | Streicher-Flageolett, Chor |
| Spieluhr-Nacht | Langer Bass | 0,00–0,03 | – | 0,70 | – |
| Spieluhr-Nacht | Arpeggio | 0,00–0,10 | – | 0,90 | Spieluhr, Celesta, Glockenspiel |
| Spieluhr-Nacht | Tupfer | 0,03–0,12 | – | 0,60 | Crotales, Triangel |
| Spieluhr-Nacht | Hauptmelodie | 0,08–0,22 | – | 0,60 | Flöte, Celesta |
| Spieluhr-Nacht | Gegenstimme | 0,16–0,32 | – | 0,50 | – |
| Spieluhr-Nacht | Drums | 0,12–0,30 | – | 0,30 | Glocken, Schellenkranz leise |
| Spieluhr-Nacht | Stich | 0,25–0,45 | – | 0,20 | – |
| Spieluhr-Nacht | Kurze Fläche | 0,32–0,50 | – | 0,40 | – |
| Spieluhr-Nacht | Kurzer Bass | 0,35–0,55 | – | 0,40 | – |
| Kerzenlicht-Klavier | Lange Fläche | 0,00–0,00 | – | 0,90 | warme Streicher, Orgel leise |
| Kerzenlicht-Klavier | Langer Bass | 0,00–0,00 | 0,30–0,50 | 0,80 | – |
| Kerzenlicht-Klavier | Arpeggio | 0,02–0,12 | – | 0,80 | Klavier, Harfe |
| Kerzenlicht-Klavier | Hauptmelodie | 0,05–0,18 | – | 0,80 | Oboe, Violinen, Klavier oben |
| Kerzenlicht-Klavier | Gegenstimme | 0,10–0,25 | – | 0,70 | Klarinette, Cello, Horn |
| Kerzenlicht-Klavier | Tupfer | 0,04–0,14 | – | 0,30 | – |
| Kerzenlicht-Klavier | Kurzer Bass | 0,22–0,40 | – | 0,70 | – |
| Kerzenlicht-Klavier | Kurze Fläche | 0,28–0,46 | – | 0,60 | – |
| Kerzenlicht-Klavier | Drums | 0,25–0,45 | – | 0,40 | Schlittenschellen leise, Triangel |
| Kerzenlicht-Klavier | Stich | 0,40–0,60 | – | 0,20 | – |
| Bittersüße Erinnerung | Lange Fläche | 0,00–0,00 | – | 0,90 | Streicher |
| Bittersüße Erinnerung | Langer Bass | 0,00–0,00 | 0,35–0,55 | 0,80 | – |
| Bittersüße Erinnerung | Gegenstimme | 0,03–0,14 | – | 0,80 | Cello, Englischhorn, Horn |
| Bittersüße Erinnerung | Hauptmelodie | 0,06–0,18 | – | 0,80 | Oboe, Solo-Violine, Klavier |
| Bittersüße Erinnerung | Arpeggio | 0,08–0,24 | – | 0,60 | Harfe, Klavier |
| Bittersüße Erinnerung | Tupfer | 0,05–0,16 | – | 0,30 | – |
| Bittersüße Erinnerung | Kurzer Bass | 0,25–0,45 | – | 0,60 | – |
| Bittersüße Erinnerung | Kurze Fläche | 0,30–0,50 | – | 0,50 | – |
| Bittersüße Erinnerung | Drums | 0,35–0,60 | – | 0,30 | – |
| Bittersüße Erinnerung | Stich | 0,45–0,65 | – | 0,20 | – |
| Spukhaus | Kurzer Bass | 0,05–0,20 | – | 0,90 | Pizzicato-Celli/Bässe, Fagott staccato |
| Spukhaus | Tupfer | 0,02–0,12 | – | 0,70 | Celesta, Xylophon |
| Spukhaus | Lange Fläche | 0,00–0,00 | – | 0,60 | – |
| Spukhaus | Langer Bass | 0,00–0,05 | 0,35–0,55 | 0,60 | – |
| Spukhaus | Gegenstimme | 0,12–0,28 | – | 0,70 | Piccolo, Klarinette staccato |
| Spukhaus | Stich | 0,15–0,35 | – | 0,60 | Orchesterschlag, Glissando-Ersatz (Harfe) |
| Spukhaus | Hauptmelodie | 0,20–0,38 | – | 0,60 | – |
| Spukhaus | Arpeggio | 0,25–0,45 | – | 0,40 | – |
| Spukhaus | Drums | 0,20–0,42 | – | 0,50 | Holzblock, Triangel |
| Spukhaus | Kurze Fläche | 0,40–0,60 | – | 0,50 | – |
| Walzerzauber | Lange Fläche | 0,00–0,00 | – | 0,80 | – |
| Walzerzauber | Kurzer Bass | 0,10–0,25 | – | 0,90 | Pizzicato-Bässe, Harfe tief |
| Walzerzauber | Kurze Fläche | 0,14–0,30 | – | 0,80 | Streicher pizz., Harfe |
| Walzerzauber | Hauptmelodie | 0,12–0,28 | – | 0,90 | Violinen, Flöte, Chor |
| Walzerzauber | Arpeggio | 0,08–0,22 | – | 0,70 | Celesta, Harfe |
| Walzerzauber | Tupfer | 0,06–0,18 | – | 0,50 | – |
| Walzerzauber | Gegenstimme | 0,25–0,42 | – | 0,60 | – |
| Walzerzauber | Langer Bass | 0,00–0,00 | 0,20–0,38 | 0,70 | – |
| Walzerzauber | Drums | 0,22–0,42 | – | 0,50 | Schellen, Triangel |
| Walzerzauber | Stich | 0,45–0,65 | – | 0,30 | – |
| Familien-Scherzo | Kurzer Bass | 0,20–0,34 | – | 1,00 | Tuba, Fagott, Pizzicato |
| Familien-Scherzo | Gegenstimme | 0,22–0,36 | – | 0,90 | Klarinette, Piccolo, Oboe staccato |
| Familien-Scherzo | Kurze Fläche | 0,25–0,40 | – | 0,80 | – |
| Familien-Scherzo | Stich | 0,30–0,48 | – | 0,70 | Xylophon, Orchesterschlag, Becken-Swell |
| Familien-Scherzo | Hauptmelodie | 0,30–0,45 | – | 0,80 | – |
| Familien-Scherzo | Tupfer | 0,20–0,34 | – | 0,60 | – |
| Familien-Scherzo | Drums | 0,32–0,50 | – | 0,70 | Schellen, Tamburin, kleine Trommel ab mittlerer Intensität |
| Familien-Scherzo | Lange Fläche | 0,00–0,00 | 0,50–0,75 | 0,60 | – |
| Familien-Scherzo | Langer Bass | 0,00–0,00 | 0,25–0,40 | 0,60 | – |
| Familien-Scherzo | Arpeggio | 0,45–0,65 | – | 0,50 | – |
| Lokomotive / Sturm | Kurzer Bass | 0,40–0,55 | – | 1,00 | Celli/Bässe spiccato, Fagott, tiefes Blech |
| Lokomotive / Sturm | Drums | 0,42–0,58 | – | 1,00 | Pauken, große Trommel, Becken, Schellen |
| Lokomotive / Sturm | Lange Fläche | 0,00–0,00 | – | 0,80 | Streichertremolo (als Fläche gespielt) |
| Lokomotive / Sturm | Langer Bass | 0,00–0,00 | 0,55–0,70 | 0,80 | – |
| Lokomotive / Sturm | Stich | 0,50–0,66 | – | 0,80 | Hörner, Posaunen |
| Lokomotive / Sturm | Kurze Fläche | 0,50–0,65 | – | 0,80 | – |
| Lokomotive / Sturm | Hauptmelodie | 0,55–0,72 | – | 0,80 | Hörner, Trompeten |
| Lokomotive / Sturm | Gegenstimme | 0,60–0,78 | – | 0,60 | – |
| Lokomotive / Sturm | Arpeggio | 0,62–0,80 | – | 0,50 | – |
| Lokomotive / Sturm | Tupfer | 0,45–0,60 | – | 0,40 | – |
| Hymnus-Tutti | Lange Fläche | 0,00–0,00 | – | 1,00 | Chor SATB, Orgel, Streicher |
| Hymnus-Tutti | Langer Bass | 0,00–0,00 | – | 0,90 | – |
| Hymnus-Tutti | Kurze Fläche | 0,40–0,55 | – | 0,90 | – |
| Hymnus-Tutti | Hauptmelodie | 0,35–0,50 | – | 1,00 | Kinderchor, Trompete, Violinen |
| Hymnus-Tutti | Gegenstimme | 0,45–0,60 | – | 0,80 | Hörner |
| Hymnus-Tutti | Drums | 0,45–0,60 | – | 0,90 | Röhrenglocken, Schlittenschellen, Becken |
| Hymnus-Tutti | Kurzer Bass | 0,50–0,65 | – | 0,80 | – |
| Hymnus-Tutti | Arpeggio | 0,50–0,68 | – | 0,60 | – |
| Hymnus-Tutti | Tupfer | 0,40–0,55 | – | 0,60 | Glockenspiel |
| Hymnus-Tutti | Stich | 0,60–0,78 | – | 0,60 | Pauke, Becken |

*Startwerte, nicht klanglich kalibriert. Bei Teildichte zuerst Ereignisse mit der höchsten Velocity spielen, dann Schwerpunkte, zuletzt Nebenzeiten.*

## Register als Weihnachtsträger [ABLEITUNG]

- **Arpeggio und Tupfer** liegen in den Hörproben eine Oktave über der Fläche (Tupfer zusätzlich +12) – das Glanzregister C5–C7.
- **Knabenstimmen-Reinheit:** Hauptmelodie hoch, Velocity ≤ 70, wenig Sprünge (Profil Schneestille).
- **Tuba-Tapsen:** Kurzer Bass mit Vorschlag-Sechzehnteln und Staccato-Vierteln (Profil Familien-Scherzo).

## Ausblick: Tremolo und Glissando (keine Voraussetzung)

- **Harfenglissando** als Zeichen „Magie öffnet sich“ – Start- und Zielton aus den bewegten Stimmen der Morph-Familien.
- **Streichertremolo** für Sturm und Spuk als Tremolo-Fläche über der Langen Fläche.

Beide Rollen sind Stufe C und werden für die erste Implementierung nicht benötigt.
