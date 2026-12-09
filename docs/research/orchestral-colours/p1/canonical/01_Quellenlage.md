# Quellenlage

## Gelesene Studie (vollständig)

`docs/research/orchestral-colours/`: README, AUFTRAG, ARCHITEKTUR, MATERIALBESTAND, INSTRUMENTE, ENTWICKLUNGSPLAN,
CLAUDE_FOLGEAUFTRAEGE, CODE_REFERENZEN, QUELLEN sowie MATERIAL_NACHWEISE.csv (1.303 Zeilen, Zeilen der verwendeten IDs einzeln ausgewertet),
UNTERSUCHTE_QUELLDATEIEN.json. Zusätzlich der Bericht der Qualitätsrevision (`docs/development/4.0/quality-revision/REPORT.md`).

## Zugänglichkeit

**Alle referenzierten Dateien waren zugänglich.** Geprüft wurden:

- alle relativen Links der Studienmarkdowns (0 fehlend);
- alle 294 Einträge aus UNTERSUCHTE_QUELLDATEIEN.json (0 fehlend, 0 SHA256-Abweichungen);
- alle 12 Datendateien aus MATERIAL_NACHWEISE.csv (0 fehlend).

Nicht zugänglich und auch nicht benötigt sind nur die externen Herstellerhandbücher (PDF), die die Studie selbst schon ausgewertet hat.
Es wurden **keine** fehlenden Quelldaten ergänzt oder erfunden.

## Verwendete Quelldateien (Prüfsummen im Quellenauszug)

| Datei | SHA256 |
|---|---|
| `docs/research/americana/canonical/daten/rhythmische_modelle.json` | `267711890b135c6c…` |
| `docs/research/americana/canonical/daten/harmonische_modelle.json` | `a20651b2d4e56526…` |
| `docs/research/americana/canonical/daten/motiv_noten.csv` | `75fca3c6b91bf80f…` |
| `docs/research/americana/ERRATA.md` | `d164d8729c63b73b…` |
| `docs/research/xmas/canonical/daten/rhythmische_modelle.json` | `b0643fc5175a0545…` |
| `docs/research/xmas/canonical/daten/harmonische_modelle.json` | `7608e06e6bee6178…` |
| `docs/research/xmas/canonical/daten/motiv_noten.csv` | `f776b8a232f2b4e7…` |
| `docs/research/howard-shore/canonical-phase2/daten/rhythmische_modelle.json` | `6d84aa1f25fd9139…` |
| `docs/research/howard-shore/canonical-phase2/daten/harmonische_modelle.json` | `ba8d0df1d4c0d6f0…` |
| `docs/research/howard-shore/canonical-phase2/daten/motiv_noten.csv` | `a30ad108a9f7e61b…` |
| `data/harmony/catalog.json` | `52f1b22657c771b0…` |
| `data/harmony/chord_types.json` | `e660ba944fd4cc03…` |
| `data/americana/vocabulary.json` | `d7990de242c5b054…` |
| `data/xmas/vocabulary.json` | `bf877531629905c1…` |
| `data/shore/vocabulary.json` | `dba5168758e4030d…` |
| `data/herrmann/vocabulary.json` | `75fe5353f231b84f…` |
| `data/goldsmith/vocabulary.json` | `990df1975eda4560…` |
| `data/williams/motifs.json` | `3ff085e384c00c6b…` |
| `data/barry/vocabulary.json` | `cd48e14776c20601…` |
| `docs/research/john-williams/STROMSCORE_John_Williams_Profil_Kanonisch.md` | `582cb86ac4ac83dd…` |
| `docs/research/bernard-herrmann/STROMSCORE_Bernard_Herrmann_Vokabular_Kanonisch.md` | `e44362747523c5f8…` |
| `docs/research/jerry-goldsmith/STROMSCORE_Jerry_Goldsmith_Vokabular.md` | `0bae5716252a09b5…` |
| `docs/research/orchestral-colours/MATERIALBESTAND.md` | `05b3139b328723ec…` |
| `docs/research/orchestral-colours/CLAUDE_FOLGEAUFTRAEGE.md` | `4df428206afd1dfb…` |
| `docs/research/orchestral-colours/ARCHITEKTUR.md` | `23e7dab1f37fdf1e…` |
| `docs/research/orchestral-colours/INSTRUMENTE.md` | `b9eefc3d0a70bb47…` |
| `docs/research/orchestral-colours/ENTWICKLUNGSPLAN.md` | `07bb84840e607ea0…` |
| `docs/development/4.0/quality-revision/REPORT.md` | `a76b55161cd233bc…` |
| `Source/LayerPlan.h` | `77f4f32b4d030440…` |

Der vollständige Auszug aller verwendeten Quellobjekte liegt in `daten/quellen_auszug.json`
(15 kanonische Rhythmusmodelle, 29 Harmonien, 20 Laufzeitfiguren,
10 Motive/Leads, 5 Forschungsraster). Der Prüfer vergleicht ihn mit dem Repository.

## Wichtige Abgrenzungen

- **Tonreferenz ≠ Tonabsicht.** Die kanonischen Rhythmuskataloge verwenden „V“ für *alle Oberstimmen*. In LayerPlan ist „V“ eine
  *Tonabsicht* (auflösender Verbindungston). In allen P1-Daten sind beide getrennt: `ref.basis` (B, Q, A1…A3, A*, V, V-, NX, K-…)
  und `absicht` (A/T/V/F/U). Oktav- und Diatonikverschiebungen sind getrennte Zahlenfelder – keine Mehrdeutigkeit wie bei „T+12“.
- **AM-ERRATA** bleibt verbindlich: T+12 kommt in P1 nicht vor; AM-R06 wird nicht als LH/RH-Modell verwendet.
- **XM-R18 Tuba-Tapsen** bleibt zurückgestellt: B-1 (Schritt 3) führt nicht schrittweise zum folgenden Q (Schritt 4), NX (Schritt 11)
  zielt auf einen künftigen Bass, obwohl Schritt 12 noch Q des laufenden Akkords ist. Ohne geklärte Zielauflösung keine Ausgabe,
  keine Grundtonvereinfachung.
- **JW-R10 Fanfaren-Auftakt** ist eine HM-Rhythmusvorlage ohne Tonhöhen; JW-M04 ist deaktiviert, JW-M41 hat zehn Noten.
  Keine dieser Quellen wird als Trompetenfanfare ausgegeben.
- **Kontextvoicings:** Katalogvorlagen ohne Quellvoicing (JW-H56, JW-H61, JB-H04, JB-H03) erhalten für Studien ein ausdrücklich als
  eigene Realisierung gekennzeichnetes Voicing (`voicing_herkunft` in jeder Studie).

## Berücksichtigte Befunde der Qualitätsrevision (600748d)

- Texturen nur aus den **empfohlenen Bündeln** der jeweiligen Harmonie kombinieren (z. B. AM-H03: R08 + R01, kein Bass) – die Studien
  verwenden für jedes Modul seine empfohlenen Harmonien und deren Kontextrollen.
- **Ganze kurze Zellen** wiederholen sich stabil bis zur Phrasenfälligkeit; kein neuer Materialwurf je Umlauf.
- **Reale Flächenhistorie / physische Gemeinsamtöne:** Töne über Harmoniegrenzen nur, wenn sie im Folgeakkord liegen (Befund XM-H46/E über D-maj7).
- **Keine neue Totzone**: Ruhe entsteht durch passende Texturen und ganze Figuren; keine Y-Schwellen.
- Lange Verläufe werden nicht abgeschnitten (AM-R22-Phase, JG-H-065 mit sechs Takten).
