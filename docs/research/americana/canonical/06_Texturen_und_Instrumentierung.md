# 06 · Texturen und Instrumentierung

## Prinzip

Jedes Harmoniemodell verweist auf ein **Texturprofil**. Ein Profil legt für jede der zehn STROMSCORE-Rollen eine **Dichtekurve über die Intensität Y** fest. Die Kurve ist kein Schalter: Zwischen „Einblendung von“ und „voll“ steigt die Dichte stetig an (Empfehlung: Smoothstep), optional fällt sie zwischen „Ausblendung von“ und „weg“ wieder ab. Es gibt also keine Schwellen, Haltesperren oder Totzonen, und keine Rolle wird erzwungen. Ist eine Rolle in der Engine stumm geschaltet, bleibt sie stumm.

So entsteht die geforderte **organische Entwicklung von Intimität zu orchestraler Größe**: Bei Y nahe 0 tragen Fläche, Bordun und eine einzelne Stimme. Mit steigendem Y kommen nacheinander Arpeggio, Gegenstimme, kurze Flächen, Bass-Ostinati, Perkussion und Stiche hinzu.

## Profile

| Profil | Name | Beschreibung | Modelle |
|---|---|---|---|
| T_weite | Prärie-Weite | Bordun und leere Quinten, weite Lage; ein Solo-Blechbläser oder Holzbläser sehr früh, Schichten kommen einzeln hinzu. | H01, H02, H04, H08, H09, H10, H12 |
| T_synth | Elektronische Felder | Synthesizerflächen und ein einzelnes Klavier; Orchester erst bei höherer Intensität (Field-of-Dreams-Prinzip). | H05, H11, H13, H14, H18, H20, H34, H36 |
| T_veranda | Veranda-Klavier | Intime Klavier- und Kammermusiklage; Bass atmet, Gegenstimme in Cello oder Klarinette. | H15, H16, H19, H21, H23, H24, H39 |
| T_erinnerung | Bittersüße Erinnerung | Lyrische Gegenstimmen, offene Schlüsse; Klavier und Streicher, Holzbläser-Soli. | H03, H06, H07, H32, H33, H38, H40, H41, H65 |
| T_folk | Dezente Folk-Wärme | Akustische Gitarre, Flöte, Akkordeon oder Mundharmonika sparsam; Pizzicato-Bass; kein Country-Backbeat. | H17, H22, H25, H26, H46 |
| T_kleinstadt | Kleinstadt und Kinder | Staccato-Holzbläser, Pizzicato, Klavier; Humor und Neugier, leichte Perkussion. | H27, H45, H48, H49, H50, H51, H68 |
| T_unheimlich | Unheimliche Kleinstadt | Dünne Fläche, einzelne Klaviertöne in tiefer Lage, Uhrticken und Herzschlag; Synth-Dröhnen. | H28, H29, H30, H31 |
| T_aufbruch | Aufbruch und Abenteuer | Streicherachtel, Copland-Akzente, Blechrufe, Trommeln; Optimismus ohne Western-Klischee. | H35, H37, H56, H58, H59, H60 |
| T_drama | Schicksal und Gefahr | Tiefe Ostinati, Pauken, schwere Streicher; Blech als Klage oder Warnung. | H52, H53, H54, H55, H57, H63 |
| T_hymnus | Hymnus und Erfüllung | Choralsatz, der sich mit der Intensität öffnet: von Streichern leise bis Blechchoral und Tutti. | H42, H43, H44, H47, H61, H62, H64, H66, H67, H69, H70, H71 |

## Rollenkurven und Instrumentierungsempfehlungen

| Profil | Rolle | Einblendung Y | Ausblendung Y | max. Dichte | Instrumentierungsempfehlung |
|---|---|---|---|---|---|
| Prärie-Weite | Langer Bass | 0,00–0,00 | – | 0,90 | Kontrabass, tiefe Streicher, Orgelpedal leise |
| Prärie-Weite | Lange Fläche | 0,00–0,02 | – | 0,90 | hohe Streicher in weiter Lage, Synth-Fläche |
| Prärie-Weite | Hauptmelodie | 0,03–0,12 | – | 0,60 | Solo-Trompete (gedämpft oder offen), Solo-Horn, Flöte |
| Prärie-Weite | Gegenstimme | 0,06–0,18 | – | 0,50 | Horn, Klarinette |
| Prärie-Weite | Tupfer | 0,05–0,16 | – | 0,30 | Harfe, Klavier hoch |
| Prärie-Weite | Arpeggio | 0,12–0,30 | – | 0,40 | – |
| Prärie-Weite | Drums | 0,10–0,30 | – | 0,25 | Pauke weich, große Trommel gedämpft |
| Prärie-Weite | Kurze Fläche | 0,30–0,50 | – | 0,60 | – |
| Prärie-Weite | Kurzer Bass | 0,32–0,52 | – | 0,60 | – |
| Prärie-Weite | Stich | 0,45–0,65 | – | 0,30 | – |
| Elektronische Felder | Lange Fläche | 0,00–0,00 | – | 1,00 | Synth-Pad (warm, langsamer Attack), später Streicher |
| Elektronische Felder | Langer Bass | 0,00–0,02 | – | 0,80 | – |
| Elektronische Felder | Arpeggio | 0,00–0,10 | – | 0,80 | Klavier, E-Piano |
| Elektronische Felder | Hauptmelodie | 0,05–0,16 | – | 0,60 | Trompete, Shakuhachi-artige Flöte, Klavier |
| Elektronische Felder | Kurze Fläche | 0,08–0,22 | – | 0,60 | Synth-Puls, Streicher leise |
| Elektronische Felder | Tupfer | 0,06–0,18 | – | 0,30 | – |
| Elektronische Felder | Gegenstimme | 0,15–0,32 | – | 0,50 | Cello, Horn |
| Elektronische Felder | Drums | 0,30–0,50 | – | 0,30 | – |
| Elektronische Felder | Kurzer Bass | 0,35–0,55 | – | 0,50 | – |
| Elektronische Felder | Stich | 0,50–0,70 | – | 0,20 | – |
| Veranda-Klavier | Arpeggio | 0,00–0,05 | – | 0,90 | Klavier |
| Veranda-Klavier | Lange Fläche | 0,00–0,02 | – | 0,70 | Streichquartett, Streicher leise |
| Veranda-Klavier | Langer Bass | 0,00–0,00 | 0,30–0,50 | 0,80 | – |
| Veranda-Klavier | Kurze Fläche | 0,02–0,10 | – | 0,70 | Klavier (linke Hand), Gitarre |
| Veranda-Klavier | Hauptmelodie | 0,04–0,14 | – | 0,80 | Klavier oben, Oboe, Solo-Violine |
| Veranda-Klavier | Gegenstimme | 0,08–0,22 | – | 0,70 | Cello, Klarinette |
| Veranda-Klavier | Kurzer Bass | 0,18–0,36 | – | 0,70 | – |
| Veranda-Klavier | Tupfer | 0,10–0,25 | – | 0,30 | – |
| Veranda-Klavier | Drums | 0,30–0,50 | – | 0,30 | Besen, weiche Perkussion |
| Veranda-Klavier | Stich | 0,50–0,70 | – | 0,20 | – |
| Bittersüße Erinnerung | Lange Fläche | 0,00–0,00 | – | 0,90 | Streicher |
| Bittersüße Erinnerung | Langer Bass | 0,00–0,00 | 0,35–0,55 | 0,80 | – |
| Bittersüße Erinnerung | Arpeggio | 0,02–0,10 | – | 0,70 | Klavier, Harfe |
| Bittersüße Erinnerung | Gegenstimme | 0,03–0,14 | – | 0,80 | Cello, Englischhorn, Horn |
| Bittersüße Erinnerung | Hauptmelodie | 0,06–0,18 | – | 0,80 | Oboe, Klarinette, Solo-Violine, Klavier |
| Bittersüße Erinnerung | Tupfer | 0,06–0,18 | – | 0,30 | – |
| Bittersüße Erinnerung | Kurzer Bass | 0,22–0,42 | – | 0,60 | – |
| Bittersüße Erinnerung | Kurze Fläche | 0,28–0,48 | – | 0,50 | – |
| Bittersüße Erinnerung | Drums | 0,40–0,62 | – | 0,30 | – |
| Bittersüße Erinnerung | Stich | 0,50–0,70 | – | 0,20 | – |
| Dezente Folk-Wärme | Arpeggio | 0,00–0,06 | – | 0,80 | akustische Gitarre (Picking), Harfe |
| Dezente Folk-Wärme | Kurzer Bass | 0,02–0,10 | – | 0,80 | Kontrabass pizzicato, Gitarren-Bass |
| Dezente Folk-Wärme | Lange Fläche | 0,00–0,04 | – | 0,60 | – |
| Dezente Folk-Wärme | Gegenstimme | 0,06–0,18 | – | 0,60 | Akkordeon, Harmonium, Klarinette |
| Dezente Folk-Wärme | Hauptmelodie | 0,05–0,16 | – | 0,80 | Flöte, Fiddle sehr sparsam, Mundharmonika dezent |
| Dezente Folk-Wärme | Kurze Fläche | 0,12–0,28 | – | 0,70 | Gitarre (Anschlag), Streicher pizz. |
| Dezente Folk-Wärme | Langer Bass | 0,00–0,00 | 0,10–0,25 | 0,60 | – |
| Dezente Folk-Wärme | Tupfer | 0,10–0,25 | – | 0,40 | – |
| Dezente Folk-Wärme | Drums | 0,25–0,45 | – | 0,40 | Besen, Shaker |
| Dezente Folk-Wärme | Stich | 0,55–0,75 | – | 0,20 | – |
| Kleinstadt und Kinder | Kurzer Bass | 0,15–0,30 | – | 0,90 | Pizzicato-Bässe, Fagott |
| Kleinstadt und Kinder | Gegenstimme | 0,15–0,30 | – | 0,80 | Klarinette, Piccolo, Oboe staccato |
| Kleinstadt und Kinder | Kurze Fläche | 0,18–0,34 | – | 0,70 | – |
| Kleinstadt und Kinder | Hauptmelodie | 0,20–0,36 | – | 0,80 | Flöte, Violinen, Blockflöte |
| Kleinstadt und Kinder | Tupfer | 0,12–0,26 | – | 0,60 | Glockenspiel, Xylophon, Zimbal |
| Kleinstadt und Kinder | Arpeggio | 0,10–0,26 | – | 0,60 | – |
| Kleinstadt und Kinder | Lange Fläche | 0,00–0,00 | 0,50–0,75 | 0,60 | – |
| Kleinstadt und Kinder | Langer Bass | 0,00–0,00 | 0,25–0,40 | 0,60 | – |
| Kleinstadt und Kinder | Drums | 0,28–0,45 | – | 0,50 | Besen, Holzblock, Triangel |
| Kleinstadt und Kinder | Stich | 0,40–0,58 | – | 0,40 | Xylophon, kleiner Orchesterakzent |
| Unheimliche Kleinstadt | Lange Fläche | 0,00–0,00 | – | 0,70 | Synth-Dröhnen, Streicher sul tasto |
| Unheimliche Kleinstadt | Langer Bass | 0,00–0,02 | – | 0,80 | Kontrabass, Synth-Sub |
| Unheimliche Kleinstadt | Drums | 0,04–0,16 | – | 0,50 | Holzblock (Uhr), große Trommel (Herzschlag) |
| Unheimliche Kleinstadt | Tupfer | 0,06–0,18 | – | 0,50 | verstimmtes Klavier, Celesta tief |
| Unheimliche Kleinstadt | Arpeggio | 0,10–0,25 | – | 0,50 | – |
| Unheimliche Kleinstadt | Gegenstimme | 0,14–0,30 | – | 0,60 | Bassklarinette, Bratsche |
| Unheimliche Kleinstadt | Stich | 0,20–0,40 | – | 0,50 | Klavier-Cluster, Harfen-Bisbigliando |
| Unheimliche Kleinstadt | Kurzer Bass | 0,25–0,45 | – | 0,60 | – |
| Unheimliche Kleinstadt | Hauptmelodie | 0,30–0,48 | – | 0,50 | – |
| Unheimliche Kleinstadt | Kurze Fläche | 0,40–0,60 | – | 0,40 | – |
| Aufbruch und Abenteuer | Kurze Fläche | 0,25–0,42 | – | 1,00 | Streicher spiccato/détaché |
| Aufbruch und Abenteuer | Kurzer Bass | 0,25–0,42 | – | 0,90 | Celli/Bässe, Fagott |
| Aufbruch und Abenteuer | Lange Fläche | 0,00–0,00 | 0,55–0,80 | 0,70 | – |
| Aufbruch und Abenteuer | Langer Bass | 0,00–0,00 | 0,40–0,60 | 0,70 | – |
| Aufbruch und Abenteuer | Hauptmelodie | 0,30–0,48 | – | 0,90 | Hörner, Trompete, Violinen |
| Aufbruch und Abenteuer | Gegenstimme | 0,38–0,55 | – | 0,70 | – |
| Aufbruch und Abenteuer | Arpeggio | 0,15–0,32 | – | 0,60 | Harfe, Klavier |
| Aufbruch und Abenteuer | Drums | 0,40–0,58 | – | 0,90 | kleine Trommel, große Trommel, Becken |
| Aufbruch und Abenteuer | Stich | 0,45–0,62 | – | 0,80 | Blech, Xylophon |
| Aufbruch und Abenteuer | Tupfer | 0,30–0,48 | – | 0,40 | – |
| Schicksal und Gefahr | Langer Bass | 0,00–0,00 | – | 1,00 | Kontrabässe, Tuba, Synth-Sub |
| Schicksal und Gefahr | Lange Fläche | 0,00–0,00 | – | 0,90 | Streichertremolo (als Fläche gespielt) |
| Schicksal und Gefahr | Kurzer Bass | 0,40–0,55 | – | 1,00 | Celli/Bässe, Fagotte |
| Schicksal und Gefahr | Drums | 0,42–0,58 | – | 1,00 | Pauken, große Trommel, Tamtam |
| Schicksal und Gefahr | Stich | 0,48–0,64 | – | 0,80 | Hörner, Posaunen |
| Schicksal und Gefahr | Kurze Fläche | 0,50–0,65 | – | 0,80 | – |
| Schicksal und Gefahr | Hauptmelodie | 0,45–0,62 | – | 0,90 | Streicher unisono, Hörner |
| Schicksal und Gefahr | Gegenstimme | 0,55–0,72 | – | 0,70 | – |
| Schicksal und Gefahr | Arpeggio | 0,60–0,78 | – | 0,50 | – |
| Schicksal und Gefahr | Tupfer | 0,50–0,68 | – | 0,30 | – |
| Hymnus und Erfüllung | Lange Fläche | 0,00–0,00 | – | 1,00 | Streicher, Orgel, Chor „ah“ optional |
| Hymnus und Erfüllung | Langer Bass | 0,00–0,00 | – | 0,90 | – |
| Hymnus und Erfüllung | Hauptmelodie | 0,30–0,46 | – | 1,00 | Trompete, Horn, Violinen |
| Hymnus und Erfüllung | Kurze Fläche | 0,35–0,52 | – | 0,90 | – |
| Hymnus und Erfüllung | Gegenstimme | 0,40–0,56 | – | 0,80 | Hörner, Posaunen |
| Hymnus und Erfüllung | Kurzer Bass | 0,45–0,60 | – | 0,80 | – |
| Hymnus und Erfüllung | Arpeggio | 0,45–0,62 | – | 0,60 | Harfe, Klavier |
| Hymnus und Erfüllung | Drums | 0,50–0,66 | – | 0,90 | Pauke, Becken, große Trommel |
| Hymnus und Erfüllung | Tupfer | 0,50–0,66 | – | 0,40 | – |
| Hymnus und Erfüllung | Stich | 0,58–0,76 | – | 0,60 | Blechakkorde |

## Rollen im Americana-Profil

| Rolle | Typische Americana-Aufgabe |
|---|---|
| Lange Fläche | Streicher in weiter Lage, Synth-Pad, Choral in Halben |
| Kurze Fläche | Klavier- und Gitarrenanschläge, Streicherachtel, Choral in Vierteln |
| Langer Bass | Bordun, Pedal, atmender Bass |
| Kurzer Bass | Dezimenbass, Stufenbass, Pizzicato, Wechselbass der Gitarre, Drama-Ostinato |
| Arpeggio | Klavierwiege, Klavierteppich, Harfenwelle, Gitarren-Picking |
| Tupfer | einzelne hohe Klavier- oder Harfentöne, Zimbal, Glockenspiel sparsam |
| Stich | Blechruf, Akzente der Copland-Gruppen |
| Gegenstimme | Horn, Cello, Klarinette, Akkordeon; lyrische Dezimen |
| Hauptmelodie | Solo-Trompete, Horn, Flöte, Oboe, Klavier, Violinen |
| Drums | Besen, Randschlag, Holzblock (Uhr), Herzschlag, kleine Trommel, Pauke, Becken |

## Instrumentierung bleibt beim Anwender

- Alle Zuordnungen sind **Empfehlungen**. Die MIDI-Hörbeispiele verwenden General-MIDI-Perkussionsnoten nur als Platzhalter.
- Mundharmonika, Fiddle und Banjo nur sehr sparsam einsetzen; so bleibt das Profil frei von Country-Dominanz (vgl. Poledouris’ Entscheidung für Akkordeon statt Mundharmonika, QA27).
- Tremolo- und Glissando-Rollen sind perspektivisch geplant, aber keine Voraussetzung. Streichertremolo kann in „Lange Fläche“ als Spielweise gewählt werden.
