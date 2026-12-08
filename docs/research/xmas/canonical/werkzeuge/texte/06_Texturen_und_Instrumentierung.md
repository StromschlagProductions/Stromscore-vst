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

{{PROFILE}}

## Kurven und Instrumentierung je Rolle

{{KURVEN}}

*Startwerte, nicht klanglich kalibriert. Bei Teildichte zuerst Ereignisse mit der höchsten Velocity spielen, dann Schwerpunkte, zuletzt Nebenzeiten.*

## Register als Weihnachtsträger [ABLEITUNG]

- **Arpeggio und Tupfer** liegen in den Hörproben eine Oktave über der Fläche (Tupfer zusätzlich +12) – das Glanzregister C5–C7.
- **Knabenstimmen-Reinheit:** Hauptmelodie hoch, Velocity ≤ 70, wenig Sprünge (Profil Schneestille).
- **Tuba-Tapsen:** Kurzer Bass mit Vorschlag-Sechzehnteln und Staccato-Vierteln (Profil Familien-Scherzo).

## Ausblick: Tremolo und Glissando (keine Voraussetzung)

- **Harfenglissando** als Zeichen „Magie öffnet sich“ – Start- und Zielton aus den bewegten Stimmen der Morph-Familien.
- **Streichertremolo** für Sturm und Spuk als Tremolo-Fläche über der Langen Fläche.

Beide Rollen sind Stufe C und werden für die erste Implementierung nicht benötigt.
