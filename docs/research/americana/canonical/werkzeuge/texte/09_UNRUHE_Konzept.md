# 09 · UNRUHE-Konzept CINEMATIC AMERICANA

UNRUHE bleibt **unabhängig** von Färbung und Intensität.

**Ziel:** Eine warme Americana-Atmosphäre soll sich in eine unheimliche Kleinstadt verwandeln können, ohne ihre musikalische Identität ganz zu verlieren. Register, Rollen, Rhythmen und Bass bleiben dabei erhalten; nur einzelne Töne kippen.

**Grenzen:**
- keine Tempo-Drift;
- keine erzwungene Rollenaktivierung;
- keine neuen pauschalen harmonischen Sperren;
- die vorhandene RISS-Funktion (UNRUHE 80–100 %) bleibt unverändert.

## Bedrohte Zwillinge

{{N_TW}} warme Modelle haben vorberechnete Zwillinge:

- **leicht:** je Akkord ein Ton um einen Halbton verschoben;
- **stark:** je Akkord zwei Töne verschoben.

Der Bass wird nie verändert, die Stimmenzahl bleibt gleich. Deshalb kann die Engine tonweise überblenden.

{{ZWILLINGE}}

## Rhythmische Zwillinge

Damit sich auch die **rhythmische Stabilität** ändert, ohne Tempo, Takt oder Rollen anzutasten, gibt es vorberechnete rhythmische Zwillinge:

- **leicht:** In jeder Spur rückt der zweite Schwerpunkteinsatz der Periode um einen Rasterschritt nach hinten.
- **stark:** Alle Schwerpunkteinsätze außer dem ersten rücken nach hinten.
- Ist bei dichten Figuren kein Platz, wandert stattdessen der Akzent auf das folgende Ereignis.
- Ereigniszahl, Tonfunktionen und Velocity-Vorrat bleiben gleich. Das wird in 11b nachgeprüft.

{{RZW}}

## Bedrohte Varianten (konkrete Verwandlungen)

Die ursprüngliche Identität bleibt erhalten: gleiches Modell, gleiche Rollen, gleiche Rhythmusmodelle. Verändert sind nur die Harmonik (Zwilling) und die Schwerpunktlage (rhythmischer Zwilling). Die Hörbeispiele liegen in `midi/bedrohte_varianten/` (A = Original, B = bedroht).

{{BEDROHT}}

Vorbilder:
- Poltergeist: Wiegenlied gegen dissonante Blöcke (QA39);
- Something Wicked This Way Comes: Kleinstadt im Dreiertakt gegen Jahrmarkt, wortloser Frauenchor (QA40);
- Mockingbird: zögerndes, unheimliches Kinderthema (QA12);
- On Golden Pond: düsteres Klavierostinato (QA38).

Der wortlose Chor bleibt eine Instrumentierungsempfehlung für „Lange Fläche“ und ist keine Engine-Vorgabe.

## Operatoren

{{UNRUHE_OPS}}

## Verfahren und Ziele

| Gewünschte Wirkung | Operator(en) |
|---|---|
| Unterschwellige emotionale Unsicherheit | AU01 Bitterer Farbton, AU03 Sinkende Innenstimme |
| Bitterkeit in warmen Zuständen | AU01, AU02 Erinnerung verdunkelt sich |
| Dunkler werdende Erinnerungen | AU02, AU07 Hexatonischer Pol-Einschub |
| Chromatische Verunsicherung | AU03, AU04 Zwilling „stark“ |
| Instabile Bassbezüge | AU06 Instabiler Bass, AU08 Tritonus-Pedal |
| Dissonante Innenstimmen | AU09 Dissonante Innenstimme, AU05 Verstimmtes Klavier |
| Zunehmend bedrohliche Schichten | AU10 Dreier gegen Vierer, AU11 Bitonale Schicht |
| Verzerrte Kindheit (Wiegenlied, Kinderlied) | AU12 Verzerrtes Wiegenlied |
| Jahrmarkt-/Kalliope-Schatten | AU13 Jahrmarktsschatten |
| Extreme Reibung | AU14 RISS (vorhanden) |

## A/B-Hörbeispiele

- **`midi/szenen/`:** Szenen mit Zwilling liegen als A (Original) und B (Zwilling „stark“) vor. Rollen, Rhythmen, Motiv, Einsätze, Dauern und Velocitys sind identisch.
- **`midi/unruhe_ab/`:** Für die Kernmodelle mit Zwilling gibt es jeweils A (Original), B (leicht) und C (stark).
- Die unabhängige Prüfung (11b) liest die MIDI-Dateien und stellt sicher, dass sich A, B und C **nur in den Tonhöhen** unterscheiden.
