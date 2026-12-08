# 05b · Motivische Entwicklungsoperatoren

Operatoren verändern vorhandene Motive; sie sind **keine** eigenen Motivformen und werden nicht als Motive gezählt. Alle Operatoren arbeiten auf den exportierten Notenlisten (Offset, Einsatz, Dauer) und sind vorberechenbar.

| ID | Operator | Regel | Vorbild |
|---|---|---|---|
| O01 | Fragmentierung | Nur der Kopf (die ersten 2–4 Noten) erklingt, der Rest pausiert. Bei niedriger Intensität bevorzugt: das Thema enthüllt sich schrittweise. | Prinzip; QA14 (Orchesterthema erst am Ende) |
| O02 | Intervalldehnung | Größter Sprung +1/+2 HT auf den nächsten Skalenton. | Prinzip |
| O03 | Endungstausch | Noten ab „ab“ durch eine hinterlegte Endung ersetzen (offen, geschlossen, aufgehellt, Amen, Heimkehr). | Prinzip |
| O04 | Reharmonisierung | Gleiche Noten über einem anderen Modell, das laut Zeitprüfung verträglich ist (zeitlich_kompatible_modelle). | K10/K23 |
| O05 | Modus-Umfärbung | Tonklassen abbilden: ionisch → mixolydisch (11→10) → dorisch (4→3) → äolisch (9→8); lydisch: 5→6. | K4 |
| O06 | Augmentation / Diminution | Einsätze und Dauern ×2 bzw. ×½ (Raster bleibt). | Standard |
| O07 | Gegenbewegung | Diatonische Spiegelung um den ersten Ton innerhalb der Motivskala; als Gegenstimme mit Versatz 8 oder 16 Schritte. | Standard |
| O08 | Instrumentaler Aufbau | Gleiche Linie über Rollen verdichten: Solo → Oktave → Terzparallele → Tutti (von Intimität zu orchestraler Größe). | QA14, QA4 |
| O09 | Sequenz | Diatonische Versetzung um eine Skalenstufe aufwärts (bzw. als Oktav-Echo im Tupfer). | Standard |
| O10 | Zurücknehmen | Ambitus halbieren, Dauern ×½, Velocity −20 (leise, intime Fassung). | QA26 (Zurückhaltung) |
| O11 | Frage und Antwort | Frage in der Hauptmelodie, Antwort (Partner-Motiv) in der Gegenstimme mit 2 Takten Versatz. | Prinzip |
| O12 | Verfremdung | Ein Ton pro Takt ±1 HT (nur über UNRUHE bzw. Zwilling). | Grundlagenbericht (bedrohte Zwillinge) |
| O13 | Pentatonisierung | Töne außerhalb der Dur-Pentatonik (0, 2, 4, 7, 9) entfallen; der vorige Ton wird verlängert. | QA33 (Folk- und Pentatonikbezug), eigene Ableitung |
| O14 | Weitung | Melodische Quarten werden zu Quinten, Sexten zu Oktaven (Copland-Weite); nachfolgende Töne verschieben sich mit und rasten auf den nächsten Skalenton ein. | QA11/QA33 |
| O15 | Hymnisierung | Alle Dauern werden auf ganze Viertel gerundet und nacheinander gereiht: aus einer Melodie wird eine Choralzeile. | QA4/QA7 |
| O16 | Seufzer-Anhang | Der Schlusston (mindestens eine Viertel) erhält einen chromatischen Vorhalt einen Halbton darüber (halbe Dauer), der sich in den Schlusston löst; bewusst skalenfremd. | K10, eigene Ableitung |

## Verwendung nach Intensität und Morphing

- **Y < 0,2:** Fragmentierung (O01), Zurücknehmen (O10), Pentatonisierung (O13) – das Thema erscheint als Andeutung.
- **Intime → orchestrale Entwicklung:** Augmentation (O06) und Hymnisierung (O15) über dem Choralrhythmus, dann Instrumentaler Aufbau (O08).
- **Weite:** Weitung (O14) verwandelt Quarten in Quinten und Sexten in Oktaven.
- **Bittersüß:** Endungstausch (O03) und Seufzer-Anhang (O16).
- **Frage und Antwort:** O11 mit den Partnerpaaren M03/M04 und M06/M07.
- **UNRUHE:** Verfremdung (O12) nur über Zwilling bzw. UNRUHE-Band.

## Berechnete Beispiele

Die folgenden Ergebnisse sind mit den Operatorregeln berechnet und in `daten/motive.json` (operator_beispiele) exportiert; die unabhängige Prüfung rechnet O01, O06 und O15 nach und kontrolliert die Skalenangaben.

- **O01** auf M01 Weite Quinte: C♩ G𝅗𝅥 A♩ · Zielskala pentatonik-dur · alle Töne in der Skala
- **O06** auf M01 Weite Quinte: C𝅗𝅥 G𝅝 A𝅗𝅥 G𝅝 D𝅗𝅥 C𝅗𝅥 · Zielskala pentatonik-dur · alle Töne in der Skala
- **O13** auf M01 Weite Quinte: C♩ G𝅗𝅥 A♩ G𝅗𝅥 D♩ C♩ · Zielskala pentatonik-dur · alle Töne in der Skala
- **O14** auf M01 Weite Quinte: C♩ G𝅗𝅥 A♩ G𝅗𝅥 C♩ A♩ · Zielskala pentatonik-dur · alle Töne in der Skala
- **O05** auf M05 Abendlied am Fluss: A♩. G♪ E𝅗𝅥 F♩. G♪ A𝅗𝅥 · Zielskala mixolydisch · alle Töne in der Skala
- **O07** auf M05 Abendlied am Fluss: A♩. B♪ D𝅗𝅥 C♩. B♪ A𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
- **O09** auf M05 Abendlied am Fluss: B♩. A♪ F𝅗𝅥 G♩. A♪ B𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
- **O15** auf M05 Abendlied am Fluss: A𝅗𝅥 G♩ E𝅗𝅥 F𝅗𝅥 G♩ A𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
- **O16** auf M05 Abendlied am Fluss: A♩. G♪ E𝅗𝅥 F♩. G♪ B♭♩ A♩ · Zielskala chromatisch · alle Töne in der Skala
- **O01** auf M08 Sehnsuchtsbogen: G♩ A♩ D𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
- **O06** auf M08 Sehnsuchtsbogen: G𝅗𝅥 A𝅗𝅥 D𝅝 C𝅗𝅥. B♩ A𝅝 G𝅗𝅥. E♩ D𝅝 · Zielskala ionisch · alle Töne in der Skala
- **O15** auf M08 Sehnsuchtsbogen: G♩ A♩ D𝅗𝅥 C𝅗𝅥 B♩ A𝅗𝅥 G𝅗𝅥 E♩ D𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
- **O13** auf M06 Veranda-Frage: E♩ G♩ D𝅗𝅥 C♩ A♩ G𝅗𝅥 · Zielskala pentatonik-dur · alle Töne in der Skala
- **O14** auf M06 Veranda-Frage: E♩ G♩ D𝅗𝅥 C♩ A♩ G𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
- **O09** auf M06 Veranda-Frage: F♩ A♩ E𝅗𝅥 D♩ B♩ A𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
- **O15** auf M23 Heimkehr-Hymne: G𝅗𝅥 A♩ C𝅗𝅥 E♩ D♩ C𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
- **O16** auf M23 Heimkehr-Hymne: G♩. A♪ C𝅗𝅥 E♩ D♩ D♭♩ C♩ · Zielskala chromatisch · alle Töne in der Skala
- **O07** auf M23 Heimkehr-Hymne: G♩. F♪ D𝅗𝅥 B♩ C♩ D𝅗𝅥 · Zielskala ionisch · alle Töne in der Skala
