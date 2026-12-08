# 09 · UNRUHE-Konzept (Phase 2)

## 1 · Grundsätze

1. **Entkopplung bleibt:** UNRUHE verändert die **Stabilität** des gerade gespielten Materials – nicht seine Färbung (X) und nicht seine Intensität (Y).
2. **Hohe UNRUHE ist auch in Ruhe möglich.** Bei Y < 0,2 werden Instabilitäten leise, lang und dünn gesetzt: Beklemmung statt Lärm.
3. **Keine neuen Pflicht-Echtzeitverfahren:** keine Tempo-Drift, kein Taktartwechsel, keine Zwangsaktivierung von Rollen. Operatoren wirken nur auf Rollen, die das Texturprofil ohnehin aktiv hat.
4. **Vorberechenbar:** Jeder Operator ist eine deterministische Transformation von Akkordtönen, Bässen oder Ereignissen. Varianten können pro Modell vorab berechnet werden; die Engine blendet zwischen ihnen.
5. **Weiche Bänder:** Jeder Operator besitzt ein Band, in dem sein Anteil von 0 auf 100 % wächst. Bänder überlappen sich, damit es keine Sprungstellen gibt.
6. **Bestand nutzen:** Die vorhandenen extremen Streichereinwürfe der Engine (UNRUHE 80–100) werden nicht neu erfunden (U14).

## 2 · Operatoren

{{UNRUHE_OPERATOREN}}

## 3 · Verlauf von unterschwellig bis massiv

| Bereich | Charakter | wirksame Operatoren | Shore-Vorbild (Prinzip) |
|---|---|---|---|
| 0–10 | stabil | – | – |
| 10–25 | unterschwellige Verunsicherung | U01, U02 | tiefe, ferne Störung (Q2) |
| 25–45 | modale Mehrdeutigkeit | + U03, U04 | Necker-Würfel (Q1), Halbtonbewegung (Q5) |
| 40–65 | chromatische Reibung, rhythmische Verschiebung | + U05, U06, U07 | enge Sekundklänge (Q4) |
| 55–80 | schwebende Instabilität, bedrohliche Schichtung | + U08, U09, U10, U11 | Tarnhelm (Q5), Fünferpattern als „Virus“ (Q16) |
| 70–95 | extreme Instabilität | + U12, U13 | Pyramiden-Cluster, überlagerte Tonalitäten (Q2, Q4) |
| 80–100 | massive Bedrohung | + U14 (Bestand) | Khazad-dûm, Minas Morgul (Q2, Q4) |

## 4 · Zusammenspiel mit X und Y

- **Helles X:** Dissonanzen erscheinen als **Vorhalte mit Auflösung** (U01 löst nach zwei Vierteln auf; U05 nur auf Nebenstufen; U06 als ♯11). Ergebnis: „bedrohte Heimat“ statt Horror.
- **Dunkles X:** Dissonanzen bleiben **ungelöst**; Gegenpedal mit ♭2 möglich.
- **Niedriges Y:** Nur Lange Fläche, Langer Bass, Tupfer und Stich sind betroffen. Cluster werden mit wenigen Stimmen, leise und lang gesetzt (U12). Rhythmische Operatoren wirken nur auf Einzelereignisse.
- **Hohes Y:** Alle aktiven Rollen sind betroffen; U10 und U13 nur, wenn die Rollen ohnehin spielen.
- **Pedal-Erhalt:** Der tiefste Pedal- bzw. Basston bleibt bis UNRUHE 85 unangetastet, damit die Rückkehr zur Stabilität organisch bleibt.

## 5 · Berechnete Beispiele

Die folgenden Ergebnisse wurden aus den Modelldaten erzeugt (Akkordsymbole in C). Sie zeigen die volle Wirkung des jeweiligen Operators am Bandende.

{{UNRUHE_BEISPIELE}}

## 6 · Einordnung für die Umsetzung

- **Stufe A** (mit Standardverfahren sofort umsetzbar): U01, U02, U03, U04, U05, U07, U14.
- **Stufe B** (vorberechnete Varianten, vorhandene Verfahren): U06, U08, U09, U10, U11, U12.
- **Stufe C** (Machbarkeit prüfen): U13 bitonale Schicht.

**Nicht mehr enthalten** (gegenüber Phase 1): Tempo-Drift, zufällige Akzente als Pflicht, pauschale Aktivierung aller Schichten bei hoher UNRUHE.
