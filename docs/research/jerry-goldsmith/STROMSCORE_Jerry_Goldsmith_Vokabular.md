# STROMSCORE – Jerry Goldsmith: Kanonisches musikalisches Vokabular

Version 1.0 · 29.11.2026 · Implementierungsbibliothek für das Komponistenprofil „Jerry Goldsmith“ im gemeinsamen STROMSCORE-Kompositionskern.

Diese Datei ist eigenständig verständlich. Sie enthält ausschließlich eigenständig konstruierte, Goldsmith-inspirierte Vorlagen. Keine Vorlage rekonstruiert ein bekanntes Goldsmith-Thema oder eine Partiturstelle. Belegte Verfahren, Interpretationen und eigene Konstruktionen sind pro Vorlage gekennzeichnet. Die wissenschaftliche Grundlage steht in `STROMSCORE_Jerry_Goldsmith_Forschung_Konsolidiert.md`, die Prüfergebnisse in `JG_Qualitaetspruefung.md`. Dieselben Daten liegen maschinenlesbar in `JG_Vokabular.json`.

## Inhalt

1. Konventionen
2. Profilidentität innerhalb der STROMSCORE-Palette
3. Rollenmodell, Drone und gehaltene Oberstimme
4. Allgemeine Regeln für Pausen, Auslassungen und Präferenzen
5. Harmonievorlagen JG-H (77)
6. Rhythmische Grundformen JG-R (36)
7. Bassgrundformen JG-B (26)
8. Geordnete Ostinato- und Sequencer-Figuren JG-Q (22)
9. Tupfer-Motive JG-TU (22)
10. Gegenstimmen und Hauptmelodien JG-M (32)
11. Koordinierte Schichtmodelle JG-P (18)
12. Entwicklungsoperationen JG-E (16)
13. Musikalische Studien JG-S (36)
14. XYZ-Abdeckung
15. Kennzeichnung neuer Engine-Anforderungen
16. Quellen-IDs

## 1. Konventionen

| Thema | Festlegung |
|---|---|
| Zeitbasis | 960 PPQ, gemeinsames DAW-Raster 4/4; 1 Takt = 3840 Ticks, Viertel = 960, Achtel = 480, Sechzehntel = 240, Triolenachtel = 320 |
| Ticks in Tabellen | absolute Ticks ab Vorlagenbeginn; in Klammern Takt/Zählzeit (T2/3.5 = Takt 2, Zählzeit 3+) |
| Tonhöhen | MIDI-Nummer, C4 = 60; Namen mit ♯/♭ (Enharmonik nur Anzeige, maßgeblich ist die Tonklasse) |
| Referenzlage | Alle Vorlagen sind in einer Referenzlage notiert und transponierbar, sofern nicht anders vermerkt. Transposition ändert keine Vorlagenidentität; Varianten, die sich nur durch Transposition unterscheiden würden, sind nicht als eigene Vorlagen geführt. |
| Akkordsymbole | Grundton + Qualität; `X/Y` = X über Bass Y; `X|Y` = Klang X als autorisierte Schicht über Basis Y; `{…}` = explizite Tonmenge ohne Akkordnamen (Felder, Cluster, Reihensegmente); `Q3`/`Q4` = Quartenschichtung; `Qn5` = Quintschichtung; `5` = leere Quinte |
| Bass | Der tiefste Ton jedes Voicings ist der verbindliche Bass der Vorlage. |
| Gehaltene Töne | Gleiche MIDI-Tonhöhe in aufeinanderfolgenden Voicings derselben Vorlage = physisch gehalten, d. h. kein neues Note-on. |
| Velocity | Werte 1–127; in Rhythmus-, Bass- und Figurvorlagen relative Akzentstruktur, die mit dem Intensitätsfaktor skaliert werden darf |
| Dauern | Gate-Dauer jeder einzelnen Note in Ticks; Lücken sind Bestandteil der Vorlage |
| Periode | Länge in Ticks, nach der eine Vorlage zyklisch wiederkehrt; unabhängig vom Taktraster, startet bei Akkordwechseln NICHT neu |
| XYZ | X Färbung (0 dunkel – 1 hell), Y Intensität (0 zurückhaltend – 1 kraftvoll), Z Unruhe (0 stabil – 1 unruhig). Angaben sind Eignungsbereiche, keine Grenzen. „alle“ = über den ganzen Bereich geeignet. |
| Evidenz | N = nachvollziehbar nachgewiesenes Verfahren · I = begründete Interpretation · H = plausible, nicht ausreichend belegte Hypothese · E = eigenständige algorithmische Konstruktion für STROMSCORE. Bei Mischangaben bezieht sich der erste Code auf das Verfahren, der zweite auf die konkrete Ausführung. |

### Tonabsichten

| Code | Bedeutung | Bedingung in dieser Bibliothek |
|---|---|---|
| A | Akkordton | Tonklasse im gültigen Klangsymbol |
| T | zulässiger Ton des lokalen Kontextes | Tonklasse im deklarierten lokalen Tonvorrat |
| V | auflösender Verbindungs-/Durchgangston | im Tonvorrat, nächster Ton derselben Rolle liegt 1–2 Halbtöne entfernt und ist Akkordton |
| F | festgehaltener oder fremder Ton | nur mit ausdrücklicher Autorisierung (Liegeton, Orgelpunkt, Fremdton-Liegeton) für genau diese Tonklasse und Zeitspanne |
| U | unaufgelöst bzw. eigenständige autorisierte Struktur | nur mit ausdrücklicher Autorisierung (Fremdschicht G8, Cluster, unaufgelöster Einzelton) |

F und U sind keine Pauschalerlaubnis für Chromatik: jede Autorisierung nennt Tonklasse, Grund und Gültigkeitsbereich. Wo ein Tonvorrat „chromatisch“ heißt (Reihenfelder, Cluster, Superposition), ist das ausdrücklich deklariert.

## 2. Profilidentität innerhalb der STROMSCORE-Palette

Was das Goldsmith-Profil von den vorhandenen Profilen (Neutral SCORE, Barry, Williams, Herrmann, Morricone, Dark Synth, POP/ROCK) unterscheiden soll – als Gewichtung, nicht als Ausschluss:

| Ebene | Goldsmith-Profil bevorzugt | Abgrenzung (Gemeinsamkeiten ausdrücklich zugelassen) |
|---|---|---|
| Harmonik | Gemeinsamtonbasierte Pendel (G1, G9), Tritonuspaare mit korrekter Qualität (G2), Kleinterzketten in einer oktatonischen Sammlung (G3), Mediantik mit gehaltener Spitze (G4), vier Liegeton-Typen (G5), autorisierte Fremdschichten (G8), Heartstring/Downstep (HS/DS) | Herrmann: statischere Akkordobjekte und Zellrepetition; Williams: stärker funktional-leitmotivisch; Barry: diatonisch-breiter, weniger Fremdschicht; Morricone: klangfarbenmodularer |
| Rhythmik | Akzentmasken und eigene Perioden (5, 7, 11, 13 Einheiten) im konstanten 4/4; Kraft über langsame Asymmetrie (3+3+2 Viertel); Rhythmusstopp als Formmittel | Carpenter: gleichförmige, lange Sequenzen; Goldsmith: Akzentverschiebung und Phasendrift |
| Motivik | Wenige, identitätsfeste Zellen (Rhythmus + Intervall), die umgefärbt, verdichtet, großterz-transponiert und als Echo zwischen Rollen weitergegeben werden | Williams: längere Themen; Morricone: Zellpermutation – bei Goldsmith ist Ordnung oft Identität (Reihen) |
| Schichtung | Patton-Prinzip: unabhängige Ideen, einzeln und gleichzeitig kombinierbar; Schönheit und Bedrohung in derselben Textur | Morricone teilt die Modularität; Goldsmith verklammert Schichten enger motivisch/harmonisch |
| Dialog | Musik darf lange aus ein bis zwei Rollen bestehen; Stille ist Gestaltungsmittel | gemeinsam mit Barry und Herrmann |

## 3. Rollenmodell, Drone und gehaltene Oberstimme

| Kanal | Rolle | Kürzel | Goldsmith-Funktion in dieser Bibliothek |
|---|---|---|---|
| 1 | Lange Fläche | LF | Pendel- und Liegeklänge, gehaltene Oberstimme (Liegeton Typ 2/3/4), Cluster, Reihensegmente |
| 2 | Kurze Fläche | KF | Stoßakkorde auf Akzentmasken, Fremdschicht der Superposition, Fremdquinte |
| 3 | Langer Bass | LB | Drone/Orgelpunkt (Liegeton Typ 1), verbindlicher Bass der Harmonievorlagen, Ritualbass |
| 4 | Kurzer Bass | KB | Ostinati mit eigener Periode, isolierte Oktavfälle, Antwortbass |
| 5 | Arpeggio / rhythmische Figur | AR | Reihen- und Zellostinati, Akkordton-Puls, Flüster-/Tick-Tack-Puls, Echo-Zelle |
| 6 | Tupfer | TU | seltene Einzelereignisse, Echo-Antworten, Erinnerungsfragmente; darf vollständig schweigen |
| 7 | Stich / Akzent | ST | fester Trigger MIDI-Note 36 (nie transponiert) oder kurzer monophoner harmonischer Akzent; Standard: schweigt |
| 8 | Gegenstimme | GS | Echo-Empfänger, Seufzer, Gegenbewegung, Liegeton als Gegenstimme; optional |
| 9 | Hauptmelodie | HM | lyrische Bögen, Keimzellen, Ritual-Monodie; optional, standardmäßig aus |

**Drone innerhalb der neun Rollen:** Ein unabhängiger Drone ist LB im Pedalmodus (JG-B-001, -002, -018) oder – ohne LB – der tiefste LF-Ton mit eigener Lebensdauer. Er autorisiert für seine Lebensdauer die eigene Tonklasse als F (Orgelpunkt).

**Gehaltene Oberstimme innerhalb der neun Rollen:** Entweder die höchste LF-Stimme, die bei Akkordwechseln physisch liegen bleibt (z. B. JG-H-028, -039, -042, -052), oder GS als Liegeton (JG-M-010, -025). Beide Varianten benötigen keinen zusätzlichen Ausgang.

Es gibt keine obligatorische Rolle und keine obligatorische Vollbesetzung. HM und GS sind optional, auch TU, AR, KB und ST dürfen über beliebig lange Zeit schweigen.

## 4. Allgemeine Regeln für Pausen, Auslassungen und Präferenzen

Die folgenden Regeln sind Präferenzen. Es gibt keine starren Aktivitätsquoten, keine obligatorischen Pausen und keine globalen Rollenverbote.

1. **Auslassbarkeit:** In jeder Harmonievorlage dürfen LB und alle Mittelstimmen außer gehaltenen Gemeinsamtönen entfallen; eine Vorlage bleibt identifizierbar, solange Bass und Gemeinsamton- bzw. Liegetonstimme erhalten sind. Bei Feld-, Cluster- und Reihenvorlagen darf jeder Einzelton entfallen, nicht aber die deklarierte Ordnung (Reihen) oder der Einsatzaufbau (additive Cluster).
2. **Pausen in Perioden:** Pausen, die Teil einer Rhythmus-, Bass- oder Figurvorlage sind, gehören zur Identität und werden nicht aufgefüllt.
3. **Dialogtauglichkeit:** Unter Dialog bevorzugt das Profil LF/LB/GS-Liegetöne und seltene TU-Ereignisse; das ist eine Gewichtung, kein Verbot dichterer Vorlagen.
4. **Stille:** Jede Rolle darf über beliebig viele Takte schweigen. Auch eine vollständige Pause aller Rollen außer einer Fläche oder eines Drones ist zulässig (vgl. Coma, Q-CRICH).
5. **Ostinati:** Perioden laufen über Akkord- und Phrasenwechsel weiter; Tonhöhen werden zum Anschlagszeitpunkt aus der gültigen Harmonie bestimmt.
6. **Fremdschichten:** Höchstens eine autorisierte Fremdschicht gleichzeitig (Präferenz). Die Basisschicht einer Superposition bleibt intern konsonant.
7. **Echo:** Echos sind optional. Eine Antwort darf fragmentiert sein oder ausbleiben; es gibt keine Echo-Akkumulation als Pflicht.
8. **ST:** Fester Stich = MIDI-Note 36. Harmonischer Stich = ein kurzer Ton (monophon), der als Akkordton (A) oder autorisierter Ton gelten muss.
9. **Spieltechniken:** Triller, Glissandi, Pitch-Bend-Effekte, col legno, Flageoletts, Echoplex- oder Blaster-Beam-Klang werden nicht durch Ersatz-MIDI-Ereignisse imitiert. Ausgeschriebene Echos sind kompositorische Ereignisse, kein Audioeffekt.

## 5. Harmonievorlagen JG-H

Jede Vorlage: Klangfolge mit verbindlichem Voicing (tief → hoch), Bass, Dauer, physisch gehaltenen Tönen, Gemeinsamtönen und Stimmbewegung. Bei mehr als einem Klang ist die Folge zyklisch (letzter → erster Klang), sofern nicht anders vermerkt.

| ID | Name | Modell | Klänge | Periode (Viertel) | XYZ (X / Y / Z) | Evidenz |
|---|---|---|---|---|---|---|
| JG-H-001 | Moll-Terzpaar-Pendel, Gemeinsamton oben | G1 | 2 | 16 | 0.0–0.45 / 0.0–0.6 / 0.1–0.6 | E |
| JG-H-002 | Moll-Terzpaar über liegendem Grundton (Pedal-Lesart) | G1+G5 | 2 | 16 | 0.2–0.55 / 0.0–0.5 / 0.0–0.4 | E |
| JG-H-003 | Moll-Terzpaar, steigende Oberstimme | G1 | 2 | 16 | 0.3–0.7 / 0.0–0.5 / 0.2–0.6 | E |
| JG-H-004 | Hexatonischer Pol (kein Gemeinsamton) | G1-Pol | 2 | 16 | 0.1–0.5 / 0.2–0.8 / 0.3–0.8 | E |
| JG-H-005 | Hexatonischer Zyklus (PL-Kette) | G1-Zyklus | 6 | 36 | 0.3–0.8 / 0.0–0.6 / 0.2–0.6 | E |
| JG-H-006 | Großterzzyklus Moll (Dm–F♯m–B♭m) | G1-Zyklus | 3 | 24 | 0.0–0.4 / 0.2–0.7 / 0.2–0.7 | E |
| JG-H-007 | Moll-Terzpaar mit Sexte im Rahmen | G1-Farbe | 2 | 16 | 0.2–0.6 / 0.0–0.5 / 0.2–0.5 | E |
| JG-H-008 | Dominantsept-Tritonuspaar, zwei Haltetöne | G2a | 2 | 8 | 0.2–0.6 / 0.4–0.9 / 0.5–1.0 | E |
| JG-H-009 | Halbvermindertes Tritonuspaar | G2b | 2 | 8 | 0.0–0.4 / 0.0–0.6 / 0.4–0.9 | E |
| JG-H-010 | Gemischtes Tritonuspaar Dominant/halbvermindert | G2c | 2 | 8 | 0.1–0.5 / 0.2–0.7 / 0.4–0.9 | E |
| JG-H-011 | Moll-Septakkorde im Tritonus (kein Gemeinsamton) | G2d | 2 | 8 | 0.0–0.4 / 0.3–0.8 / 0.6–1.0 | E |
| JG-H-012 | Verminderter Septakkord mit Tritonus-Bassdeutung | G2e | 2 | 16 | 0.0–0.3 / 0.0–0.5 / 0.3–0.7 | E |
| JG-H-013 | Kleinterzkette Dur/Moll abwärts (sammlungsintern) | G3a | 4 | 32 | 0.2–0.6 / 0.2–0.7 / 0.3–0.7 | N (Bewegungstyp) / E (Qualitäten) |
| JG-H-014 | Kleinterzkette Moll aufwärts | G3a | 4 | 32 | 0.0–0.4 / 0.3–0.8 / 0.4–0.8 | E |
| JG-H-015 | Dominantseptakkord-Kleinterzkette | G3c | 4 | 16 | 0.1–0.5 / 0.5–1.0 / 0.6–1.0 | E |
| JG-H-016 | Sammlungswechsel durch Halbtonrückung | G3b | 4 | 32 | 0.0–0.4 / 0.3–0.8 / 0.5–0.9 | E/H |
| JG-H-017 | Oktatonisches Doppelfeld C|F♯ (Polychord) | G3-Feld | 1 | 16 | 0.3–0.7 / 0.3–0.9 / 0.4–0.8 | E |
| JG-H-018 | Tritonus-Dreiklangspaar Dur↔Dur | G3/G2 | 2 | 8 | 0.4–0.9 / 0.5–1.0 / 0.5–1.0 | E |
| JG-H-019 | Großterz-Mediante abwärts mit gehaltener Oberstimme | G4 | 2 | 16 | 0.5–0.9 / 0.0–0.7 / 0.0–0.4 | E |
| JG-H-020 | Großterz-Mediante aufwärts (Aufschluss) | G4 | 2 | 16 | 0.6–1.0 / 0.2–0.9 / 0.0–0.4 | E |
| JG-H-021 | Kleinterz-Mediante abwärts (gleichgeschlechtlich) | G4 | 2 | 16 | 0.6–1.0 / 0.0–0.6 / 0.1–0.5 | E |
| JG-H-022 | Kleinterz-Mediante aufwärts | G4 | 2 | 16 | 0.4–0.7 / 0.0–0.6 / 0.1–0.5 | E |
| JG-H-023 | Doppelt chromatische Mediante (Fremdklang) | G4-dc | 2 | 16 | 0.3–0.7 / 0.0–0.6 / 0.3–0.7 | E |
| JG-H-024 | Großterzkreis Dur abwärts (übermäßiger Zyklus) | G4-Zyklus | 3 | 24 | 0.6–1.0 / 0.3–1.0 / 0.1–0.5 | E |
| JG-H-025 | Lydische Weite über Tonikabass | G4-lyd | 2 | 16 | 0.7–1.0 / 0.0–0.8 / 0.0–0.4 | E |
| JG-H-026 | Typ 1: Bass-Orgelpunkt mit wechselnder Oberharmonik (Moll) | G5-1 | 4 | 32 | 0.0–0.5 / 0.2–0.8 / 0.0–0.5 | N (Verfahren) / E (Akkorde) |
| JG-H-027 | Typ 1: Halbton-Nachbarklänge über Orgelpunkt | G5-1 | 4 | 32 | 0.1–0.5 / 0.0–0.6 / 0.3–0.7 | E |
| JG-H-028 | Typ 2: hoher Liegeton über wechselnder Harmonie (konsonant gedeutet) | G5-2 | 5 | 40 | 0.5–0.9 / 0.0–0.5 / 0.0–0.5 | N (Verfahren) / E (Akkorde) |
| JG-H-029 | Typ 2: hoher Liegeton wird Fremdton, dann Akkordton | G5-2 | 3 | 24 | 0.1–0.4 / 0.0–0.5 / 0.2–0.6 | E |
| JG-H-030 | Typ 3: Mittellagen-Liegeton mit Halbtonhebung (ohne Harmonie) | G5-3 | 3 | 24 | 0.0–0.3 / 0.0–0.3 / 0.2–0.6 | N |
| JG-H-031 | Typ 3 über tiefem Orgelpunkt (wandernde Mittelstimme) | G5-3+1 | 4 | 32 | 0.0–0.4 / 0.0–0.5 / 0.2–0.6 | E |
| JG-H-032 | Typ 4: Liegeton plus lyrische Linie mit übermäßiger Quinte | G5-4 | 3 | 24 | 0.3–0.6 / 0.0–0.5 / 0.2–0.5 | N (Verfahren) / E (Akkorde) |
| JG-H-033 | Tonika-Pedal-Prolongation (zwei Ideen über einem Bass) | G5-1 | 4 | 32 | 0.6–1.0 / 0.1–0.7 / 0.0–0.3 | N |
| JG-H-034 | Halbton-Superposition: Moll-Septakkord über Dur | G8a | 1 | 16 | 0.0–0.4 / 0.3–0.9 / 0.4–0.9 | N (Verfahren) |
| JG-H-035 | Feste Fremdschicht über wandernder Basis | G8b | 3 | 24 | 0.0–0.3 / 0.2–0.8 / 0.4–0.8 | N (Verfahren) / E |
| JG-H-036 | Großterz-Superposition über Sextakkord-Orgelpunkt | G8c | 1 | 16 | 0.1–0.5 / 0.0–0.6 / 0.2–0.6 | I |
| JG-H-037 | Moll-Fremdschicht einen Halbton tiefer (kalte Kontamination) | G8d | 1 | 16 | 0.0–0.3 / 0.2–0.7 / 0.4–0.8 | E |
| JG-H-038 | Reduzierte Superposition: Fremdquinte über Dur | G8e | 1 | 16 | 0.2–0.5 / 0.0–0.4 / 0.3–0.7 | E |
| JG-H-039 | Wiegenlied-Harmonik mit Halbton-Fremdton oben | G8f | 4 | 32 | 0.4–0.8 / 0.0–0.4 / 0.2–0.6 | E |
| JG-H-040 | Ganzton-Mollpendel in Grundstellung (Mixtur) | G9a | 2 | 16 | 0.1–0.5 / 0.0–0.7 / 0.0–0.4 | N |
| JG-H-041 | Ganzton-Mollpendel mit Gegenbewegung im Bass | G9b | 2 | 16 | 0.1–0.5 / 0.0–0.6 / 0.0–0.4 | E |
| JG-H-042 | Ganzton-Mollpendel mit add9 und gemeinsamem F | G9c | 2 | 16 | 0.2–0.6 / 0.0–0.5 / 0.0–0.3 | E |
| JG-H-043 | Mixolydisches Ganztonpendel über Pedal (hell) | G9d | 2 | 16 | 0.6–1.0 / 0.0–0.6 / 0.0–0.3 | E |
| JG-H-044 | Halbtonrückung Moll → Dur (Aufschluss) | G10a | 2 | 16 | 0.3–0.8 / 0.2–0.8 / 0.2–0.5 | N (Bewegungstyp) |
| JG-H-045 | Halbtonrückung Dur → Moll abwärts (Verdunklung) | G10b | 2 | 16 | 0.1–0.4 / 0.0–0.6 / 0.2–0.6 | E |
| JG-H-046 | Additiver Ganzton-Paarcluster über eine None | G11a | 4 | 20 | 0.0–0.4 / 0.1–0.7 / 0.4–0.9 | N (Verfahren) |
| JG-H-047 | Additiver Diatonik-Cluster (weich, fragil) | G11b | 4 | 20 | 0.3–0.7 / 0.0–0.4 / 0.1–0.5 | E |
| JG-H-048 | Additiver Halbtoncluster tief (Bedrohung) | G11c | 4 | 20 | 0.0–0.2 / 0.2–0.8 / 0.4–0.9 | E |
| JG-H-049 | Mystery-Topos i → ♭VI6 | G12a | 2 | 16 | 0.3–0.6 / 0.0–0.5 / 0.0–0.4 | N (allgemeiner Hollywood-Topos, nicht Goldsmith-spezifisch) |
| JG-H-050 | Mystery-Pedal i → ♭VI6 → iv6/4 → i | G12b | 4 | 32 | 0.3–0.6 / 0.0–0.5 / 0.0–0.3 | E |
| JG-H-051 | Heartstring: I – iv6 – I mit ♭6-Färbung | HS-a | 3 | 24 | 0.5–0.9 / 0.0–0.5 / 0.0–0.3 | N (Schema) / E (Satz) |
| JG-H-052 | Heartstring: IV – iv – I (absteigende Mittelstimme) | HS-b | 3 | 24 | 0.5–0.9 / 0.1–0.6 / 0.0–0.3 | N (Schema) / E |
| JG-H-053 | Downstep-Modulation (eigene Definition) | DS | 4 | 24 | 0.5–0.8 / 0.2–0.7 / 0.0–0.4 | E/H |
| JG-H-054 | Moll-Linienklischee mit chromatischer Innenstimme | LY-a | 4 | 32 | 0.2–0.6 / 0.0–0.5 / 0.0–0.4 | E |
| JG-H-055 | Nostalgisches Jazzpendel m9 ↔ maj7♯11 | LY-b | 2 | 16 | 0.4–0.7 / 0.0–0.5 / 0.0–0.3 | I/E |
| JG-H-056 | Halbverminderte Moll-Kadenz, offen endend | LY-c | 3 | 16 | 0.3–0.6 / 0.0–0.6 / 0.1–0.4 | E |
| JG-H-057 | Einsamkeit: leere Quinte mit Sekundfärbung | LY-d | 3 | 24 | 0.3–0.7 / 0.0–0.3 / 0.0–0.3 | E |
| JG-H-058 | Lyrische Dur-maj9-Parallelführung (Hoffnung) | LY-e | 3 | 24 | 0.7–1.0 / 0.2–0.8 / 0.0–0.3 | E |
| JG-H-059 | Wiegenlied konsonant (I–vi–ii7–V7sus4) | LY-f | 4 | 16 | 0.6–1.0 / 0.0–0.4 / 0.0–0.3 | I |
| JG-H-060 | Wiegenlied mit fremder Mediante (unheimlich-schön) | LY-g | 3 | 24 | 0.4–0.8 / 0.0–0.4 / 0.1–0.5 | E |
| JG-H-061 | Tragische Monumentalität i – ♭VI – ♭II6 – V | LY-h | 4 | 32 | 0.0–0.4 / 0.6–1.0 / 0.0–0.4 | E |
| JG-H-062 | Gleichnamige Umfärbung Dur → Moll → Dur | LY-i | 3 | 24 | 0.3–0.7 / 0.0–0.6 / 0.2–0.6 | E |
| JG-H-063 | Ritual: leere Quinte über Tritonus-Bass | RI-a | 2 | 16 | 0.0–0.3 / 0.4–1.0 / 0.0–0.4 | E |
| JG-H-064 | Phrygisches Ritual i – ♭II/i | RI-b | 3 | 24 | 0.0–0.4 / 0.2–0.9 / 0.0–0.4 | E |
| JG-H-065 | Modaler Moll-Choral ohne Leitton | RI-c | 5 | 24 | 0.0–0.5 / 0.4–1.0 / 0.0–0.3 | E |
| JG-H-066 | Quartenschichtung, parallel verschoben (archaisch) | RI-d | 3 | 24 | 0.0–0.4 / 0.0–0.7 / 0.1–0.5 | H/E |
| JG-H-067 | Bordun-Feld für monodische Linie | RI-e | 1 | 16 | 0.0–0.3 / 0.0–0.8 / 0.0–0.4 | E |
| JG-H-068 | Quintschichtung parallel (kosmische Weite) | SF-a | 3 | 24 | 0.6–1.0 / 0.0–0.8 / 0.0–0.3 | E |
| JG-H-069 | Übermäßiger Großsept-Schimmer über Tonika | SF-b | 3 | 24 | 0.7–1.0 / 0.0–0.6 / 0.2–0.5 | E |
| JG-H-070 | Reihe A, vertikal in Trichorde segmentiert | G7c | 4 | 16 | 0.0–0.4 / 0.0–0.6 / 0.3–0.8 | N (Verfahren) / E (Reihe) |
| JG-H-071 | Reihe A, vertikal in Tetrachorde segmentiert | G7c | 3 | 24 | 0.0–0.4 / 0.2–0.7 / 0.3–0.8 | E |
| JG-H-072 | Reihe B als Dyadenfeld | G7c | 6 | 24 | 0.0–0.5 / 0.0–0.4 / 0.2–0.7 | E |
| JG-H-073 | Pantriadisches Dreiklangsgleiten | PT-a | 4 | 16 | 0.2–0.6 / 0.6–1.0 / 0.5–1.0 | I |
| JG-H-074 | Halbverminderte Parallelkette abwärts | PT-b | 3 | 16 | 0.0–0.4 / 0.2–0.7 / 0.5–0.9 | H/E |
| JG-H-075 | Moll-Mediante i – ♭vi – i (dunkle Monumentalität) | PT-c | 3 | 24 | 0.0–0.3 / 0.5–1.0 / 0.0–0.4 | E |
| JG-H-076 | Helle Großterzkette im Wechselrhythmus (6-Viertel-Periode) | G4-Zyklus | 3 | 6 | 0.6–1.0 / 0.2–1.0 / 0.6–1.0 | E |
| JG-H-077 | Ganzton-Schimmer: übermäßige Dreiklänge über liegendem C | WT-a | 2 | 8 | 0.6–0.95 / 0.0–0.6 / 0.5–1.0 | E |

### JG-H-001 · Moll-Terzpaar-Pendel, Gemeinsamton oben

**Modell:** G1 · **Funktion:** Dunkles, ambivalentes Pendel zweier Molldreiklänge im Großterzabstand; A bleibt als Mittelstimme liegen, Rahmen bewegt sich gegenläufig im Halbton.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm | D F A | D3 (50) F4 (65) A4 (69) D5 (74) | D3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F♯m | C♯ F♯ A | F♯2 (42) F♯4 (66) A4 (69) C♯5 (73) | F♯2 | 8 Viertel = 7680 Ticks (ab 7680) | A4 | A | -8 +1 +0 -1 |
| ↺ | F♯m → Dm | | | | | A4 | A | +8 -1 +0 +1 |

- **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (Voicing), LB (Bass)
- **Register:** Bass F♯2, Spitze D5
- **XYZ-Eignung:** X 0.0–0.45 · Y 0.0–0.6 · Z 0.1–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-002, JG-H-007, JG-H-026
- **Kombination:** Schichtmodelle: JG-P-004; Studien: JG-S-023, JG-S-033
- **Evidenz:** E · **Quelle:** Q-LEHM-S, Q-SCHW
- **Hinweis:** Tonikazentrum bewusst offen. Ohne Bass in LB als reine LF-Fläche spielbar.

### JG-H-002 · Moll-Terzpaar über liegendem Grundton (Pedal-Lesart)

**Modell:** G1+G5 · **Funktion:** Wie G1, aber der Bass D bleibt liegen; der zweite Klang wird dadurch zu einem schwebenden Dmaj7-Klang (F♯m über D).

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm | D F A | D2 (38) D3 (50) F4 (65) A4 (69) D5 (74) | D2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F♯m/D | C♯ D F♯ A | D2 (38) D3 (50) F♯4 (66) A4 (69) C♯5 (73) | D2 | 8 Viertel = 7680 Ticks (ab 7680) | D2, D3, A4 | D A | +0 +0 +1 +0 -1 |
| ↺ | F♯m/D → Dm | | | | | D2, D3, A4 | D A | +0 +0 -1 +0 +1 |

- **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB (Pedal)
- **Register:** Bass D2, Spitze D5
- **XYZ-Eignung:** X 0.2–0.55 · Y 0.0–0.5 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-001, JG-H-028
- **Kombination:** Studien: JG-S-023
- **Evidenz:** E · **Quelle:** Q-LEHM-S, Q-RICH
- **Hinweis:** Zweiter Klang klingt als Dmaj7 – „schön und fremd zugleich“.

### JG-H-003 · Moll-Terzpaar, steigende Oberstimme

**Modell:** G1 · **Funktion:** Gemeinsamton A liegt in der Mitte, die Oberstimme steigt F→F♯: aufhellende, fragende Bewegung bei gleicher Harmonik.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm | D F A | D3 (50) D4 (62) A4 (69) F5 (77) | D3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F♯m | C♯ F♯ A | F♯2 (42) C♯4 (61) A4 (69) F♯5 (78) | F♯2 | 8 Viertel = 7680 Ticks (ab 7680) | A4 | A | -8 -1 +0 +1 |
| ↺ | F♯m → Dm | | | | | A4 | A | +8 +1 +0 -1 |

- **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF
- **Register:** Bass F♯2, Spitze F♯5
- **XYZ-Eignung:** X 0.3–0.7 · Y 0.0–0.5 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-001
- **Kombination:** —
- **Evidenz:** E · **Quelle:** Q-LEHM-S

### JG-H-004 · Hexatonischer Pol (kein Gemeinsamton)

**Modell:** G1-Pol · **Funktion:** Maximale Fremdheit bei weicher Stimmführung: Cm → E-Dur, jede Stimme bewegt sich um einen Halbton.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cm | C E♭ G | C3 (48) C4 (60) E♭4 (63) G4 (67) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E | E A♭ B | E2 (40) B3 (59) E4 (64) A♭4 (68) | E2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | -8 -1 +1 +1 |
| ↺ | E → Cm | | | | | — | — | +8 +1 -1 -1 |

- **Tonvorrat:** hexatonisch {C D♯ E G G♯ B}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, KF (als Blockakkord)
- **Register:** Bass E2, Spitze A♭4
- **XYZ-Eignung:** X 0.1–0.5 · Y 0.2–0.8 · Z 0.3–0.8
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-005
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Eigenständige Ableitung aus der hexatonischen Systematik; kein Werkbeleg.

### JG-H-005 · Hexatonischer Zyklus (PL-Kette)

**Modell:** G1-Zyklus · **Funktion:** Sechs Dreiklänge, je zwei Gemeinsamtöne, je eine Stimme im Halbton: langsames „Gleiten“ für kalte Mystery und kosmische Weite.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) G3 (55) C4 (60) E4 (64) | C3 | 6 Viertel = 5760 Ticks (ab 0) | — | — | — |
| 2 | Cm | C E♭ G | C3 (48) G3 (55) C4 (60) E♭4 (63) | C3 | 6 Viertel = 5760 Ticks (ab 5760) | C3, G3, C4 | C G | +0 +0 +0 -1 |
| 3 | A♭ | C E♭ A♭ | A♭2 (44) A♭3 (56) C4 (60) E♭4 (63) | A♭2 | 6 Viertel = 5760 Ticks (ab 11520) | C4, E♭4 | C E♭ | -4 +1 +0 +0 |
| 4 | A♭m | E♭ A♭ B | A♭2 (44) A♭3 (56) B3 (59) E♭4 (63) | A♭2 | 6 Viertel = 5760 Ticks (ab 17280) | A♭2, A♭3, E♭4 | E♭ A♭ | +0 +0 -1 +0 |
| 5 | E | E A♭ B | E2 (40) A♭3 (56) B3 (59) E4 (64) | E2 | 6 Viertel = 5760 Ticks (ab 23040) | A♭3, B3 | A♭ B | -4 +0 +0 +1 |
| 6 | Em | E G B | E2 (40) G3 (55) B3 (59) E4 (64) | E2 | 6 Viertel = 5760 Ticks (ab 28800) | E2, B3, E4 | E B | +0 -1 +0 +0 |
| ↺ | Em → C | | | | | G3, E4 | E G | +8 +0 +1 +0 |

- **Tonvorrat:** hexatonisch {C D♯ E G G♯ B}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass E2, Spitze E4
- **XYZ-Eignung:** X 0.3–0.8 · Y 0.0–0.6 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-020
- **Kombination:** Studien: JG-S-014
- **Evidenz:** E · **Quelle:** Q-LEHM-S (Zyklen allgemein)
- **Hinweis:** Kreis schließt mit Em → C (zwei Gemeinsamtöne).

### JG-H-006 · Großterzzyklus Moll (Dm–F♯m–B♭m)

**Modell:** G1-Zyklus · **Funktion:** Drei Mollklänge im Großterzabstand, jeweils ein Gemeinsamton; zyklisch ohne Tonikabevorzugung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm | D F A | D3 (50) A3 (57) D4 (62) F4 (65) | D3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F♯m | C♯ F♯ A | F♯2 (42) A3 (57) C♯4 (61) F♯4 (66) | F♯2 | 8 Viertel = 7680 Ticks (ab 7680) | A3 | A | -8 +0 -1 +1 |
| 3 | B♭m | D♭ F B♭ | B♭2 (46) B♭3 (58) D♭4 (61) F4 (65) | B♭2 | 8 Viertel = 7680 Ticks (ab 15360) | D♭4 | D♭ | +4 +1 +0 -1 |
| ↺ | B♭m → Dm | | | | | F4 | F | +4 -1 +1 +0 |

- **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass F♯2, Spitze F♯4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.2–0.7 · Z 0.2–0.7
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-001
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Gemeinsamtöne: A, C♯/D♭, F – jeder Ton des Rahmens bleibt einmal liegen.

### JG-H-007 · Moll-Terzpaar mit Sexte im Rahmen

**Modell:** G1-Farbe · **Funktion:** Dm6 ↔ F♯m: die Sexte B im ersten Klang verschärft die Ambivalenz; A liegt, B→C♯ steigt.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm6 | D F A B | D3 (50) B3 (59) F4 (65) A4 (69) | D3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F♯m | C♯ F♯ A | F♯2 (42) C♯4 (61) F♯4 (66) A4 (69) | F♯2 | 8 Viertel = 7680 Ticks (ab 7680) | A4 | A | -8 +2 +1 +0 |
| ↺ | F♯m → Dm6 | | | | | A4 | A | +8 -2 -1 +0 |

- **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯} + B
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF
- **Register:** Bass F♯2, Spitze A4
- **XYZ-Eignung:** X 0.2–0.6 · Y 0.0–0.5 · Z 0.2–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-001
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Jazzharmonische Farbe innerhalb des G1-Modells.

### JG-H-008 · Dominantsept-Tritonuspaar, zwei Haltetöne

**Modell:** G2a · **Funktion:** C7 ↔ F♯7: E und B♭/A♯ bleiben physisch liegen, C→C♯ und G→F♯ gleiten; Bass springt im Tritonus.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C7 | C E G B♭ | C3 (48) B♭3 (58) E4 (64) G4 (67) C5 (72) | C3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | F♯7 | C♯ E F♯ A♯ | F♯2 (42) A♯3 (58) E4 (64) F♯4 (66) C♯5 (73) | F♯2 | 4 Viertel = 3840 Ticks (ab 3840) | A♯3, E4 | E A♯ | -6 +0 +0 -1 +1 |
| ↺ | F♯7 → C7 | | | | | B♭3, E4 | E B♭ | +6 +0 +0 +1 -1 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, KF, LB
- **Register:** Bass G♭2, Spitze D♭5
- **XYZ-Eignung:** X 0.2–0.6 · Y 0.4–0.9 · Z 0.5–1.0
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-015, JG-H-010
- **Kombination:** Studien: JG-S-028
- **Evidenz:** E · **Quelle:** Q-HEINE (Escape oktatonisch, Qualitäten nicht belegt)
- **Hinweis:** B♭3 = A♯3 enharmonisch identisch.

### JG-H-009 · Halbvermindertes Tritonuspaar

**Modell:** G2b · **Funktion:** Cø7 ↔ F♯ø7: C und G♭/F♯ bleiben liegen, B♭→A und E♭→E bewegen sich gegenläufig.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cø7 | C E♭ G♭ B♭ | C3 (48) G♭3 (54) B♭3 (58) E♭4 (63) C5 (72) | C3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | F♯ø7 | C E F♯ A | F♯2 (42) F♯3 (54) A3 (57) E4 (64) C5 (72) | F♯2 | 4 Viertel = 3840 Ticks (ab 3840) | F♯3, C5 | C F♯ | -6 +0 -1 +1 +0 |
| ↺ | F♯ø7 → Cø7 | | | | | G♭3, C5 | C G♭ | +6 +0 +1 -1 +0 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF
- **Register:** Bass G♭2, Spitze C5
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.0–0.6 · Z 0.4–0.9
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-012
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Halbverminderte Klänge: rechtmäßig nicht spezifisch belegt, kein Stilverbot (H).

### JG-H-010 · Gemischtes Tritonuspaar Dominant/halbvermindert

**Modell:** G2c · **Funktion:** C7 ↔ F♯ø7: C und E liegen, B♭→A und G→F♯ fallen im Halbton – Verdunklung ohne Bewegung im Rahmen.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C7 | C E G B♭ | C2 (36) E3 (52) B♭3 (58) C4 (60) G4 (67) | C2 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | F♯ø7 | C E F♯ A | F♯2 (42) E3 (52) A3 (57) C4 (60) F♯4 (66) | F♯2 | 4 Viertel = 3840 Ticks (ab 3840) | E3, C4 | C E | +6 +0 -1 +0 -1 |
| ↺ | F♯ø7 → C7 | | | | | E3, C4 | C E | -6 +0 +1 +0 +1 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass C2, Spitze G4
- **XYZ-Eignung:** X 0.1–0.5 · Y 0.2–0.7 · Z 0.4–0.9
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-008
- **Kombination:** Studien: JG-S-028
- **Evidenz:** E · **Quelle:** —

### JG-H-011 · Moll-Septakkorde im Tritonus (kein Gemeinsamton)

**Modell:** G2d · **Funktion:** Cm7 → F♯m7: alle vier Oberstimmen bewegen sich um einen Halbton; maximale Entfremdung bei minimaler Bewegung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cm7 | C E♭ G B♭ | C3 (48) E♭4 (63) G4 (67) B♭4 (70) C5 (72) | C3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | F♯m7 | C♯ E F♯ A | F♯2 (42) E4 (64) F♯4 (66) A4 (69) C♯5 (73) | F♯2 | 4 Viertel = 3840 Ticks (ab 3840) | — | — | -6 +1 -1 -1 +1 |
| ↺ | F♯m7 → Cm7 | | | | | — | — | +6 -1 +1 +1 -1 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, KF
- **Register:** Bass G♭2, Spitze D♭5
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.3–0.8 · Z 0.6–1.0
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-016
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Die zwei Klänge liegen in verschiedenen oktatonischen Sammlungen; Tonvorrat daher chromatisch deklariert.

### JG-H-012 · Verminderter Septakkord mit Tritonus-Bassdeutung

**Modell:** G2e · **Funktion:** C°7 und F♯°7 sind tonmengengleich: Oberstimmen liegen vollständig, nur der Bass wechselt die Deutung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C°7 | C E♭ G♭ A | C3 (48) E♭4 (63) G♭4 (66) A4 (69) C5 (72) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F♯°7 | C D♯ F♯ A | F♯2 (42) D♯4 (63) F♯4 (66) A4 (69) C5 (72) | F♯2 | 8 Viertel = 7680 Ticks (ab 7680) | D♯4, F♯4, A4, C5 | C D♯ F♯ A | -6 +0 +0 +0 +0 |
| ↺ | F♯°7 → C°7 | | | | | E♭4, G♭4, A4, C5 | C E♭ G♭ A | +6 +0 +0 +0 +0 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (liegend), LB
- **Register:** Bass G♭2, Spitze C5
- **XYZ-Eignung:** X 0.0–0.3 · Y 0.0–0.5 · Z 0.3–0.7
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-013, JG-H-015
- **Kombination:** Schichtmodelle: JG-P-013; Studien: JG-S-020, JG-S-025
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Stimmführungsneutral; eignet sich als Drehpunkt in jede der vier Tritonus-/Kleinterz-Deutungen.

### JG-H-013 · Kleinterzkette Dur/Moll abwärts (sammlungsintern)

**Modell:** G3a · **Funktion:** D♭ → B♭m → G → Em, je acht Schläge: Dur und Moll wechseln, alle Klänge in einer oktatonischen Sammlung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | D♭ | D♭ F A♭ | D♭3 (49) A♭3 (56) D♭4 (61) F4 (65) | D♭3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | B♭m | D♭ F B♭ | B♭2 (46) B♭3 (58) D♭4 (61) F4 (65) | B♭2 | 8 Viertel = 7680 Ticks (ab 7680) | D♭4, F4 | D♭ F | -3 +2 +0 +0 |
| 3 | G | D G B | G2 (43) B3 (59) D4 (62) G4 (67) | G2 | 8 Viertel = 7680 Ticks (ab 15360) | — | — | -3 +1 +1 +2 |
| 4 | Em | E G B | E2 (40) B3 (59) E4 (64) G4 (67) | E2 | 8 Viertel = 7680 Ticks (ab 23040) | B3, G4 | G B | -3 +0 +2 +0 |
| ↺ | Em → D♭ | | | | | — | — | +9 -3 -3 -2 |

- **Tonvorrat:** oktatonisch OCT1 {C♯ D E F G G♯ A♯ B}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass E2, Spitze G4
- **XYZ-Eignung:** X 0.2–0.6 · Y 0.2–0.7 · Z 0.3–0.7
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-014, JG-H-016
- **Kombination:** Schichtmodelle: JG-P-008; Studien: JG-S-008, JG-S-025
- **Evidenz:** N (Bewegungstyp) / E (Qualitäten) · **Quelle:** Q-FAIR
- **Hinweis:** Fairweather beschreibt für Total Recall eine Dur/Moll-Terzfolge D♭–B♭–G mit Akkorddauern von acht Schlägen; Qualitäten und Fortsetzung E sind eigene Ergänzung.

### JG-H-014 · Kleinterzkette Moll aufwärts

**Modell:** G3a · **Funktion:** Cm → E♭m → F♯m → Am: steigende Mollkette, Oberstimme hält jeweils einen Ton, Spannung ohne Funktionsrichtung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cm | C E♭ G | C3 (48) G3 (55) C4 (60) E♭4 (63) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E♭m | E♭ G♭ B♭ | E♭3 (51) G♭3 (54) B♭3 (58) E♭4 (63) | E♭3 | 8 Viertel = 7680 Ticks (ab 7680) | E♭4 | E♭ | +3 -1 -2 +0 |
| 3 | F♯m | C♯ F♯ A | F♯2 (42) F♯3 (54) A3 (57) C♯4 (61) | F♯2 | 8 Viertel = 7680 Ticks (ab 15360) | F♯3 | F♯ | -9 +0 -1 -2 |
| 4 | Am | C E A | A2 (45) E3 (52) A3 (57) C4 (60) | A2 | 8 Viertel = 7680 Ticks (ab 23040) | A3 | A | +3 -2 +0 -1 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Zyklus:** nicht geschlossen; nach dem letzten Klang Fortsetzung oder Neuansatz
- **Rollen:** LF, LB
- **Register:** Bass G♭2, Spitze E♭4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.3–0.8 · Z 0.4–0.8
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-015
- **Kombination:** Studien: JG-S-023, JG-S-027
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Bei XYZ-Y hoch auch als KF-Blockfolge. Bass steigt, Oberstimmen sinken: nicht zyklisch geschlossen, Fortsetzung über JG-H-015 oder Neuansatz.

### JG-H-015 · Dominantseptakkord-Kleinterzkette

**Modell:** G3c · **Funktion:** C7 → A7 → F♯7 → E♭7: vier Dominantklänge einer Sammlung; Gemeinsamtöne werden als Haltetöne genutzt.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C7 | C E G B♭ | C3 (48) G3 (55) B♭3 (58) E4 (64) | C3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | A7 | D♭ E G A | A2 (45) G3 (55) D♭4 (61) E4 (64) | A2 | 4 Viertel = 3840 Ticks (ab 3840) | G3, E4 | E G | -3 +0 +3 +0 |
| 3 | F♯7 | C♯ E F♯ A♯ | F♯2 (42) F♯3 (54) A♯3 (58) E4 (64) | F♯2 | 4 Viertel = 3840 Ticks (ab 7680) | E4 | C♯ E | -3 -1 -3 +0 |
| 4 | E♭7 | D♭ E♭ G B♭ | E♭2 (39) G3 (55) B♭3 (58) D♭4 (61) | E♭2 | 4 Viertel = 3840 Ticks (ab 11520) | B♭3 | D♭ B♭ | -3 +1 +0 -3 |
| ↺ | E♭7 → C7 | | | | | G3, B♭3 | G B♭ | +9 +0 +0 +3 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, KF, LB
- **Register:** Bass E♭2, Spitze E4
- **XYZ-Eignung:** X 0.1–0.5 · Y 0.5–1.0 · Z 0.6–1.0
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-008
- **Kombination:** Studien: JG-S-025, JG-S-034
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Mechanische Unruhe ohne Melodie; mit KB-Ostinato kombinierbar.

### JG-H-016 · Sammlungswechsel durch Halbtonrückung

**Modell:** G3b · **Funktion:** Block 1 (Cm–A, OCT0) → Block 2 (C♯m–B♭, OCT1): der ganze Kleinterzrahmen rückt einen Halbton; kein gemeinsamer Dreiklang.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cm | C E♭ G | C3 (48) G3 (55) C4 (60) E♭4 (63) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | A | D♭ E A | A2 (45) A3 (57) D♭4 (61) E4 (64) | A2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | -3 +2 +1 +1 |
| 3 | C♯m | C♯ E G♯ | C♯3 (49) G♯3 (56) C♯4 (61) E4 (64) | C♯3 | 8 Viertel = 7680 Ticks (ab 15360) | C♯4, E4 | C♯ E | +4 -1 +0 +0 |
| 4 | B♭ | D F B♭ | B♭2 (46) B♭3 (58) D4 (62) F4 (65) | B♭2 | 8 Viertel = 7680 Ticks (ab 23040) | — | — | -3 +2 +1 +1 |
| ↺ | B♭ → Cm | | | | | — | — | +2 -3 -2 -2 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Lokale Kontexte:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯} für Viertel 0–16; oktatonisch OCT1 {C♯ D E F G G♯ A♯ B} für Viertel 16–32
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass A2, Spitze F4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.3–0.8 · Z 0.5–0.9
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-013
- **Kombination:** —
- **Evidenz:** E/H · **Quelle:** Q-LEHM-S (rechtmäßig nicht verifiziert)
- **Hinweis:** Lokale Tonvorräte: Takte 1–4 OCT0, Takte 5–8 OCT1.

### JG-H-017 · Oktatonisches Doppelfeld C|F♯ (Polychord)

**Modell:** G3-Feld · **Funktion:** Zwei Durdreiklänge im Tritonus gleichzeitig: statisches, glitzernd-fremdes Feld ohne Fortschreitung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C|F♯ | C C♯ E F♯ G A♯ | F♯2 (42) C♯3 (49) F♯3 (54) A♯3 (58) C4 (60) E4 (64) G4 (67) | F♯2 | 16 Viertel = 15360 Ticks (ab 0) | — | — | — |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (untere Schicht F♯, obere C)
- **Register:** Bass F♯2, Spitze G4
- **XYZ-Eignung:** X 0.3–0.7 · Y 0.3–0.9 · Z 0.4–0.8
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-018
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Registertrennung: F♯-Dreiklang tief, C-Dreiklang darüber.

### JG-H-018 · Tritonus-Dreiklangspaar Dur↔Dur

**Modell:** G3/G2 · **Funktion:** C ↔ F♯ (nacheinander): kein Gemeinsamton; harte, aber stimmführungsnahe Gegenbewegung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) G3 (55) C4 (60) E4 (64) G4 (67) | C3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | F♯ | C♯ F♯ A♯ | F♯2 (42) F♯3 (54) C♯4 (61) F♯4 (66) A♯4 (70) | F♯2 | 4 Viertel = 3840 Ticks (ab 3840) | — | — | -6 -1 +1 +2 +3 |
| ↺ | F♯ → C | | | | | — | — | +6 +1 -1 -2 -3 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** KF, LF
- **Register:** Bass F♯2, Spitze A♯4
- **XYZ-Eignung:** X 0.4–0.9 · Y 0.5–1.0 · Z 0.5–1.0
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-017
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-H-019 · Großterz-Mediante abwärts mit gehaltener Oberstimme

**Modell:** G4 · **Funktion:** C → A♭: C liegt oben, E→E♭ und G→A♭ – warmes Öffnen ins Weite.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) G3 (55) E4 (64) C5 (72) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | A♭ | C E♭ A♭ | A♭2 (44) A♭3 (56) E♭4 (63) C5 (72) | A♭2 | 8 Viertel = 7680 Ticks (ab 7680) | C5 | C | -4 +1 -1 +0 |
| ↺ | A♭ → C | | | | | C5 | C | +4 -1 +1 +0 |

- **Tonvorrat:** C-Dur/Moll-Mischung
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass A♭2, Spitze C5
- **XYZ-Eignung:** X 0.5–0.9 · Y 0.0–0.7 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-020, JG-H-025
- **Kombination:** —
- **Evidenz:** E · **Quelle:** Q-MURPHY-S
- **Hinweis:** Lokaler Tonvorrat: C-Dur → A♭-Dur; als Dur-Moll-Mischung lesbar.

### JG-H-020 · Großterz-Mediante aufwärts (Aufschluss)

**Modell:** G4 · **Funktion:** C → E: E liegt als Oberstimme, Staunen und Weite; Rückweg über A♭ (JG-H-019) schließt den Großterzkreis.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) G3 (55) C4 (60) E4 (64) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E | E G♯ B | E2 (40) G♯3 (56) B3 (59) E4 (64) | E2 | 8 Viertel = 7680 Ticks (ab 7680) | E4 | E | -8 +1 -1 +0 |
| ↺ | E → C | | | | | E4 | E | +8 -1 +1 +0 |

- **Tonvorrat:** hexatonisch {C D♯ E G G♯ B}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass E2, Spitze E4
- **XYZ-Eignung:** X 0.6–1.0 · Y 0.2–0.9 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-024
- **Kombination:** Studien: JG-S-035
- **Evidenz:** E · **Quelle:** Q-MURPHY-S

### JG-H-021 · Kleinterz-Mediante abwärts (gleichgeschlechtlich)

**Modell:** G4 · **Funktion:** C → A: E liegt, C→C♯ steigt, G→A steigt – helle, leicht entrückte Wendung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) C4 (60) E4 (64) G4 (67) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | A | C♯ E A | A2 (45) C♯4 (61) E4 (64) A4 (69) | A2 | 8 Viertel = 7680 Ticks (ab 7680) | E4 | E | -3 +1 +0 +2 |
| ↺ | A → C | | | | | E4 | E | +3 -1 +0 -2 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF
- **Register:** Bass A2, Spitze A4
- **XYZ-Eignung:** X 0.6–1.0 · Y 0.0–0.6 · Z 0.1–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-022
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** C und A liegen in derselben oktatonischen Sammlung (Brücke zu G3).

### JG-H-022 · Kleinterz-Mediante aufwärts

**Modell:** G4 · **Funktion:** C → E♭: G liegt, C→B♭ und E→E♭ fallen – Verdunklung bei gleichbleibendem Licht oben.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) E4 (64) G4 (67) C5 (72) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E♭ | E♭ G B♭ | E♭3 (51) E♭4 (63) G4 (67) B♭4 (70) | E♭3 | 8 Viertel = 7680 Ticks (ab 7680) | G4 | G | +3 -1 +0 -2 |
| ↺ | E♭ → C | | | | | G4 | G | -3 +1 +0 +2 |

- **Tonvorrat:** oktatonisch OCT0 {C C♯ D♯ E F♯ G A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF
- **Register:** Bass C3, Spitze C5
- **XYZ-Eignung:** X 0.4–0.7 · Y 0.0–0.6 · Z 0.1–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-021
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-H-023 · Doppelt chromatische Mediante (Fremdklang)

**Modell:** G4-dc · **Funktion:** C → A♭m: kein Gemeinsamton, aber kurze Wege (C→C♭/B, E→E♭, G→A♭) – „hell, aber unheimlich“.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) G3 (55) C4 (60) E4 (64) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | A♭m | E♭ A♭ B | A♭2 (44) A♭3 (56) B3 (59) E♭4 (63) | A♭2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | -4 +1 -1 -1 |
| ↺ | A♭m → C | | | | | — | — | +4 -1 +1 +1 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF
- **Register:** Bass A♭2, Spitze E4
- **XYZ-Eignung:** X 0.3–0.7 · Y 0.0–0.6 · Z 0.3–0.7
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-019
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** B3 = C♭4 enharmonisch.

### JG-H-024 · Großterzkreis Dur abwärts (übermäßiger Zyklus)

**Modell:** G4-Zyklus · **Funktion:** D → B♭ → G♭ → D: drei Durklänge, je ein Gemeinsamton; kosmische Weite ohne Tonika.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | D | D G♭ A | D3 (50) A3 (57) D4 (62) G♭4 (66) | D3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | B♭ | D F B♭ | B♭2 (46) B♭3 (58) D4 (62) F4 (65) | B♭2 | 8 Viertel = 7680 Ticks (ab 7680) | D4 | D | -4 +1 +0 -1 |
| 3 | G♭ | D♭ G♭ B♭ | G♭2 (42) B♭3 (58) D♭4 (61) G♭4 (66) | G♭2 | 8 Viertel = 7680 Ticks (ab 15360) | B♭3 | B♭ | -4 +0 -1 +1 |
| ↺ | G♭ → D | | | | | G♭4 | G♭ | +8 -1 +1 +0 |

- **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass G♭2, Spitze G♭4
- **XYZ-Eignung:** X 0.6–1.0 · Y 0.3–1.0 · Z 0.1–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-020
- **Kombination:** Schichtmodelle: JG-P-011; Studien: JG-S-013
- **Evidenz:** E · **Quelle:** Q-MURPHY-S (Mediantik als Staunen-Topos, sekundär)
- **Hinweis:** Gemeinsamtöne D, B♭, G♭/F♯.

### JG-H-025 · Lydische Weite über Tonikabass

**Modell:** G4-lyd · **Funktion:** C → D/C → C: der Durklang der zweiten Stufe über liegendem C erzeugt lydische Helligkeit (♯4).

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C2 (36) G3 (55) C4 (60) E4 (64) | C2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | D/C | C D F♯ A | C2 (36) F♯3 (54) A3 (57) D4 (62) | C2 | 8 Viertel = 7680 Ticks (ab 7680) | C2 | C | +0 -1 -3 -2 |
| ↺ | D/C → C | | | | | C2 | C | +0 +1 +3 +2 |

- **Tonvorrat:** C-lydisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB (Pedal)
- **Register:** Bass C2, Spitze E4
- **XYZ-Eignung:** X 0.7–1.0 · Y 0.0–0.8 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-068
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** D/C = D7 in dritter Umkehrung; hier als Farbklang ohne Auflösungsdrang.

### JG-H-026 · Typ 1: Bass-Orgelpunkt mit wechselnder Oberharmonik (Moll)

**Modell:** G5-1 · **Funktion:** D-Orgelpunkt, darüber Dm → B♭/D → Gm/D → A/D → Dm: Spannung aus den Reibungen über dem stehenden Bass.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm | D F A | D2 (38) A3 (57) D4 (62) F4 (65) | D2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | B♭/D | D F B♭ | D2 (38) B♭3 (58) D4 (62) F4 (65) | D2 | 8 Viertel = 7680 Ticks (ab 7680) | D2, D4, F4 | D F | +0 +1 +0 +0 |
| 3 | Gm/D | D G A♯ | D2 (38) A♯3 (58) D4 (62) G4 (67) | D2 | 8 Viertel = 7680 Ticks (ab 15360) | D2, A♯3, D4 | D A♯ | +0 +0 +0 +2 |
| 4 | A/D | C♯ D E A | D2 (38) A3 (57) C♯4 (61) E4 (64) | D2 | 8 Viertel = 7680 Ticks (ab 23040) | D2 | D | +0 -1 -1 -3 |
| ↺ | A/D → Dm | | | | | D2, A3 | D A | +0 +0 +1 +1 |

- **Tonvorrat:** D-harmonisch Moll
- **Autorisierte Töne:** D (Orgelpunkt)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LB (Pedal), LF
- **Register:** Bass D2, Spitze G4
- **XYZ-Eignung:** X 0.0–0.5 · Y 0.2–0.8 · Z 0.0–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-001
- **Kombination:** Studien: JG-S-022
- **Evidenz:** N (Verfahren) / E (Akkorde) · **Quelle:** Q-RICH, Q-STEIN
- **Hinweis:** A/D ist der autorisierte Pedalkonflikt (D gegen C♯).

### JG-H-027 · Typ 1: Halbton-Nachbarklänge über Orgelpunkt

**Modell:** G5-1 · **Funktion:** C-Pedal mit C → D♭/C → C → B/C: zwei chromatische Nachbardreiklänge über stehendem Bass, latent bedrohlich.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C2 (36) G3 (55) C4 (60) E4 (64) | C2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | D♭/C | C D♭ F A♭ | C2 (36) A♭3 (56) D♭4 (61) F4 (65) | C2 | 8 Viertel = 7680 Ticks (ab 7680) | C2 | C | +0 +1 +1 +1 |
| 3 | C | C E G | C2 (36) G3 (55) C4 (60) E4 (64) | C2 | 8 Viertel = 7680 Ticks (ab 15360) | C2 | C | +0 -1 -1 -1 |
| 4 | B/C | C E♭ G♭ B | C2 (36) G♭3 (54) B3 (59) E♭4 (63) | C2 | 8 Viertel = 7680 Ticks (ab 23040) | C2 | C | +0 -1 -1 -1 |
| ↺ | B/C → C | | | | | C2 | C | +0 +1 +1 +1 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Autorisierte Töne:** C (Orgelpunkt)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LB (Pedal), LF
- **Register:** Bass C2, Spitze F4
- **XYZ-Eignung:** X 0.1–0.5 · Y 0.0–0.6 · Z 0.3–0.7
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-036
- **Kombination:** —
- **Evidenz:** E · **Quelle:** Q-STEIN (Fremdklang über Orgelpunkt)
- **Hinweis:** D♭/C klingt als D♭maj7, B/C als C-Pedal unter B-Dur.

### JG-H-028 · Typ 2: hoher Liegeton über wechselnder Harmonie (konsonant gedeutet)

**Modell:** G5-2 · **Funktion:** F♯5 liegt durchgehend; darunter Bm → Gmaj7 → Em(add9) → Cmaj7♯11 → D: der Ton wird nacheinander Quinte, Septime, None, ♯11 und Terz.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Bm | D F♯ B | B2 (47) D4 (62) B4 (71) F♯5 (78) | B2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Gmaj7 | D F♯ G B | G2 (43) D4 (62) B4 (71) F♯5 (78) | G2 | 8 Viertel = 7680 Ticks (ab 7680) | D4, B4, F♯5 | D F♯ B | -4 +0 +0 +0 |
| 3 | Emadd9 | E F♯ G B | E2 (40) G3 (55) B4 (71) F♯5 (78) | E2 | 8 Viertel = 7680 Ticks (ab 15360) | B4, F♯5 | F♯ G B | -3 -7 +0 +0 |
| 4 | Cmaj7♯11 | C E F♯ G B | C2 (36) E3 (52) G3 (55) B3 (59) F♯5 (78) | C2 | 8 Viertel = 7680 Ticks (ab 23040) | G3, F♯5 | E F♯ G B | Stimmenzahl wechselt |
| 5 | D | D F♯ A | D2 (38) A3 (57) F♯4 (66) F♯5 (78) | D2 | 8 Viertel = 7680 Ticks (ab 30720) | F♯5 | F♯ | Stimmenzahl wechselt |
| ↺ | D → Bm | | | | | F♯5 | D F♯ | +9 +5 +5 +0 |

- **Tonvorrat:** B-äolisch
- **Lokale Kontexte:** B-äolisch für Viertel 0–24; C-lydisch für Viertel 24–32; B-äolisch für Viertel 32–40
- **Autorisierte Töne:** F♯ (Liegeton)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (Oberstimme gehalten), LB
- **Register:** Bass C2, Spitze F♯5
- **XYZ-Eignung:** X 0.5–0.9 · Y 0.0–0.5 · Z 0.0–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-029
- **Kombination:** Studien: JG-S-002
- **Evidenz:** N (Verfahren) / E (Akkorde) · **Quelle:** Q-FAIR (Leviathan, First Contact)
- **Hinweis:** Cmaj7♯11 verlässt H-Moll lokal (♯11 = F♯ bleibt).

### JG-H-029 · Typ 2: hoher Liegeton wird Fremdton, dann Akkordton

**Modell:** G5-2 · **Funktion:** E♭5 liegt; über Dm ist er autorisierte ♭9 (F), über Gm ♭6, über Cm Terz – Auflösung durch Harmoniewechsel statt Stimmbewegung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm | D F A | D2 (38) A3 (57) D4 (62) F4 (65) E♭5 (75) | D2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Gm | D G B♭ | G2 (43) G3 (55) B♭3 (58) D4 (62) E♭5 (75) | G2 | 8 Viertel = 7680 Ticks (ab 7680) | D4, E♭5 | D | +5 -2 -4 -3 +0 |
| 3 | Cm | C E♭ G | C2 (36) G3 (55) C4 (60) G4 (67) E♭5 (75) | C2 | 8 Viertel = 7680 Ticks (ab 15360) | G3, E♭5 | G | -7 +0 +2 +5 +0 |

- **Tonvorrat:** C-dorisch
- **Autorisierte Töne:** E♭ (Liegeton)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Zyklus:** nicht geschlossen; nach dem letzten Klang Fortsetzung oder Neuansatz
- **Rollen:** LF, GS (Liegeton)
- **Register:** Bass C2, Spitze E♭5
- **XYZ-Eignung:** X 0.1–0.4 · Y 0.0–0.5 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-040
- **Kombination:** —
- **Evidenz:** E · **Quelle:** Q-FAIR
- **Hinweis:** Die Symbole bezeichnen die Basisharmonie; E♭ ist über Dm und Gm als Liegeton autorisiert. Auflösungsfolge, nicht zyklisch.

### JG-H-030 · Typ 3: Mittellagen-Liegeton mit Halbtonhebung (ohne Harmonie)

**Modell:** G5-3 · **Funktion:** Ein einzelner Ton A3 hebt sich in langen Abständen halbtonweise (A3 → B♭3 → B3); keine Begleitung nötig.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | {A} | A | A3 (57) | A3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | {B♭} | B♭ | B♭3 (58) | B♭3 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | +1 |
| 3 | {B} | B | B3 (59) | B3 | 8 Viertel = 7680 Ticks (ab 15360) | — | — | +1 |
| ↺ | {B} → {A} | | | | | — | — | -2 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (einstimmig) oder GS
- **Register:** Bass A3, Spitze B3
- **XYZ-Eignung:** X 0.0–0.3 · Y 0.0–0.3 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-031
- **Kombination:** Schichtmodelle: JG-P-003; Studien: JG-S-001
- **Evidenz:** N · **Quelle:** Q-FAIR (Alien, Hyperschlaf)
- **Hinweis:** Tendenziell eskalierend: nur sparsam, nicht periodisch auslösen.

### JG-H-031 · Typ 3 über tiefem Orgelpunkt (wandernde Mittelstimme)

**Modell:** G5-3+1 · **Funktion:** D-Orgelpunkt, darüber Liegeton A3 → B♭3 → B3 → C4: Intervalle Quinte, kleine Sexte, große Sexte, kleine Septime.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | {D A} | D A | D2 (38) A3 (57) | D2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | {D B♭} | D B♭ | D2 (38) B♭3 (58) | D2 | 8 Viertel = 7680 Ticks (ab 7680) | D2 | D | +0 +1 |
| 3 | {D B} | D B | D2 (38) B3 (59) | D2 | 8 Viertel = 7680 Ticks (ab 15360) | D2 | D | +0 +1 |
| 4 | {D C} | C D | D2 (38) C4 (60) | D2 | 8 Viertel = 7680 Ticks (ab 23040) | D2 | D | +0 +1 |
| ↺ | {D C} → {D A} | | | | | D2 | D | +0 -3 |

- **Tonvorrat:** D-dorisch
- **Autorisierte Töne:** B♭ (Liegeton-Hebung)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LB (Pedal) + LF (Liegeton)
- **Register:** Bass D2, Spitze C4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.0–0.5 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-026
- **Kombination:** Schichtmodelle: JG-P-015; Studien: JG-S-023
- **Evidenz:** E · **Quelle:** Q-FAIR
- **Hinweis:** B♭ ist im D-Dorischen nicht enthalten und als Liegeton-Fremdton (F) autorisiert.

### JG-H-032 · Typ 4: Liegeton plus lyrische Linie mit übermäßiger Quinte

**Modell:** G5-4 · **Funktion:** G♯4 liegt: über Am als große Septime, über C+ als übermäßige Quinte, über E als Terz; eine Linie darunter endet auf dem Liegeton.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Am(maj7) | C E G♯ A | A2 (45) C4 (60) E4 (64) G♯4 (68) | A2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | C+ | C E G♯ | C3 (48) E3 (52) C4 (60) G♯4 (68) | C3 | 8 Viertel = 7680 Ticks (ab 7680) | C4, G♯4 | C E G♯ | +3 -8 -4 +0 |
| 3 | E | E G♯ B | E2 (40) B3 (59) E4 (64) G♯4 (68) | E2 | 8 Viertel = 7680 Ticks (ab 15360) | G♯4 | E G♯ | -8 +7 +4 +0 |
| ↺ | E → Am(maj7) | | | | | E4, G♯4 | E G♯ | +5 +1 +0 +0 |

- **Tonvorrat:** A-harmonisch Moll
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (Liegeton), GS (Linie)
- **Register:** Bass E2, Spitze G♯4
- **XYZ-Eignung:** X 0.3–0.6 · Y 0.0–0.5 · Z 0.2–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-054
- **Kombination:** Schichtmodelle: JG-P-018; Studien: JG-S-031
- **Evidenz:** N (Verfahren) / E (Akkorde) · **Quelle:** Q-FAIR (First Contact)
- **Hinweis:** Die konkrete Harmonik ist eigene Konstruktion.

### JG-H-033 · Tonika-Pedal-Prolongation (zwei Ideen über einem Bass)

**Modell:** G5-1 · **Funktion:** G-Pedal: G → C/G → Am7/G → G; die Pedalprogression trägt wechselnde Ideen darüber.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | G | D G B | G2 (43) D4 (62) G4 (67) B4 (71) | G2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | C/G | C E G | G2 (43) E4 (64) G4 (67) C5 (72) | G2 | 8 Viertel = 7680 Ticks (ab 7680) | G2, G4 | G | +0 +2 +0 +1 |
| 3 | Am7/G | C E G A | G2 (43) E4 (64) A4 (69) C5 (72) | G2 | 8 Viertel = 7680 Ticks (ab 15360) | G2, E4, C5 | C E G | +0 +0 +2 +0 |
| 4 | G | D G B | G2 (43) D4 (62) G4 (67) B4 (71) | G2 | 8 Viertel = 7680 Ticks (ab 23040) | G2 | G | +0 -2 -2 -1 |
| ↺ | G → G | | | | | G2, D4, G4, B4 | D G B | +0 +0 +0 +0 |

- **Tonvorrat:** G-ionisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LB (Pedal), LF
- **Register:** Bass G2, Spitze C5
- **XYZ-Eignung:** X 0.6–1.0 · Y 0.1–0.7 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-059
- **Kombination:** —
- **Evidenz:** N · **Quelle:** Q-RICH (Under Fire)

### JG-H-034 · Halbton-Superposition: Moll-Septakkord über Dur

**Modell:** G8a · **Funktion:** Em7 über E♭-Dur: stabile Basisschicht, darüber ein Moll-Septakkord einen Halbton höher; ein Gemeinsamton (G).

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Em7|E♭ | D E♭ E G B♭ B | E♭2 (39) B♭3 (58) E♭4 (63) G4 (67) B4 (71) D5 (74) E5 (76) | E♭2 | 16 Viertel = 15360 Ticks (ab 0) | — | — | — |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Autorisierte Töne:** E (Fremdschicht); B (Fremdschicht); D (Fremdschicht)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF/LB (Basis E♭), AR oder KF (Fremdschicht Em7)
- **Register:** Bass D♯2, Spitze E5
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.3–0.9 · Z 0.4–0.9
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-035
- **Kombination:** Schichtmodelle: JG-P-002; Studien: JG-S-017
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN (Patton: G♯m7 über G)
- **Hinweis:** Fremdschicht ist autorisiert (U); Basis bleibt intern konsonant. Die Patton-Tonhöhen werden nicht übernommen.

### JG-H-035 · Feste Fremdschicht über wandernder Basis

**Modell:** G8b · **Funktion:** F♯m7 bleibt liegen, darunter F → B♭/F → F: die Reibung wechselt (Halbton, dann Tritonus-/Großterzbezug), die Fremdschicht bleibt identisch.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | F♯m7|F | C C♯ E F F♯ A | F2 (41) C3 (48) F3 (53) A3 (57) E4 (64) F♯4 (66) A4 (69) C♯5 (73) | F2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F♯m7|B♭/F | D♭ D E F G♭ A B♭ | F2 (41) B♭2 (46) D3 (50) F3 (53) E4 (64) G♭4 (66) A4 (69) D♭5 (73) | F2 | 8 Viertel = 7680 Ticks (ab 7680) | F2, F3, E4, G♭4, A4, D♭5 | D♭ E F G♭ A | +0 -2 -3 -4 +0 +0 +0 +0 |
| 3 | F♯m7|F | C C♯ E F F♯ A | F2 (41) C3 (48) F3 (53) A3 (57) E4 (64) F♯4 (66) A4 (69) C♯5 (73) | F2 | 8 Viertel = 7680 Ticks (ab 15360) | F2, F3, E4, F♯4, A4, C♯5 | C♯ E F F♯ A | +0 +2 +3 +4 +0 +0 +0 +0 |
| ↺ | F♯m7|F → F♯m7|F | | | | | F2, C3, F3, A3, E4, F♯4, A4, C♯5 | C C♯ E F F♯ A | +0 +0 +0 +0 +0 +0 +0 +0 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Autorisierte Töne:** F♯ (Fremdschicht); C♯ (Fremdschicht); E (Fremdschicht)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF/LB (Basis), KF (Fremdschicht)
- **Register:** Bass F2, Spitze C♯5
- **XYZ-Eignung:** X 0.0–0.3 · Y 0.2–0.8 · Z 0.4–0.8
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-034
- **Kombination:** —
- **Evidenz:** N (Verfahren) / E · **Quelle:** Q-STEIN
- **Hinweis:** Choral-artige Basis I–IV–I unter fester Fremdschicht.

### JG-H-036 · Großterz-Superposition über Sextakkord-Orgelpunkt

**Modell:** G8c · **Funktion:** C-Orgelpunkt mit C6-Klang, darüber A♭-Dur: Reibung E/E♭ und G/A♭, Gemeinsamton C.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | A♭|C6 | C E♭ E G A♭ A | C2 (36) G2 (43) E3 (52) A3 (57) C4 (60) A♭4 (68) C5 (72) E♭5 (75) | C2 | 16 Viertel = 15360 Ticks (ab 0) | — | — | — |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Autorisierte Töne:** A♭ (Fremdschicht); E♭ (Fremdschicht)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LB (Orgelpunkt), LF (C6), KF/TU (A♭)
- **Register:** Bass C2, Spitze E♭5
- **XYZ-Eignung:** X 0.1–0.5 · Y 0.0–0.6 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-027
- **Kombination:** —
- **Evidenz:** I · **Quelle:** Q-STEIN (Hospital-Cue)
- **Hinweis:** Lesart A♭-Dur gewählt, weil die Vertiefung „As-Moll-Dur-Dreiklang“ mehrdeutig angibt (siehe Prüfung G8-c).

### JG-H-037 · Moll-Fremdschicht einen Halbton tiefer (kalte Kontamination)

**Modell:** G8d · **Funktion:** E♭m über E-Dur: die Fremdschicht liegt unter der Basisharmonie und wirkt wie ein Schatten.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | E♭m|E | E♭ E G♭ A♭ B♭ B | E2 (40) B2 (47) E3 (52) A♭3 (56) B♭3 (58) E♭4 (63) G♭4 (66) | E2 | 16 Viertel = 15360 Ticks (ab 0) | — | — | — |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Autorisierte Töne:** E♭ (Fremdschicht); G♭ (Fremdschicht); B♭ (Fremdschicht)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LB/LF (E), KF (E♭m)
- **Register:** Bass E2, Spitze G♭4
- **XYZ-Eignung:** X 0.0–0.3 · Y 0.2–0.7 · Z 0.4–0.8
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-034
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Spiegelung des Patton-Verfahrens (Fremdschicht unterhalb).

### JG-H-038 · Reduzierte Superposition: Fremdquinte über Dur

**Modell:** G8e · **Funktion:** C-Dur, darüber nur die Quinte D♭–A♭: dialogtaugliche Minimalform der Halbton-Superposition.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | D♭5|C | C D♭ E G A♭ | C3 (48) G3 (55) C4 (60) E4 (64) D♭5 (73) A♭5 (80) | C3 | 16 Viertel = 15360 Ticks (ab 0) | — | — | — |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Autorisierte Töne:** D♭ (Fremdschicht); A♭ (Fremdschicht)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (C), TU/GS (D♭–A♭)
- **Register:** Bass C3, Spitze A♭5
- **XYZ-Eignung:** X 0.2–0.5 · Y 0.0–0.4 · Z 0.3–0.7
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-034
- **Kombination:** Schichtmodelle: JG-P-006; Studien: JG-S-006
- **Evidenz:** E · **Quelle:** Q-STEIN

### JG-H-039 · Wiegenlied-Harmonik mit Halbton-Fremdton oben

**Modell:** G8f · **Funktion:** F → B♭/F → C/F → F, darüber liegt F♯5: konsonante Basis, ein einziger autorisierter Fremdton erzeugt Bedrohung in Schönheit.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | F | C F A | F2 (41) C4 (60) F4 (65) A4 (69) G♭5 (78) | F2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | B♭/F | D F B♭ | F2 (41) B♭3 (58) D4 (62) F4 (65) G♭5 (78) | F2 | 8 Viertel = 7680 Ticks (ab 7680) | F2, F4, G♭5 | F | +0 -2 -3 -4 +0 |
| 3 | C/F | C E F G | F2 (41) G3 (55) C4 (60) E4 (64) G♭5 (78) | F2 | 8 Viertel = 7680 Ticks (ab 15360) | F2, G♭5 | F | +0 -3 -2 -1 +0 |
| 4 | F | C F A | F2 (41) C4 (60) F4 (65) A4 (69) G♭5 (78) | F2 | 8 Viertel = 7680 Ticks (ab 23040) | F2, C4, G♭5 | C F | +0 +5 +5 +5 +0 |
| ↺ | F → F | | | | | F2, C4, F4, A4, G♭5 | C F A | +0 +0 +0 +0 +0 |

- **Tonvorrat:** F-ionisch
- **Autorisierte Töne:** F♯ (Fremdton-Liegeton)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, GS/LF-Oberstimme (F♯)
- **Register:** Bass F2, Spitze G♭5
- **XYZ-Eignung:** X 0.4–0.8 · Y 0.0–0.4 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-059
- **Kombination:** Studien: JG-S-006
- **Evidenz:** E · **Quelle:** Q-FAIR, Rezensionen Poltergeist
- **Hinweis:** F♯ = ♭2 über F, ♯3 über B♭, ♯11 über C. Ohne F♯ ist die Vorlage ein reines Wiegenlied-Pedal.

### JG-H-040 · Ganzton-Mollpendel in Grundstellung (Mixtur)

**Modell:** G9a · **Funktion:** Fm ↔ E♭m: alle Stimmen parallel einen Ganzton; bewusste Parallelverschiebung als Klangfarbe.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Fm | C F A♭ | F2 (41) F3 (53) A♭3 (56) C4 (60) | F2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E♭m | E♭ G♭ B♭ | E♭2 (39) E♭3 (51) G♭3 (54) B♭3 (58) | E♭2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | -2 -2 -2 -2 |
| ↺ | E♭m → Fm | | | | | — | — | +2 +2 +2 +2 |

- **Tonvorrat:** B♭-äolisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (Mixtur (G9 in Grundstellung)); keine Satzfehlerkorrektur anwenden
- **Rollen:** LF, LB
- **Register:** Bass E♭2, Spitze C4
- **XYZ-Eignung:** X 0.1–0.5 · Y 0.0–0.7 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-041
- **Kombination:** —
- **Evidenz:** N · **Quelle:** Q-FAIR (First Contact)
- **Hinweis:** Fm = v, E♭m = iv in B♭-Moll (korrigierte Stufenangabe). Parallele Quinten sind beabsichtigt.

### JG-H-041 · Ganzton-Mollpendel mit Gegenbewegung im Bass

**Modell:** G9b · **Funktion:** Fm (Bass F) → E♭m/G♭ (Bass G♭): Oberstimmen fallen einen Ganzton, der Bass steigt einen Halbton – keine Außenstimmenparallelen.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Fm | C F A♭ | F2 (41) C4 (60) F4 (65) A♭4 (68) | F2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E♭m/G♭ | E♭ G♭ B♭ | G♭2 (42) B♭3 (58) E♭4 (63) G♭4 (66) | G♭2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | +1 -2 -2 -2 |
| ↺ | E♭m/G♭ → Fm | | | | | — | — | -1 +2 +2 +2 |

- **Tonvorrat:** B♭-äolisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass F2, Spitze A♭4
- **XYZ-Eignung:** X 0.1–0.5 · Y 0.0–0.6 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-040, JG-H-042
- **Kombination:** Studien: JG-S-012
- **Evidenz:** E · **Quelle:** Q-FAIR
- **Hinweis:** Satzalternative zu JG-H-040.

### JG-H-042 · Ganzton-Mollpendel mit add9 und gemeinsamem F

**Modell:** G9c · **Funktion:** Fm(add9) ↔ E♭m(add9): durch die None entsteht der Gemeinsamton F, der als Oberstimme liegen bleibt.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Fmadd9 | C F G A♭ | F2 (41) C4 (60) G4 (67) A♭4 (68) F5 (77) | F2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E♭madd9 | E♭ F G♭ B♭ | E♭2 (39) B♭3 (58) F4 (65) G♭4 (66) F5 (77) | E♭2 | 8 Viertel = 7680 Ticks (ab 7680) | F5 | F | -2 -2 -2 -2 +0 |
| ↺ | E♭madd9 → Fmadd9 | | | | | F5 | F | +2 +2 +2 +2 +0 |

- **Tonvorrat:** F-äolisch
- **Lokale Kontexte:** F-äolisch für Viertel 0–8; E♭-äolisch für Viertel 8–16
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (Mixtur der Rahmenstimmen, Oberstimme liegt); keine Satzfehlerkorrektur anwenden
- **Rollen:** LF (Oberstimme gehalten), LB
- **Register:** Bass E♭2, Spitze F5
- **XYZ-Eignung:** X 0.2–0.6 · Y 0.0–0.5 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-055
- **Kombination:** Schichtmodelle: JG-P-010; Studien: JG-S-011
- **Evidenz:** E · **Quelle:** Q-FAIR
- **Hinweis:** Besonders dialogtauglich: die Oberstimme F5 liegt, Bass und Mittelstimmen verschieben sich parallel (Mixtur).

### JG-H-043 · Mixolydisches Ganztonpendel über Pedal (hell)

**Modell:** G9d · **Funktion:** C ↔ B♭/C: Durklang und Durklang der ♭VII über liegendem Bass – hell, offen, leicht nostalgisch.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C2 (36) G3 (55) C4 (60) E4 (64) G4 (67) | C2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | B♭/C | C D F B♭ | C2 (36) F3 (53) D4 (62) F4 (65) B♭4 (70) | C2 | 8 Viertel = 7680 Ticks (ab 7680) | C2 | C | +0 -2 +2 +1 +3 |
| ↺ | B♭/C → C | | | | | C2 | C | +0 +2 -2 -1 -3 |

- **Tonvorrat:** C-mixolydisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB (Pedal)
- **Register:** Bass C2, Spitze B♭4
- **XYZ-Eignung:** X 0.6–1.0 · Y 0.0–0.6 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-033
- **Kombination:** Studien: JG-S-024, JG-S-030
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** B♭/C klingt als C9sus4 (C F B♭ D).

### JG-H-044 · Halbtonrückung Moll → Dur (Aufschluss)

**Modell:** G10a · **Funktion:** Fm → F♯-Dur: alle Stimmen steigen (Halbton/Ganzton); nichtfunktionale Aufhellung, z. B. beim „Erwachen“.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Fm | C F A♭ | F2 (41) C4 (60) F4 (65) A♭4 (68) | F2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F♯ | C♯ F♯ A♯ | F♯2 (42) C♯4 (61) F♯4 (66) A♯4 (70) | F♯2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | +1 +1 +1 +2 |
| ↺ | F♯ → Fm | | | | | — | — | -1 -1 -1 -2 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (Halbtonrückung); keine Satzfehlerkorrektur anwenden
- **Rollen:** LF, LB
- **Register:** Bass F2, Spitze B♭4
- **XYZ-Eignung:** X 0.3–0.8 · Y 0.2–0.8 · Z 0.2–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-020
- **Kombination:** —
- **Evidenz:** N (Bewegungstyp) · **Quelle:** Q-FAIR (Alien: D♭-Moll → D-Dur)
- **Hinweis:** Andere Tonhöhenlage als im Beleg.

### JG-H-045 · Halbtonrückung Dur → Moll abwärts (Verdunklung)

**Modell:** G10b · **Funktion:** E → E♭m: Umkehrung des Aufschlusses; die Musik „sinkt“ ohne Kadenz.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | E | E A♭ B | E2 (40) B3 (59) E4 (64) A♭4 (68) | E2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E♭m | E♭ G♭ B♭ | E♭2 (39) B♭3 (58) E♭4 (63) G♭4 (66) | E♭2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | -1 -1 -1 -2 |
| ↺ | E♭m → E | | | | | — | — | +1 +1 +1 +2 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (Halbtonrückung); keine Satzfehlerkorrektur anwenden
- **Rollen:** LF, LB
- **Register:** Bass E♭2, Spitze A♭4
- **XYZ-Eignung:** X 0.1–0.4 · Y 0.0–0.6 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-040
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** G♯ = A♭ → G♭ (Ganzton).

### JG-H-046 · Additiver Ganzton-Paarcluster über eine None

**Modell:** G11a · **Funktion:** Paarweise aufgebauter Sekundcluster aus Ganztonpaaren (C–D, C♯–D♯, F–G, A♭–B♭) mit Spitzenton D5; Umfang C4–D5 (None).

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | {C D} | C D | C4 (60) D4 (62) | C4 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | {C D C♯ D♯} | C C♯ D D♯ | C4 (60) C♯4 (61) D4 (62) D♯4 (63) | C4 | 4 Viertel = 3840 Ticks (ab 3840) | C4, D4 | C D | Stimmenzahl wechselt |
| 3 | {C C♯ D D♯ F G} | C C♯ D D♯ F G | C4 (60) C♯4 (61) D4 (62) D♯4 (63) F4 (65) G4 (67) | C4 | 4 Viertel = 3840 Ticks (ab 7680) | C4, C♯4, D4, D♯4 | C C♯ D D♯ | Stimmenzahl wechselt |
| 4 | {C C♯ D D♯ F G A♭ B♭ C♯} | C C♯ D D♯ F G G♯ A♯ | C4 (60) C♯4 (61) D4 (62) D♯4 (63) F4 (65) G4 (67) G♯4 (68) A♯4 (70) D5 (74) | C4 | 8 Viertel = 7680 Ticks (ab 11520) | C4, C♯4, D4, D♯4, F4, G4 | C C♯ D D♯ F G | Stimmenzahl wechselt |
| ↺ | {C C♯ D D♯ F G A♭ B♭ C♯} → {C D} | | | | | C4, D4 | C D | Stimmenzahl wechselt |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** additiv: jede neue Stimme setzt beim Akkordwechsel ein, vorhandene Töne bleiben physisch liegen
- **Rollen:** LF (gestaffelte Einsätze)
- **Register:** Bass C4, Spitze D5
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.1–0.7 · Z 0.4–0.9
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-047
- **Kombination:** Schichtmodelle: JG-P-012, JG-P-017; Studien: JG-S-019, JG-S-034
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN (Battleground), Q-FAIR (additive clusters)
- **Hinweis:** Ganztonpaare C–D, C♯–D♯, F–G, A♭–B♭ plus Spitzenton D5. Triller werden NICHT als MIDI-Wiederholungen imitiert.

### JG-H-047 · Additiver Diatonik-Cluster (weich, fragil)

**Modell:** G11b · **Funktion:** E4 → +F4 → +G4 → +A4 in D-Äolisch: ein Sekundklang wächst langsam, bleibt aber modal gebunden.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | {E} | E | E4 (64) | E4 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | {E F} | E F | E4 (64) F4 (65) | E4 | 4 Viertel = 3840 Ticks (ab 3840) | E4 | E | Stimmenzahl wechselt |
| 3 | {E F G} | E F G | E4 (64) F4 (65) G4 (67) | E4 | 4 Viertel = 3840 Ticks (ab 7680) | E4, F4 | E F | Stimmenzahl wechselt |
| 4 | {E F G A} | E F G A | E4 (64) F4 (65) G4 (67) A4 (69) | E4 | 8 Viertel = 7680 Ticks (ab 11520) | E4, F4, G4 | E F G | Stimmenzahl wechselt |
| ↺ | {E F G A} → {E} | | | | | E4 | E | Stimmenzahl wechselt |

- **Tonvorrat:** D-äolisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF
- **Register:** Bass E4, Spitze A4
- **XYZ-Eignung:** X 0.3–0.7 · Y 0.0–0.4 · Z 0.1–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-030
- **Kombination:** Studien: JG-S-034
- **Evidenz:** E · **Quelle:** Q-FAIR

### JG-H-048 · Additiver Halbtoncluster tief (Bedrohung)

**Modell:** G11c · **Funktion:** A2 → +B♭2 → +B2 → +C3: enges, dunkles Klangband, das sich in der Tiefe verdichtet.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | {A} | A | A2 (45) | A2 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | {A B♭} | A B♭ | A2 (45) B♭2 (46) | A2 | 4 Viertel = 3840 Ticks (ab 3840) | A2 | A | Stimmenzahl wechselt |
| 3 | {A B♭ B} | A B♭ B | A2 (45) B♭2 (46) B2 (47) | A2 | 4 Viertel = 3840 Ticks (ab 7680) | A2, B♭2 | A B♭ | Stimmenzahl wechselt |
| 4 | {A B♭ B C} | C A B♭ B | A2 (45) B♭2 (46) B2 (47) C3 (48) | A2 | 8 Viertel = 7680 Ticks (ab 11520) | A2, B♭2, B2 | A B♭ B | Stimmenzahl wechselt |
| ↺ | {A B♭ B C} → {A} | | | | | A2 | A | Stimmenzahl wechselt |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LB/LF (tief)
- **Register:** Bass A2, Spitze C3
- **XYZ-Eignung:** X 0.0–0.2 · Y 0.2–0.8 · Z 0.4–0.9
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-012
- **Kombination:** Studien: JG-S-034
- **Evidenz:** E · **Quelle:** Q-FAIR
- **Hinweis:** Nur mit sehr wenigen weiteren Rollen kombinieren.

### JG-H-049 · Mystery-Topos i → ♭VI6

**Modell:** G12a · **Funktion:** Am → F/A: Bass liegt, E→F steigt; sanfte Hollywood-Mystery-Wendung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Am | C E A | A2 (45) A3 (57) C4 (60) E4 (64) | A2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F/A | C F A | A2 (45) A3 (57) C4 (60) F4 (65) | A2 | 8 Viertel = 7680 Ticks (ab 7680) | A2, A3, C4 | C A | +0 +0 +0 +1 |
| ↺ | F/A → Am | | | | | A2, A3, C4 | C A | +0 +0 +0 -1 |

- **Tonvorrat:** A-äolisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass A2, Spitze F4
- **XYZ-Eignung:** X 0.3–0.6 · Y 0.0–0.5 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-050
- **Kombination:** —
- **Evidenz:** N (allgemeiner Hollywood-Topos, nicht Goldsmith-spezifisch) · **Quelle:** Q-LEHM-V

### JG-H-050 · Mystery-Pedal i → ♭VI6 → iv6/4 → i

**Modell:** G12b · **Funktion:** Am → F/A → Dm/A → Am über liegendem A: Nachbartonbewegungen in den Mittelstimmen.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Am | C E A | A2 (45) A3 (57) C4 (60) E4 (64) | A2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F/A | C F A | A2 (45) A3 (57) C4 (60) F4 (65) | A2 | 8 Viertel = 7680 Ticks (ab 7680) | A2, A3, C4 | C A | +0 +0 +0 +1 |
| 3 | Dm/A | D F A | A2 (45) A3 (57) D4 (62) F4 (65) | A2 | 8 Viertel = 7680 Ticks (ab 15360) | A2, A3, F4 | F A | +0 +0 +2 +0 |
| 4 | Am | C E A | A2 (45) A3 (57) C4 (60) E4 (64) | A2 | 8 Viertel = 7680 Ticks (ab 23040) | A2, A3 | A | +0 +0 -2 -1 |
| ↺ | Am → Am | | | | | A2, A3, C4, E4 | C E A | +0 +0 +0 +0 |

- **Tonvorrat:** A-äolisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB (Pedal)
- **Register:** Bass A2, Spitze F4
- **XYZ-Eignung:** X 0.3–0.6 · Y 0.0–0.5 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-049
- **Kombination:** Studien: JG-S-026
- **Evidenz:** E · **Quelle:** Q-LEHM-V

### JG-H-051 · Heartstring: I – iv6 – I mit ♭6-Färbung

**Modell:** HS-a · **Funktion:** C → Fm6/C → C: über liegendem C färben A♭ (♭6) und F die Tonika bittersüß; Oberstimme C→D→C.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) G3 (55) E4 (64) C5 (72) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Fm6/C | C D F A♭ | C3 (48) A♭3 (56) F4 (65) D5 (74) | C3 | 8 Viertel = 7680 Ticks (ab 7680) | C3 | C | +0 +1 +1 +2 |
| 3 | C | C E G | C3 (48) G3 (55) E4 (64) C5 (72) | C3 | 8 Viertel = 7680 Ticks (ab 15360) | C3 | C | +0 -1 -1 -2 |
| ↺ | C → C | | | | | C3, G3, E4, C5 | C E G | +0 +0 +0 +0 |

- **Tonvorrat:** C-Dur mit ♭6
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB (Pedal)
- **Register:** Bass C3, Spitze D5
- **XYZ-Eignung:** X 0.5–0.9 · Y 0.0–0.5 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-052
- **Kombination:** Studien: JG-S-024, JG-S-029
- **Evidenz:** N (Schema) / E (Satz) · **Quelle:** Q-SCHN

### JG-H-052 · Heartstring: IV – iv – I (absteigende Mittelstimme)

**Modell:** HS-b · **Funktion:** F → Fm → C: A → A♭ → G als chromatisch fallende Stimme; Dur-Moll-Mischung ohne Kitsch, weil die Oberstimme liegt.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | F | C F A | F2 (41) C4 (60) F4 (65) A4 (69) C5 (72) | F2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Fm | C F A♭ | F2 (41) C4 (60) F4 (65) A♭4 (68) C5 (72) | F2 | 8 Viertel = 7680 Ticks (ab 7680) | F2, C4, F4, C5 | C F | +0 +0 +0 -1 +0 |
| 3 | C | C E G | C3 (48) C4 (60) E4 (64) G4 (67) C5 (72) | C3 | 8 Viertel = 7680 Ticks (ab 15360) | C4, C5 | C | +7 +0 -1 -1 +0 |
| ↺ | C → F | | | | | C4, C5 | C | -7 +0 +1 +2 +0 |

- **Tonvorrat:** C-Dur mit ♭6 (A und A♭)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass F2, Spitze C5
- **XYZ-Eignung:** X 0.5–0.9 · Y 0.1–0.6 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-051
- **Kombination:** Studien: JG-S-024, JG-S-029
- **Evidenz:** N (Schema) / E · **Quelle:** Q-SCHN
- **Hinweis:** C5 liegt durchgehend (physisch gehalten).

### JG-H-053 · Downstep-Modulation (eigene Definition)

**Modell:** DS · **Funktion:** C → Cm7 → F7 → B♭: Mollverfärbung der Tonika wird ii7 der neuen Tonika einen Ganzton tiefer.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) G3 (55) C4 (60) E4 (64) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Cm7 | C E♭ G B♭ | C3 (48) G3 (55) B♭3 (58) E♭4 (63) | C3 | 4 Viertel = 3840 Ticks (ab 7680) | C3, G3 | C G | +0 +0 -2 -1 |
| 3 | F7 | C E♭ F A | F2 (41) A3 (57) C4 (60) E♭4 (63) | F2 | 4 Viertel = 3840 Ticks (ab 11520) | E♭4 | C E♭ | -7 +2 +2 +0 |
| 4 | B♭ | D F B♭ | B♭2 (46) B♭3 (58) D4 (62) F4 (65) | B♭2 | 8 Viertel = 7680 Ticks (ab 15360) | — | F | +5 +1 +2 +2 |
| ↺ | B♭ → C | | | | | — | — | +2 -3 -2 -1 |

- **Tonvorrat:** C-Dur → B♭-Dur
- **Lokale Kontexte:** C-ionisch für Viertel 0–8; C-dorisch für Viertel 8–12; B♭-ionisch für Viertel 12–24
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass F2, Spitze F4
- **XYZ-Eignung:** X 0.5–0.8 · Y 0.2–0.7 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-043
- **Kombination:** Studien: JG-S-030
- **Evidenz:** E/H · **Quelle:** Q-SCHN (nur Abstract)
- **Hinweis:** Schemadefinition nicht eingesehen; Modell ist eigene, schlüssige Ableitung.

### JG-H-054 · Moll-Linienklischee mit chromatischer Innenstimme

**Modell:** LY-a · **Funktion:** Am → Am(maj7) → Am7 → Am6: A→G♯→G→F♯ fällt chromatisch, Rahmen liegt.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Am | C E A | A2 (45) E3 (52) A3 (57) C4 (60) | A2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Am(maj7) | C E G♯ A | A2 (45) E3 (52) G♯3 (56) C4 (60) | A2 | 8 Viertel = 7680 Ticks (ab 7680) | A2, E3, C4 | C E A | +0 +0 -1 +0 |
| 3 | Am7 | C E G A | A2 (45) E3 (52) G3 (55) C4 (60) | A2 | 8 Viertel = 7680 Ticks (ab 15360) | A2, E3, C4 | C E A | +0 +0 -1 +0 |
| 4 | Am6 | C E F♯ A | A2 (45) E3 (52) F♯3 (54) C4 (60) | A2 | 8 Viertel = 7680 Ticks (ab 23040) | A2, E3, C4 | C E A | +0 +0 -1 +0 |
| ↺ | Am6 → Am | | | | | A2, E3, C4 | C E A | +0 +0 +3 +0 |

- **Tonvorrat:** A-Moll (melodisch und äolisch)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass A2, Spitze C4
- **XYZ-Eignung:** X 0.2–0.6 · Y 0.0–0.5 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-032
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Lokale Tonvorräte: melodisch Moll (G♯, F♯) und äolisch (G) überlagern sich; G♯ und F♯ sind Linientöne (A).

### JG-H-055 · Nostalgisches Jazzpendel m9 ↔ maj7♯11

**Modell:** LY-b · **Funktion:** Dm9 ↔ B♭maj7♯11: vier Gemeinsamtöne (D F A E), nur C↔B♭ bewegt sich – Wehmut ohne Bewegung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm9 | C D E F A | D3 (50) C4 (60) F4 (65) A4 (69) E5 (76) | D3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | B♭maj7♯11 | D E F A B♭ | B♭2 (46) D4 (62) F4 (65) A4 (69) E5 (76) | B♭2 | 8 Viertel = 7680 Ticks (ab 7680) | F4, A4, E5 | D E F A | -4 +2 +0 +0 +0 |
| ↺ | B♭maj7♯11 → Dm9 | | | | | F4, A4, E5 | D E F A | +4 -2 +0 +0 +0 |

- **Tonvorrat:** D-äolisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass B♭2, Spitze E5
- **XYZ-Eignung:** X 0.4–0.7 · Y 0.0–0.5 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-042
- **Kombination:** Schichtmodelle: JG-P-014; Studien: JG-S-021
- **Evidenz:** I/E · **Quelle:** Q-RH (Russia House, Rezensionen)
- **Hinweis:** Kein Swing erforderlich.

### JG-H-056 · Halbverminderte Moll-Kadenz, offen endend

**Modell:** LY-c · **Funktion:** Bø7 → E7 → Am(add9): ii–V–i in Moll, der Zielklang bleibt durch die None unaufgelöst-weich.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Bø7 | D F A B | B2 (47) A3 (57) D4 (62) F4 (65) | B2 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | E7 | D E G♯ B | E2 (40) G♯3 (56) D4 (62) E4 (64) | E2 | 4 Viertel = 3840 Ticks (ab 3840) | D4 | D B | -7 -1 +0 -1 |
| 3 | Amadd9 | C E A B | A2 (45) C4 (60) E4 (64) B4 (71) | A2 | 8 Viertel = 7680 Ticks (ab 7680) | E4 | E B | +5 +4 +2 +7 |
| ↺ | Amadd9 → Bø7 | | | | | — | A B | +2 -3 -2 -6 |

- **Tonvorrat:** A-harmonisch Moll
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass E2, Spitze B4
- **XYZ-Eignung:** X 0.3–0.6 · Y 0.0–0.6 · Z 0.1–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-054
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Funktionale Auflösung, aber farblich offen.

### JG-H-057 · Einsamkeit: leere Quinte mit Sekundfärbung

**Modell:** LY-d · **Funktion:** D5 → Dsus2 → D5: extreme Reduktion, nur Quinte und eine kurze None.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | D5 | D A | D3 (50) A3 (57) | D3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Dsus2 | D E A | D3 (50) A3 (57) E4 (64) | D3 | 8 Viertel = 7680 Ticks (ab 7680) | D3, A3 | D A | Stimmenzahl wechselt |
| 3 | D5 | D A | D3 (50) A3 (57) | D3 | 8 Viertel = 7680 Ticks (ab 15360) | D3, A3 | D A | Stimmenzahl wechselt |
| ↺ | D5 → D5 | | | | | D3, A3 | D A | +0 +0 |

- **Tonvorrat:** D-dorisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF oder LB+LF
- **Register:** Bass D3, Spitze E4
- **XYZ-Eignung:** X 0.3–0.7 · Y 0.0–0.3 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-031
- **Kombination:** Studien: JG-S-010, JG-S-016, JG-S-023
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Funktioniert bei XYZ 0/0/0 als minimale Textur.

### JG-H-058 · Lyrische Dur-maj9-Parallelführung (Hoffnung)

**Modell:** LY-e · **Funktion:** Cmaj9 → Dmaj9 → Cmaj9: Klangverschiebung um einen Ganzton, lydisch-hell.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cmaj9 | C D E G B | C3 (48) B3 (59) D4 (62) E4 (64) G4 (67) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Dmaj9 | C♯ D E F♯ A | D3 (50) C♯4 (61) E4 (64) F♯4 (66) A4 (69) | D3 | 8 Viertel = 7680 Ticks (ab 7680) | E4 | D E | +2 +2 +2 +2 +2 |
| 3 | Cmaj9 | C D E G B | C3 (48) B3 (59) D4 (62) E4 (64) G4 (67) | C3 | 8 Viertel = 7680 Ticks (ab 15360) | E4 | D E | -2 -2 -2 -2 -2 |
| ↺ | Cmaj9 → Cmaj9 | | | | | C3, B3, D4, E4, G4 | C D E G B | +0 +0 +0 +0 +0 |

- **Tonvorrat:** C-lydisch
- **Lokale Kontexte:** C-lydisch für Viertel 0–8; D-ionisch für Viertel 8–16; C-lydisch für Viertel 16–24
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (Klangverschiebung (Planing)); keine Satzfehlerkorrektur anwenden
- **Rollen:** LF, LB
- **Register:** Bass C3, Spitze A4
- **XYZ-Eignung:** X 0.7–1.0 · Y 0.2–0.8 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-025
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Dmaj9 enthält C♯ (außerhalb von C-Lydisch): lokale Mixtur, als Klangverschiebung deklariert.

### JG-H-059 · Wiegenlied konsonant (I–vi–ii7–V7sus4)

**Modell:** LY-f · **Funktion:** F → Dm → Gm7 → C7sus4: funktional, schlicht, schutzlos – Grundlage für „Konsonanz im bedrohlichen Kontext“.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | F | C F A | F2 (41) C4 (60) F4 (65) A4 (69) | F2 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | Dm | D F A | D2 (38) D4 (62) F4 (65) A4 (69) | D2 | 4 Viertel = 3840 Ticks (ab 3840) | F4, A4 | F A | -3 +2 +0 +0 |
| 3 | Gm7 | D F G B♭ | G2 (43) D4 (62) F4 (65) B♭4 (70) | G2 | 4 Viertel = 3840 Ticks (ab 7680) | D4, F4 | D F | +5 +0 +0 +1 |
| 4 | C7sus4 | C F G B♭ | C3 (48) C4 (60) F4 (65) B♭4 (70) | C3 | 4 Viertel = 3840 Ticks (ab 11520) | F4, B♭4 | F G B♭ | +5 -2 +0 +0 |
| ↺ | C7sus4 → F | | | | | C4, F4 | C F | -7 +0 +0 -1 |

- **Tonvorrat:** F-ionisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass D2, Spitze B♭4
- **XYZ-Eignung:** X 0.6–1.0 · Y 0.0–0.4 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-039, JG-H-060
- **Kombination:** Schichtmodelle: JG-P-006; Studien: JG-S-005, JG-S-006
- **Evidenz:** I · **Quelle:** Rezensionen Poltergeist, Q-FAIR
- **Hinweis:** Die bedrohliche Wirkung entsteht erst durch Kombination (JG-P), nicht durch die Vorlage selbst.

### JG-H-060 · Wiegenlied mit fremder Mediante (unheimlich-schön)

**Modell:** LY-g · **Funktion:** F → D♭/F → F: ♭VI über liegendem F; F und A♭ als Gemeinsam-/Nachbartöne.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | F | C F A | F2 (41) C4 (60) F4 (65) A4 (69) | F2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | D♭/F | D♭ F A♭ | F2 (41) D♭4 (61) F4 (65) A♭4 (68) | F2 | 8 Viertel = 7680 Ticks (ab 7680) | F2, F4 | F | +0 +1 +0 -1 |
| 3 | F | C F A | F2 (41) C4 (60) F4 (65) A4 (69) | F2 | 8 Viertel = 7680 Ticks (ab 15360) | F2, F4 | F | +0 -1 +0 +1 |
| ↺ | F → F | | | | | F2, C4, F4, A4 | C F A | +0 +0 +0 +0 |

- **Tonvorrat:** F-Dur mit ♭6 und ♭2
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB (Pedal)
- **Register:** Bass F2, Spitze A4
- **XYZ-Eignung:** X 0.4–0.8 · Y 0.0–0.4 · Z 0.1–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-059
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-H-061 · Tragische Monumentalität i – ♭VI – ♭II6 – V

**Modell:** LY-h · **Funktion:** Cm → A♭ → D♭/F → G: funktionale Moll-Dramaturgie mit neapolitanischem Klang; langsam schreitend.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cm | C E♭ G | C2 (36) G3 (55) C4 (60) E♭4 (63) | C2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | A♭ | C E♭ A♭ | A♭2 (44) A♭3 (56) C4 (60) E♭4 (63) | A♭2 | 8 Viertel = 7680 Ticks (ab 7680) | C4, E♭4 | C E♭ | +8 +1 +0 +0 |
| 3 | D♭/F | D♭ F A♭ | F2 (41) A♭3 (56) D♭4 (61) F4 (65) | F2 | 8 Viertel = 7680 Ticks (ab 15360) | A♭3 | A♭ | -3 +0 +1 +2 |
| 4 | G | D G B | G2 (43) G3 (55) B3 (59) D4 (62) | G2 | 8 Viertel = 7680 Ticks (ab 23040) | — | — | +2 -1 -2 -3 |
| ↺ | G → Cm | | | | | G3 | G | -7 +0 +1 +1 |

- **Tonvorrat:** C-harmonisch Moll
- **Lokale Kontexte:** C-harmonisch Moll + ♭2 für Viertel 0–32
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB, KF
- **Register:** Bass C2, Spitze F4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.6–1.0 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-075
- **Kombination:** Studien: JG-S-032
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** D♭ ist neapolitanisch (♭2) und im lokalen Kontext zulässig.

### JG-H-062 · Gleichnamige Umfärbung Dur → Moll → Dur

**Modell:** LY-i · **Funktion:** E → Em → E: H (B4) liegt oben, nur G♯↔G bewegt sich – psychologisch ambivalent.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | E | E G♯ B | E2 (40) G♯3 (56) E4 (64) B4 (71) | E2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | Em | E G B | E2 (40) G3 (55) E4 (64) B4 (71) | E2 | 8 Viertel = 7680 Ticks (ab 7680) | E2, E4, B4 | E B | +0 -1 +0 +0 |
| 3 | E | E G♯ B | E2 (40) G♯3 (56) E4 (64) B4 (71) | E2 | 8 Viertel = 7680 Ticks (ab 15360) | E2, E4, B4 | E B | +0 +1 +0 +0 |
| ↺ | E → E | | | | | E2, G♯3, E4, B4 | E G♯ B | +0 +0 +0 +0 |

- **Tonvorrat:** E-Dur/E-Moll
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass E2, Spitze B4
- **XYZ-Eignung:** X 0.3–0.7 · Y 0.0–0.6 · Z 0.2–0.6
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-045
- **Kombination:** Studien: JG-S-007
- **Evidenz:** E · **Quelle:** —

### JG-H-063 · Ritual: leere Quinte über Tritonus-Bass

**Modell:** RI-a · **Funktion:** D5 über D → D5 über A♭: die Quinte bleibt liegen, der Bass weicht in den Tritonus aus.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | D5 | D A | D2 (38) D3 (50) A3 (57) D4 (62) | D2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | D5/A♭ | D A♭ A | A♭1 (32) D3 (50) A3 (57) D4 (62) | A♭1 | 8 Viertel = 7680 Ticks (ab 7680) | D3, A3, D4 | D A | -6 +0 +0 +0 |
| ↺ | D5/A♭ → D5 | | | | | D3, A3, D4 | D A | +6 +0 +0 +0 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (Quinte gehalten), LB
- **Register:** Bass A♭1, Spitze D4
- **XYZ-Eignung:** X 0.0–0.3 · Y 0.4–1.0 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-064
- **Kombination:** Schichtmodelle: JG-P-009
- **Evidenz:** E · **Quelle:** Q-INDR (Tritonusreibungen)

### JG-H-064 · Phrygisches Ritual i – ♭II/i

**Modell:** RI-b · **Funktion:** Em → F/E → Em: F-Dur über E-Bass (klingt als Fmaj7) – sakrale Drohung mit Halbtonreibung im Bass.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Em | E G B | E2 (40) B3 (59) E4 (64) G4 (67) | E2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | F/E | C E F A | E2 (40) C4 (60) F4 (65) A4 (69) | E2 | 8 Viertel = 7680 Ticks (ab 7680) | E2 | E | +0 +1 +1 +2 |
| 3 | Em | E G B | E2 (40) B3 (59) E4 (64) G4 (67) | E2 | 8 Viertel = 7680 Ticks (ab 15360) | E2 | E | +0 -1 -1 -2 |
| ↺ | Em → Em | | | | | E2, B3, E4, G4 | E G B | +0 +0 +0 +0 |

- **Tonvorrat:** E-phrygisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB (Pedal)
- **Register:** Bass E2, Spitze A4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.2–0.9 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-065
- **Kombination:** Studien: JG-S-003
- **Evidenz:** E · **Quelle:** Q-INDR

### JG-H-065 · Modaler Moll-Choral ohne Leitton

**Modell:** RI-c · **Funktion:** Dm → C → B♭ → C → Dm: vierstimmiger Choralsatz in D-Äolisch, nichtfunktional, schreitend.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Dm | D F A | D3 (50) F3 (53) A3 (57) D4 (62) | D3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | C | C E G | C3 (48) G3 (55) C4 (60) E4 (64) | C3 | 4 Viertel = 3840 Ticks (ab 3840) | — | — | -2 +2 +3 +2 |
| 3 | B♭ | D F B♭ | B♭2 (46) B♭3 (58) D4 (62) F4 (65) | B♭2 | 4 Viertel = 3840 Ticks (ab 7680) | — | — | -2 +3 +2 +1 |
| 4 | C | C E G | C3 (48) G3 (55) C4 (60) E4 (64) | C3 | 4 Viertel = 3840 Ticks (ab 11520) | — | — | +2 -3 -2 -1 |
| 5 | Dm | D F A | D3 (50) F3 (53) A3 (57) D4 (62) | D3 | 8 Viertel = 7680 Ticks (ab 15360) | — | — | +2 -2 -3 -2 |
| ↺ | Dm → Dm | | | | | D3, F3, A3, D4 | D F A | +0 +0 +0 +0 |

- **Tonvorrat:** D-äolisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF (Choral), LB
- **Register:** Bass B♭2, Spitze F4
- **XYZ-Eignung:** X 0.0–0.5 · Y 0.4–1.0 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-066
- **Kombination:** Schichtmodelle: JG-P-001, JG-P-016; Studien: JG-S-009, JG-S-015
- **Evidenz:** E · **Quelle:** Q-STEIN (Choral als Cantus firmus)

### JG-H-066 · Quartenschichtung, parallel verschoben (archaisch)

**Modell:** RI-d · **Funktion:** D–G–C → E♭–A♭–D♭ → D–G–C: Quartklänge in Parallelführung; sakral-archaische Kälte.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | DQ3 | C D G | D3 (50) G3 (55) C4 (60) | D3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E♭Q3 | D♭ E♭ A♭ | E♭3 (51) A♭3 (56) D♭4 (61) | E♭3 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | +1 +1 +1 |
| 3 | DQ3 | C D G | D3 (50) G3 (55) C4 (60) | D3 | 8 Viertel = 7680 Ticks (ab 15360) | — | — | -1 -1 -1 |
| ↺ | DQ3 → DQ3 | | | | | D3, G3, C4 | C D G | +0 +0 +0 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (Quartenmixtur); keine Satzfehlerkorrektur anwenden
- **Rollen:** LF
- **Register:** Bass D3, Spitze D♭4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.0–0.7 · Z 0.1–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-063
- **Kombination:** —
- **Evidenz:** H/E · **Quelle:** —
- **Hinweis:** Quartenschichtungen bei Goldsmith rechtmäßig nicht spezifisch belegt (kein Stilverbot).

### JG-H-067 · Bordun-Feld für monodische Linie

**Modell:** RI-e · **Funktion:** Liegende Quinte D–A als einziges Fundament einer einstimmigen Ritual-Linie in D-Phrygisch.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | D5 | D A | D2 (38) A2 (45) | D2 | 16 Viertel = 15360 Ticks (ab 0) | — | — | — |

- **Tonvorrat:** D-phrygisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LB (Bordun), HM/GS (Linie)
- **Register:** Bass D2, Spitze A2
- **XYZ-Eignung:** X 0.0–0.3 · Y 0.0–0.8 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-064
- **Kombination:** Studien: JG-S-004
- **Evidenz:** E · **Quelle:** Q-INDR

### JG-H-068 · Quintschichtung parallel (kosmische Weite)

**Modell:** SF-a · **Funktion:** C–G–D → B♭–F–C → C–G–D: offene Quintklänge, ohne Terz, gleitend.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | CQn5 | C D G | C3 (48) G3 (55) D4 (62) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | B♭Qn5 | C F B♭ | B♭2 (46) F3 (53) C4 (60) | B♭2 | 8 Viertel = 7680 Ticks (ab 7680) | — | C | -2 -2 -2 |
| 3 | CQn5 | C D G | C3 (48) G3 (55) D4 (62) | C3 | 8 Viertel = 7680 Ticks (ab 15360) | — | C | +2 +2 +2 |
| ↺ | CQn5 → CQn5 | | | | | C3, G3, D4 | C D G | +0 +0 +0 |

- **Tonvorrat:** C-mixolydisch
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (Quintenmixtur); keine Satzfehlerkorrektur anwenden
- **Rollen:** LF
- **Register:** Bass B♭2, Spitze D4
- **XYZ-Eignung:** X 0.6–1.0 · Y 0.0–0.8 · Z 0.0–0.3
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-025
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-H-069 · Übermäßiger Großsept-Schimmer über Tonika

**Modell:** SF-b · **Funktion:** C(add9) → E/C → C(add9): E-Dur über C-Bass ergibt C+maj7 – glänzend-fremd.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cadd9 | C D E G | C3 (48) G3 (55) D4 (62) E4 (64) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | E/C | C E G♯ B | C3 (48) G♯3 (56) B3 (59) E4 (64) | C3 | 8 Viertel = 7680 Ticks (ab 7680) | C3, E4 | C E | +0 +1 -3 +0 |
| 3 | Cadd9 | C D E G | C3 (48) G3 (55) D4 (62) E4 (64) | C3 | 8 Viertel = 7680 Ticks (ab 15360) | C3, E4 | C E | +0 -1 +3 +0 |
| ↺ | Cadd9 → Cadd9 | | | | | C3, G3, D4, E4 | C D E G | +0 +0 +0 +0 |

- **Tonvorrat:** hexatonisch {C D♯ E G G♯ B}
- **Lokale Kontexte:** C-lydisch für Viertel 0–8; hexatonisch {C D♯ E G G♯ B} für Viertel 8–16; C-lydisch für Viertel 16–24
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass C3, Spitze E4
- **XYZ-Eignung:** X 0.7–1.0 · Y 0.0–0.6 · Z 0.2–0.5
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-020
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** D in Cadd9 liegt außerhalb der hexatonischen Sammlung: lokaler Kontext C-Lydisch für Takt 1–2 und 5–6.

### JG-H-070 · Reihe A, vertikal in Trichorde segmentiert

**Modell:** G7c · **Funktion:** Die eigene Zwölftonreihe A in vier Dreitonklänge geteilt (Ordnung 1–3, 4–6, 7–9, 10–12).

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | {C B E♭} | C E♭ B | C3 (48) B3 (59) E♭4 (63) | C3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | {D F♯ F} | D F F♯ | D3 (50) F3 (53) F♯4 (66) | D3 | 4 Viertel = 3840 Ticks (ab 3840) | — | — | +2 -6 +3 |
| 3 | {A A♭ C♯} | D♭ A♭ A | A2 (45) A♭3 (56) D♭4 (61) | A2 | 4 Viertel = 3840 Ticks (ab 7680) | — | — | -5 +3 -5 |
| 4 | {G B♭ E} | E G B♭ | G2 (43) E3 (52) B♭3 (58) | G2 | 4 Viertel = 3840 Ticks (ab 11520) | — | — | -2 -4 -3 |
| ↺ | {G B♭ E} → {C B E♭} | | | | | — | — | +5 +7 +5 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, KF
- **Register:** Bass G2, Spitze G♭4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.0–0.6 · Z 0.3–0.8
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-071
- **Kombination:** Studien: JG-S-018
- **Evidenz:** N (Verfahren) / E (Reihe) · **Quelle:** Q-MINN, Q-GASSI
- **Hinweis:** Reihe A = C B E♭ D F♯ F A A♭ C♯ G B♭ E. Drei Trichorde sind Typ (014), der letzte ist (036).

### JG-H-071 · Reihe A, vertikal in Tetrachorde segmentiert

**Modell:** G7c · **Funktion:** Drei Vierklänge aus Reihe A (Ordnung 1–4, 5–8, 9–12): dichter, weniger beweglich.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | {C B E♭ D} | C D E♭ B | C3 (48) D4 (62) E♭4 (63) B4 (71) | C3 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | {F♯ F A A♭} | F F♯ G♯ A | F2 (41) F♯3 (54) G♯3 (56) A4 (69) | F2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | -7 -8 -7 -2 |
| 3 | {C♯ G B♭ E} | C♯ E G A♯ | C♯3 (49) G3 (55) E4 (64) A♯4 (70) | C♯3 | 8 Viertel = 7680 Ticks (ab 15360) | — | — | +8 +1 +8 +1 |
| ↺ | {C♯ G B♭ E} → {C B E♭ D} | | | | | — | — | -1 +7 -1 +1 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF
- **Register:** Bass F2, Spitze B4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.2–0.7 · Z 0.3–0.8
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-070
- **Kombination:** Studien: JG-S-018
- **Evidenz:** E · **Quelle:** Q-MINN

### JG-H-072 · Reihe B als Dyadenfeld

**Modell:** G7c · **Funktion:** Sechs Zweiklänge aus der Keilreihe B (Ordnung 1–2, …, 11–12): sehr sparsam, dialogtauglich.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | {C G} | C G | C3 (48) G3 (55) | C3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | {C♯ F♯} | C♯ F♯ | C♯4 (61) F♯4 (66) | C♯4 | 4 Viertel = 3840 Ticks (ab 3840) | — | — | +13 +11 |
| 3 | {D B} | D B | D3 (50) B3 (59) | D3 | 4 Viertel = 3840 Ticks (ab 7680) | — | — | -11 -7 |
| 4 | {D♯ A♯} | D♯ A♯ | D♯4 (63) A♯4 (70) | D♯4 | 4 Viertel = 3840 Ticks (ab 11520) | — | — | +13 +11 |
| 5 | {G♯ F} | F G♯ | F3 (53) G♯3 (56) | F3 | 4 Viertel = 3840 Ticks (ab 15360) | — | — | -10 -14 |
| 6 | {A E} | E A | A3 (57) E4 (64) | A3 | 4 Viertel = 3840 Ticks (ab 19200) | — | — | +4 +8 |
| ↺ | {A E} → {C G} | | | | | — | — | -9 -9 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (Dyadenfeld ohne Stimmführung); keine Satzfehlerkorrektur anwenden
- **Rollen:** LF, TU
- **Register:** Bass C3, Spitze A♯4
- **XYZ-Eignung:** X 0.0–0.5 · Y 0.0–0.4 · Z 0.2–0.7
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-070
- **Kombination:** Schichtmodelle: JG-P-005
- **Evidenz:** E · **Quelle:** Q-MINN
- **Hinweis:** Reihe B = C G C♯ F♯ D B D♯ A♯ G♯ F A E.

### JG-H-073 · Pantriadisches Dreiklangsgleiten

**Modell:** PT-a · **Funktion:** Em → F → F♯m → G: Dreiklänge gleiten halbtonweise, Geschlecht wechselt; Mittelstimme hält wo möglich.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Em | E G B | E2 (40) B3 (59) E4 (64) G4 (67) | E2 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | F | C F A | F2 (41) C4 (60) F4 (65) A4 (69) | F2 | 4 Viertel = 3840 Ticks (ab 3840) | — | — | +1 +1 +1 +2 |
| 3 | F♯m | C♯ F♯ A | F♯2 (42) C♯4 (61) F♯4 (66) A4 (69) | F♯2 | 4 Viertel = 3840 Ticks (ab 7680) | A4 | A | +1 +1 +1 +0 |
| 4 | G | D G B | G2 (43) D4 (62) G4 (67) B4 (71) | G2 | 4 Viertel = 3840 Ticks (ab 11520) | — | — | +1 +1 +1 +2 |
| ↺ | G → Em | | | | | G4 | G B | -3 -3 -3 -4 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Parallelführung:** beabsichtigt (pantriadisches Gleiten); keine Satzfehlerkorrektur anwenden
- **Rollen:** KF, LF
- **Register:** Bass E2, Spitze B4
- **XYZ-Eignung:** X 0.2–0.6 · Y 0.6–1.0 · Z 0.5–1.0
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-018
- **Kombination:** —
- **Evidenz:** I · **Quelle:** Q-OMNI (Rezension „pantriadic chromaticism“)
- **Hinweis:** Partitur nicht eingesehen; Modell eigenständig.

### JG-H-074 · Halbverminderte Parallelkette abwärts

**Modell:** PT-b · **Funktion:** Bø7 → B♭ø7 → Aø7: chromatisch sinkende Klangobjekte; Spannung ohne Ziel.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Bø7 | D F A B | B2 (47) A3 (57) D4 (62) F4 (65) | B2 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | B♭ø7 | D♭ E A♭ B♭ | B♭2 (46) A♭3 (56) D♭4 (61) E4 (64) | B♭2 | 4 Viertel = 3840 Ticks (ab 3840) | — | — | -1 -1 -1 -1 |
| 3 | Aø7 | C E♭ G A | A2 (45) G3 (55) C4 (60) E♭4 (63) | A2 | 8 Viertel = 7680 Ticks (ab 7680) | — | — | -1 -1 -1 -1 |
| ↺ | Aø7 → Bø7 | | | | | — | A | +2 +2 +2 +2 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, KF
- **Register:** Bass A2, Spitze F4
- **XYZ-Eignung:** X 0.0–0.4 · Y 0.2–0.7 · Z 0.5–0.9
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben.
- **Fortsetzungen:** JG-H-009
- **Kombination:** —
- **Evidenz:** H/E · **Quelle:** —
- **Hinweis:** E4 in B♭ø7 = F♭ (verminderte Quinte).

### JG-H-075 · Moll-Mediante i – ♭vi – i (dunkle Monumentalität)

**Modell:** PT-c · **Funktion:** Cm → A♭m → Cm: E♭ liegt, G→A♭ und C→B (C♭) gegenläufig – schwere, langsame Verdunklung.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | Cm | C E♭ G | C2 (36) G3 (55) C4 (60) E♭4 (63) | C2 | 8 Viertel = 7680 Ticks (ab 0) | — | — | — |
| 2 | A♭m | E♭ A♭ B | A♭1 (32) A♭3 (56) B3 (59) E♭4 (63) | A♭1 | 8 Viertel = 7680 Ticks (ab 7680) | E♭4 | E♭ | -4 +1 -1 +0 |
| 3 | Cm | C E♭ G | C2 (36) G3 (55) C4 (60) E♭4 (63) | C2 | 8 Viertel = 7680 Ticks (ab 15360) | E♭4 | E♭ | +4 -1 +1 +0 |
| ↺ | Cm → Cm | | | | | C2, G3, C4, E♭4 | C E♭ G | +0 +0 +0 +0 |

- **Tonvorrat:** chromatisch (Reihen- bzw. Clusterfeld)
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB
- **Register:** Bass A♭1, Spitze E♭4
- **XYZ-Eignung:** X 0.0–0.3 · Y 0.5–1.0 · Z 0.0–0.4
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-061
- **Kombination:** Studien: JG-S-032
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Hexatonisch verwandt (Cm, A♭m ⊂ hexatonische Sammlung {B C E♭ E G A♭}).

### JG-H-076 · Helle Großterzkette im Wechselrhythmus (6-Viertel-Periode)

**Modell:** G4-Zyklus · **Funktion:** C → E → A♭ in je zwei Vierteln: jeder Wechsel hält einen Gemeinsamton physisch; die 6-Viertel-Periode läuft gegen den 4/4-Takt – hell, aber rastlos.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C | C E G | C3 (48) G3 (55) C4 (60) E4 (64) | C3 | 2 Viertel = 1920 Ticks (ab 0) | — | — | — |
| 2 | E | E G♯ B | E2 (40) B3 (59) E4 (64) G♯4 (68) | E2 | 2 Viertel = 1920 Ticks (ab 1920) | E4 | E | -8 +4 +4 +4 |
| 3 | A♭ | C E♭ A♭ | A♭2 (44) C4 (60) E♭4 (63) A♭4 (68) | A♭2 | 2 Viertel = 1920 Ticks (ab 3840) | A♭4 | A♭ | +4 +1 -1 +0 |
| ↺ | A♭ → C | | | | | C4 | C | +4 -5 -3 -4 |

- **Tonvorrat:** hexatonisch {C D♯ E G G♯ B}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, KF, LB
- **Register:** Bass E2, Spitze G♯4
- **XYZ-Eignung:** X 0.6–1.0 · Y 0.2–1.0 · Z 0.6–1.0
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-020, JG-H-024
- **Kombination:** Studien: JG-S-036
- **Evidenz:** E · **Quelle:** Q-MURPHY-S
- **Hinweis:** Gehalten: E4 (C→E), G♯4 = A♭4 (E→A♭), C4 (A♭→C).

### JG-H-077 · Ganzton-Schimmer: übermäßige Dreiklänge über liegendem C

**Modell:** WT-a · **Funktion:** C+ ↔ D+/C: zwei übermäßige Dreiklänge im Ganztonabstand über einem Orgelpunkt – licht, fremd, schwebend unruhig.

| # | Symbol | Tonmenge | Voicing (tief → hoch) | Bass | Dauer | physisch gehalten | Gemeinsamtöne | Stimmbewegung (Halbtöne, tief → hoch) |
|---|---|---|---|---|---|---|---|---|
| 1 | C+ | C E G♯ | C3 (48) C4 (60) E4 (64) G♯4 (68) | C3 | 4 Viertel = 3840 Ticks (ab 0) | — | — | — |
| 2 | D+/C | C D F♯ A♯ | C3 (48) D4 (62) F♯4 (66) A♯4 (70) | C3 | 4 Viertel = 3840 Ticks (ab 3840) | C3 | C | +0 +2 +2 +2 |
| ↺ | D+/C → C+ | | | | | C3 | C | +0 -2 -2 -2 |

- **Tonvorrat:** Ganzton {C D E F♯ G♯ A♯}
- **Einsatzstaffelung:** alle Töne gleichzeitig; gestaffelte Einsätze (je Stimme 0–1 Achtel versetzt, tiefe zuerst) zulässig
- **Rollen:** LF, LB (Pedal)
- **Register:** Bass C3, Spitze A♯4
- **XYZ-Eignung:** X 0.6–0.95 · Y 0.0–0.6 · Z 0.5–1.0
- **Pausen/Auslassungen:** LB darf entfallen; Mittelstimmen dürfen ausgedünnt werden, die physisch gehaltenen Töne bleiben.
- **Fortsetzungen:** JG-H-069
- **Kombination:** Studien: JG-S-036
- **Evidenz:** E · **Quelle:** —
- **Hinweis:** Ganztonfeld; kein Werkbeleg, als eigenständige Farbe geführt. Hell heißt hier „licht und fremd“, nicht fröhlich.

**Reihen der Bibliothek (eigene Konstruktionen, keine Goldsmith-Reihen):** Reihe A = C B E♭ D F♯ F A A♭ C♯ G B♭ E; Reihe B = C G C♯ F♯ D B D♯ A♯ G♯ F A E.

## 6. Rhythmische Grundformen JG-R

Rhythmusvorlagen sind tonhöhenfrei. Kategorien: 1 = echter Taktwechsel (im Host als eigene Periode realisiert); 2 = ungerade Gruppierung in fester Taktart; 3 = unabhängiger Zyklus (eigene Periodenlänge); 4 = Akzentverschiebung im regelmäßigen Puls; 5 = echte Polyrhythmik (Unterteilungsdifferenz); 6 = pulsloses Ereignisfeld; 7 = Kontraktion/Extension. Rhythmische Konstruktionen ohne Partiturbeleg sind als E (stilinspirierte Ausarbeitung) bzw. H gekennzeichnet.

**Umsetzung im konstanten DAW-Takt:** Jede Vorlage läuft mit eigener Periode ab ihrem Startpunkt. Kategorie 1 (echter Taktwechsel) wird nie als Taktartwechsel im Host umgesetzt, sondern als Periode mit Akzentmaske. Phasenlage zum Takt ergibt sich aus kgV(Periode, 3840).

### JG-R-001 · 3+3+2 Achtel, gehaltene Gruppen

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** 3+3+2 (Achtel) · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/1430/100 · 1440/1430/100 · 2880/950/100
- **Rollen:** KB, KF, LB · **XYZ:** X alle · Y 0.3–1.0 · Z 0.2–0.7
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** Studien: JG-S-027
- **Evidenz:** I/E · **Quelle:** Q-OMNI-R, Q-FAIR · **Hinweis:** Nur Gruppenanfänge erklingen, Töne bis zur nächsten Gruppe gehalten: Kraft ohne Hektik.

### JG-R-002 · 3+3+2 Achtel, durchlaufend mit Akzentmaske

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** 3+3+2 (Achtel), alle Achtel · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/384/104 · 480/384/58 · 960/384/58 · 1440/384/104 · 1920/384/58 · 2400/384/58 · 2880/384/104 · 3360/384/58
- **Rollen:** AR, KB · **XYZ:** X alle · Y 0.4–1.0 · Z 0.5–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 20 %
- **Kombination:** —
- **Evidenz:** I/E · **Quelle:** Q-OMNI-R · **Hinweis:** Bewegung entsteht aus der Akzentmaske, nicht aus der Dichte.

### JG-R-003 · 2+3+3 Achtel

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** 2+3+3 · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/950/100 · 960/1430/100 · 2400/1430/100
- **Rollen:** KB, KF · **XYZ:** X alle · Y 0.3–0.9 · Z 0.3–0.8
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-004 · 3+2+3 Achtel (symmetrisch-asymmetrisch)

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** 3+2+3 · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/1430/100 · 1440/950/100 · 2400/1430/100
- **Rollen:** KB, KF · **XYZ:** X alle · Y 0.3–0.9 · Z 0.3–0.7
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-005 · 3+3+3+3+4 Sechzehntel

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** 3+3+3+3+4 (Sechzehntel) · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/200/100 · 240/200/50 · 480/200/50 · 720/200/100 · 960/200/50 · 1200/200/50 · 1440/200/100 · 1680/200/50 · 1920/200/50 · 2160/200/100 · 2400/200/50 · 2640/200/50 · 2880/200/100 · 3120/200/50 · 3360/200/50 · 3600/200/50
- **Rollen:** AR · **XYZ:** X alle · Y 0.5–1.0 · Z 0.6–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 17 %
- **Kombination:** Schichtmodelle: JG-P-008; Studien: JG-S-027, JG-S-035
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Mechanische Unruhe; bei niedriger Velocity auch für geringe Intensität.

### JG-R-006 · 7-Achtel-Zyklus 2+2+3

- **Periode:** 3360 Ticks (3.5 Viertel); Rückkehr in Phase mit dem Takt nach 7 Takten
- **Gruppierung:** 2+2+3 (Periode 7 Achtel) · **Kategorie:** 3 (unabhängiger Zyklus (eigene Periodenlänge)), 1 (echter Taktwechsel (im Host als eigene Periode realisiert))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/950/100 · 960/950/100 · 1920/1430/100
- **Rollen:** KB, AR · **XYZ:** X alle · Y 0.3–1.0 · Z 0.5–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** —
- **Evidenz:** I/E · **Quelle:** Q-OMNI-R (ungerade Taktarten notiert) · **Hinweis:** Läuft phasenverschoben zum 4/4; Taktanfang und Zyklusanfang fallen alle 7 Takte zusammen.

### JG-R-007 · 7-Achtel-Zyklus 3+2+2 durchlaufend

- **Periode:** 3360 Ticks (3.5 Viertel); Rückkehr in Phase mit dem Takt nach 7 Takten
- **Gruppierung:** 3+2+2 (alle Achtel) · **Kategorie:** 3 (unabhängiger Zyklus (eigene Periodenlänge)), 1 (echter Taktwechsel (im Host als eigene Periode realisiert))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/384/98 · 480/384/60 · 960/384/60 · 1440/384/98 · 1920/384/60 · 2400/384/98 · 2880/384/60
- **Rollen:** AR · **XYZ:** X alle · Y 0.4–1.0 · Z 0.6–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 20 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-008 · 5-Achtel-Zyklus 3+2

- **Periode:** 2400 Ticks (2.5 Viertel); Rückkehr in Phase mit dem Takt nach 5 Takten
- **Gruppierung:** 3+2 (Periode 5 Achtel) · **Kategorie:** 3 (unabhängiger Zyklus (eigene Periodenlänge)), 1 (echter Taktwechsel (im Host als eigene Periode realisiert))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/1430/100 · 1440/950/100
- **Rollen:** KB, KF · **XYZ:** X alle · Y 0.3–0.9 · Z 0.5–0.9
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Zyklus und Takt fallen alle 5 Takte zusammen.

### JG-R-009 · 11-Achtel-Zyklus 3+3+2+3

- **Periode:** 5280 Ticks (5.5 Viertel); Rückkehr in Phase mit dem Takt nach 11 Takten
- **Gruppierung:** 3+3+2+3 (Periode 11 Achtel) · **Kategorie:** 3 (unabhängiger Zyklus (eigene Periodenlänge)), 1 (echter Taktwechsel (im Host als eigene Periode realisiert))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/1430/100 · 1440/1430/100 · 2880/950/100 · 3840/1430/100
- **Rollen:** KB · **XYZ:** X 0.0–0.6 · Y 0.5–1.0 · Z 0.6–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** —
- **Evidenz:** H · **Quelle:** Q-JGO-C1 (Fanrezension Capricorn One: „11/8 oder 3/4+5/8“) · **Hinweis:** Notation im Original ungeklärt; hier als Periode im 4/4.

### JG-R-010 · 13-Sechzehntel-Zyklus 3+3+3+4

- **Periode:** 3120 Ticks (3.25 Viertel); Rückkehr in Phase mit dem Takt nach 13 Takten
- **Gruppierung:** 3+3+3+4 (Periode 13 Sechzehntel) · **Kategorie:** 3 (unabhängiger Zyklus (eigene Periodenlänge))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/200/96 · 240/200/48 · 480/200/48 · 720/200/96 · 960/200/48 · 1200/200/48 · 1440/200/96 · 1680/200/48 · 1920/200/48 · 2160/200/96 · 2400/200/48 · 2640/200/48 · 2880/200/48
- **Rollen:** AR · **XYZ:** X alle · Y 0.2–0.8 · Z 0.6–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 17 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-011 · 9-Sechzehntel-Zyklus 2+2+2+3

- **Periode:** 2160 Ticks (2.25 Viertel); Rückkehr in Phase mit dem Takt nach 9 Takten
- **Gruppierung:** 2+2+2+3 (Periode 9 Sechzehntel) · **Kategorie:** 3 (unabhängiger Zyklus (eigene Periodenlänge))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/200/92 · 240/200/46 · 480/200/92 · 720/200/46 · 960/200/92 · 1200/200/46 · 1440/200/92 · 1680/200/46 · 1920/200/46
- **Rollen:** AR · **XYZ:** X alle · Y 0.2–0.7 · Z 0.5–0.9
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 17 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-012 · Viertel-Gruppierung 3+3+2 über zwei Takte

- **Periode:** 7680 Ticks (8 Viertel); Rückkehr in Phase mit dem Takt nach 2 Takten
- **Gruppierung:** 3+3+2 (Viertel) · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/2870/96 · 2880/2870/96 · 5760/1910/96
- **Rollen:** LB, KF, LF · **XYZ:** X alle · Y 0.5–1.0 · Z 0.0–0.4
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 0 %
- **Kombination:** Schichtmodelle: JG-P-008; Studien: JG-S-008, JG-S-032
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Langsame Asymmetrie: kraftvoll, aber ruhig.

### JG-R-013 · Punktierte Halbe gegen 4/4

- **Periode:** 2880 Ticks (3 Viertel); Rückkehr in Phase mit dem Takt nach 3 Takten
- **Gruppierung:** Periode 3 Viertel · **Kategorie:** 3 (unabhängiger Zyklus (eigene Periodenlänge))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/2860/90
- **Rollen:** LB, LF, KF · **XYZ:** X alle · Y 0.2–0.9 · Z 0.2–0.5
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Hemiolische Langzeitverschiebung; trifft den Taktanfang alle 3 Takte.

### JG-R-014 · Vertauschter Backbeat (Akzente auf 2+ und 4+)

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** Achtelpuls, Akzente 2+ und 4+ · **Kategorie:** 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/380/56 · 480/380/56 · 960/380/56 · 1440/380/100 · 1920/380/56 · 2400/380/56 · 2880/380/56 · 3360/380/100
- **Rollen:** AR, KB · **XYZ:** X alle · Y 0.3–0.9 · Z 0.5–0.9
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 21 %
- **Kombination:** —
- **Evidenz:** N (Technik) · **Quelle:** Q-CAIRNS (Hoosiers, switched backbeat) · **Hinweis:** Nur Technik übernommen, keine Sportmusik-Gestik.

### JG-R-015 · Wandernder Akzent alle 3 Achtel im Achtelpuls

- **Periode:** 1440 Ticks (1.5 Viertel); Rückkehr in Phase mit dem Takt nach 3 Takten
- **Gruppierung:** Puls 8tel, Akzentperiode 3 · **Kategorie:** 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/380/100 · 480/380/54 · 960/380/54
- **Rollen:** AR · **XYZ:** X alle · Y 0.2–0.8 · Z 0.5–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 21 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Die Akzentperiode läuft gegen den Takt; Notendichte bleibt konstant.

### JG-R-016 · Akzent alle 5 Sechzehntel im Sechzehntelpuls

- **Periode:** 1200 Ticks (1.25 Viertel); Rückkehr in Phase mit dem Takt nach 5 Takten
- **Gruppierung:** Puls 16tel, Akzentperiode 5 · **Kategorie:** 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/200/96 · 240/200/44 · 480/200/44 · 720/200/44 · 960/200/44
- **Rollen:** AR · **XYZ:** X alle · Y 0.2–0.7 · Z 0.6–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 17 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-017 · Triolen-Echo (Ereignis und zwei verklingende Kopien)

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** Ereignis + Kopien im Triolenabstand · **Kategorie:** 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/300/96 · 320/300/72 · 640/300/50
- **Rollen:** TU, GS, AR · **XYZ:** X alle · Y 0.1–0.8 · Z 0.2–0.7
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 77 %
- **Kombination:** Studien: JG-S-028
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN (Echoplex, Patton) · **Hinweis:** Echo als ausgeschriebene MIDI-Ereignisse, kein Audioeffekt; Rest des Takts frei.

### JG-R-018 · Halbe-Triolen gegen Viertel (3:2)

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** 3 Schläge pro Takt gegen 4 · **Kategorie:** 5 (echte Polyrhythmik (Unterteilungsdifferenz))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/1260/84 · 1280/1260/84 · 2560/1260/84
- **Rollen:** KF, LF, GS · **XYZ:** X alle · Y 0.3–0.9 · Z 0.4–0.8
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 2 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** Q-HEINE (Polyrhythmik allgemein, sekundär)

### JG-R-019 · Ganztakt-Triolen (3 über 2 Takte)

- **Periode:** 7680 Ticks (8 Viertel); Rückkehr in Phase mit dem Takt nach 2 Takten
- **Gruppierung:** 3 Schläge pro 2 Takte · **Kategorie:** 5 (echte Polyrhythmik (Unterteilungsdifferenz))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/2540/88 · 2560/2540/88 · 5120/2540/88
- **Rollen:** LB, LF, KF · **XYZ:** X alle · Y 0.5–1.0 · Z 0.0–0.4
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** Schichtmodelle: JG-P-016; Studien: JG-S-009
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Sehr langsame Polyrhythmik: Kraft ohne Hektik.

### JG-R-020 · Ritual 2+3 in Vierteln (fünf Schläge, dann Pause)

- **Periode:** 7680 Ticks (8 Viertel); Rückkehr in Phase mit dem Takt nach 2 Takten
- **Gruppierung:** 2+3 Viertel + 3 Viertel Pause · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/900/100 · 960/900/80 · 1920/900/96 · 2880/900/78 · 3840/900/78
- **Rollen:** LB, KF, TU, HM · **XYZ:** X 0.0–0.5 · Y 0.3–1.0 · Z 0.0–0.5
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 41 %
- **Kombination:** Studien: JG-S-004
- **Evidenz:** N (Zellbau) / E · **Quelle:** Q-INDR (Ave Satani: Zwei- plus Dreitonfigur) · **Hinweis:** Eigene Rhythmisierung; nur das Prinzip 2+3 auf einer Tonhöhe ist belegt.

### JG-R-021 · Ritual 2+3 komprimiert auf einen Takt (Achtel)

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** 2+3 Achtel + 3 Achtel Pause · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart), 7 (Kontraktion/Extension)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/440/100 · 480/440/80 · 960/440/96 · 1440/440/78 · 1920/440/78
- **Rollen:** KB, TU, HM · **XYZ:** X 0.0–0.5 · Y 0.4–1.0 · Z 0.3–0.7
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 43 %
- **Kombination:** —
- **Evidenz:** N (Kompression) / E · **Quelle:** Q-INDR (a2: Kompression auf einen Takt)

### JG-R-022 · Pulsloses Ereignisfeld A (4 Takte, 3 Ereignisse)

- **Periode:** 15360 Ticks (16 Viertel); Rückkehr in Phase mit dem Takt nach 4 Takten
- **Gruppierung:** keine Pulsbindung · **Kategorie:** 6 (pulsloses Ereignisfeld)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 1200/1920/70 · 6560/2880/58 · 12240/2400/64
- **Rollen:** TU, LF, ST · **XYZ:** X alle · Y 0.0–0.5 · Z 0.2–0.7
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 53 %
- **Kombination:** —
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR (unregelmäßige Impulse) · **Hinweis:** Positionen bewusst nicht auf Zählzeiten.

### JG-R-023 · Pulsloses Ereignisfeld B (8 Takte, 4 Ereignisse, eines lang)

- **Periode:** 30720 Ticks (32 Viertel); Rückkehr in Phase mit dem Takt nach 8 Takten
- **Gruppierung:** keine Pulsbindung · **Kategorie:** 6 (pulsloses Ereignisfeld)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 1440/4800/60 · 8880/960/72 · 17040/6720/54 · 26240/1920/66
- **Rollen:** TU, GS, LF · **XYZ:** X alle · Y 0.0–0.4 · Z 0.0–0.6
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 53 %
- **Kombination:** —
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR

### JG-R-024 · Atmender Liegeklang (6 Takte an, 2 Takte Lücke)

- **Periode:** 30720 Ticks (32 Viertel); Rückkehr in Phase mit dem Takt nach 8 Takten
- **Gruppierung:** 6+2 Takte · **Kategorie:** 6 (pulsloses Ereignisfeld)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/23000/64
- **Rollen:** LF, LB · **XYZ:** X alle · Y 0.0–0.6 · Z 0.0–0.4
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 25 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Die Lücke ist eine Möglichkeit, keine Pflicht (Gate-Atmung).

### JG-R-025 · Unterteilungskontraktion: Triolen → Sechzehntel

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** 6 Triolenachtel, dann 8 Sechzehntel · **Kategorie:** 7 (Kontraktion/Extension)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/300/60 · 320/300/63 · 640/300/66 · 960/300/69 · 1280/300/72 · 1600/300/75 · 1920/220/70 · 2160/220/73 · 2400/220/76 · 2640/220/79 · 2880/220/82 · 3120/220/85 · 3360/220/88 · 3600/220/91
- **Rollen:** AR, TU · **XYZ:** X 0.0–0.5 · Y 0.3–0.9 · Z 0.6–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 7 %
- **Kombination:** —
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR (Alien) · **Hinweis:** Steigernd: nur selten einsetzen.

### JG-R-026 · Extension: Gruppe wächst 3 → 4 → 5 Achtel

- **Periode:** 5760 Ticks (6 Viertel); Rückkehr in Phase mit dem Takt nach 3 Takten
- **Gruppierung:** 3+4+5 Achtel (Periode 12 Achtel) · **Kategorie:** 7 (Kontraktion/Extension), 3 (unabhängiger Zyklus (eigene Periodenlänge))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/1400/96 · 1440/1880/90 · 3360/2360/86
- **Rollen:** KB, KF · **XYZ:** X alle · Y 0.3–1.0 · Z 0.4–0.9
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 2 %
- **Kombination:** —
- **Evidenz:** I (Prinzip) · **Quelle:** Q-ASK (Fananalyse „The Hunt“: Ostinato wird erweitert)

### JG-R-027 · Kontraktion: Gruppe schrumpft 5 → 4 → 3 Achtel

- **Periode:** 5760 Ticks (6 Viertel); Rückkehr in Phase mit dem Takt nach 3 Takten
- **Gruppierung:** 5+4+3 Achtel · **Kategorie:** 7 (Kontraktion/Extension), 3 (unabhängiger Zyklus (eigene Periodenlänge))
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/2360/96 · 2400/1880/90 · 4320/1400/86
- **Rollen:** KB, KF · **XYZ:** X alle · Y 0.3–1.0 · Z 0.4–0.9
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 2 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-028 · Tick-Tack mit Auslassung (7er-Periode)

- **Periode:** 3360 Ticks (3.5 Viertel); Rückkehr in Phase mit dem Takt nach 7 Takten
- **Gruppierung:** sechs Achtel + eine Achtel Pause · **Kategorie:** 3 (unabhängiger Zyklus (eigene Periodenlänge)), 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/300/70 · 480/300/52 · 960/300/70 · 1440/300/52 · 1920/300/70 · 2400/300/52
- **Rollen:** AR · **XYZ:** X alle · Y 0.1–0.7 · Z 0.5–1.0
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 46 %
- **Kombination:** —
- **Evidenz:** I · **Quelle:** Rezensionen Total Recall/Basic Instinct („Tick-Tack“) · **Hinweis:** Mechanische Unruhe bei geringer Intensität.

### JG-R-029 · Antizipierter Stoß (Akzent auf 4+), Periode 2 Takte

- **Periode:** 7680 Ticks (8 Viertel); Rückkehr in Phase mit dem Takt nach 2 Takten
- **Gruppierung:** ein Stoß auf 4+, gebunden in den nächsten Takt · **Kategorie:** 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 3360/1420/104
- **Rollen:** KF, KB, ST · **XYZ:** X alle · Y 0.5–1.0 · Z 0.3–0.8
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 82 %
- **Kombination:** Studien: JG-S-025
- **Evidenz:** E · **Quelle:** —

### JG-R-030 · Blockwechsel Puls/Stopp (2 Takte Puls, 2 Takte Stille)

- **Periode:** 15360 Ticks (16 Viertel); Rückkehr in Phase mit dem Takt nach 4 Takten
- **Gruppierung:** 16 Achtel, dann 2 Takte Pause · **Kategorie:** 6 (pulsloses Ereignisfeld), 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/400/90 · 480/400/60 · 960/400/60 · 1440/400/60 · 1920/400/90 · 2400/400/60 · 2880/400/60 · 3360/400/60 · 3840/400/90 · 4320/400/60 · 4800/400/60 · 5280/400/60 · 5760/400/90 · 6240/400/60 · 6720/400/60 · 7200/400/60
- **Rollen:** AR, KB · **XYZ:** X alle · Y 0.3–0.9 · Z 0.4–0.9
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 58 %
- **Kombination:** Schichtmodelle: JG-P-012
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR (First Contact: Rhythmusstopp)

### JG-R-031 · Schreitend punktiert (punktierte Viertel + Achtel)

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** lang-kurz ×2 · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/1400/92 · 1440/440/66 · 1920/1400/88 · 3360/440/62
- **Rollen:** LB, KB, HM · **XYZ:** X alle · Y 0.4–1.0 · Z 0.1–0.5
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 4 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-032 · Komplementärschicht zu JG-R-001

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** füllt Lücken von 3+3+2 · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 480/400/60 · 1920/400/58 · 3360/400/62
- **Rollen:** AR, KF, TU · **XYZ:** X alle · Y 0.3–0.9 · Z 0.4–0.9
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 69 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Nur zusammen mit JG-R-001 verwenden.

### JG-R-033 · Komplementärschicht zu JG-R-014 (Viertel 1 und 3)

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** tiefe Viertel auf 1 und 3 · **Kategorie:** 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/900/80 · 1920/900/76
- **Rollen:** KB, LB · **XYZ:** X alle · Y 0.3–0.9 · Z 0.4–0.8
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 53 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-034 · Unregelmäßige Wiederholung einer Zweischlag-Zelle

- **Periode:** 15360 Ticks (16 Viertel); Rückkehr in Phase mit dem Takt nach 4 Takten
- **Gruppierung:** Zelle 2 Viertel, Abstände 1, 2, 4 Viertel · **Kategorie:** 6 (pulsloses Ereignisfeld)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/920/84 · 960/920/70 · 2880/920/82 · 3840/920/68 · 6720/920/80 · 7680/920/66 · 12480/920/78 · 13440/920/64
- **Rollen:** TU, KB, GS · **XYZ:** X alle · Y 0.1–0.7 · Z 0.4–0.9
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 52 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-R-035 · Echo mit wechselndem Abstand (Achtel, punktierte Achtel, Viertel)

- **Periode:** 7680 Ticks (8 Viertel); Rückkehr in Phase mit dem Takt nach 2 Takten
- **Gruppierung:** Abstände 480 / 720 / 960 Ticks · **Kategorie:** 4 (Akzentverschiebung im regelmäßigen Puls)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/400/96 · 480/400/74 · 1200/400/58 · 2160/400/44
- **Rollen:** TU, GS · **XYZ:** X alle · Y 0.1–0.7 · Z 0.3–0.8
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 79 %
- **Kombination:** —
- **Evidenz:** N (Prinzip) / E · **Quelle:** Q-STEIN

### JG-R-036 · Ganztaktiges Gewicht (ein Schlag pro Takt)

- **Periode:** 3840 Ticks (4 Viertel); Rückkehr in Phase mit dem Takt nach 1 Takten
- **Gruppierung:** ein Schlag · **Kategorie:** 2 (ungerade Gruppierung in fester Taktart)
- **Ereignisse (Einsatz Ticks, Dauer Ticks, Velocity):** 0/3800/92
- **Rollen:** LB, LF, KF · **XYZ:** X alle · Y 0.4–1.0 · Z 0.0–0.3
- **Pausen:** Lücken zwischen den Ereignissen sind Teil der Vorlage; Gesamtpausenanteil 1 %
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Stabile Kraft.

## 7. Bassgrundformen JG-B

Tonhöhenregeln: R = Basston der aktuell gültigen Harmonie (bei Slash-Akkorden der Slash-Bass), 5 = reine Quinte über R, O = Oktave über R, R±n = n Halbtöne relativ zu R, P = unabhängiger Pedalton (P+n relativ). Die Tonhöhe wird zum Anschlagszeitpunkt bestimmt; die Periode startet bei Harmoniewechseln nicht neu.

### JG-B-001 · Liegendes Pedal (Drone)

- **Periode:** 15360 Ticks (16 Viertel) · **Register:** C1–G2 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/15340/70/P
- **Kurzform:** Pedalton bleibt unabhängig von Harmoniewechseln
- **Harmonische Zulässigkeit:** Pedal autorisiert Dissonanzen in LF/KF (F)
- **XYZ:** X alle · Y 0.0–1.0 · Z 0.0–0.6
- **Kombination:** Schichtmodelle: JG-P-004, JG-P-011, JG-P-017; Studien: JG-S-016, JG-S-019, JG-S-023
- **Evidenz:** N · **Quelle:** Q-RICH, Q-STEIN · **Hinweis:** Unabhängige Pedallebensdauer; Wiederanschlag optional.

### JG-B-002 · Pedal mit seltener Halbtonhebung

- **Periode:** 61440 Ticks (64 Viertel) · **Register:** C1–G2 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/30700/66/P · 30720/30700/66/P+1
- **Kurzform:** P, nach langer Dauer P+1
- **Harmonische Zulässigkeit:** Nur, wenn LF-Harmonie P+1 autorisiert oder pausiert
- **XYZ:** X 0.0–0.4 · Y 0.0–0.6 · Z 0.3–0.7
- **Kombination:** —
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR (Alien) · **Hinweis:** Eskalierend: nie periodisch wiederholen.

### JG-B-003 · Ritualbass halbe Noten

- **Periode:** 7680 Ticks (8 Viertel) · **Register:** D1–D2 · **Rollen:** LB, KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/1880/96/R · 1920/1880/88/R · 3840/1880/92/R
- **Kurzform:** R R R –
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X 0.0–0.4 · Y 0.5–1.0 · Z 0.0–0.4
- **Kombination:** Schichtmodelle: JG-P-009; Studien: JG-S-003
- **Evidenz:** I/E · **Quelle:** Q-INDR, Filmtracks Omen (schwerer Orchesterbass)

### JG-B-004 · Kleinterz-Pendelbass

- **Periode:** 15360 Ticks (16 Viertel) · **Register:** C1–G2 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/7660/80/R · 7680/7660/80/R-3
- **Kurzform:** R ↔ R−3
- **Harmonische Zulässigkeit:** R−3 muss im Tonvorrat liegen (oktatonisch erfüllt)
- **XYZ:** X 0.0–0.5 · Y 0.2–0.8 · Z 0.2–0.6
- **Kombination:** —
- **Evidenz:** N (oktatonischer Kleinterzbass, sekundär) / E · **Quelle:** Q-HEINE

### JG-B-005 · Tritonus-Bass-Pendel

- **Periode:** 15360 Ticks (16 Viertel) · **Register:** C1–A2 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/7660/82/R · 7680/7660/82/R+6
- **Kurzform:** R ↔ R+6
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X 0.0–0.4 · Y 0.3–0.9 · Z 0.4–0.8
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Mit G2-Paaren (JG-H-008 bis -012).

### JG-B-006 · Chromatischer Bassabstieg unter stehender Fläche

- **Periode:** 15360 Ticks (16 Viertel) · **Register:** C1–A2 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/3820/74/R · 3840/3820/74/R-1 · 7680/3820/74/R-2 · 11520/3820/74/R-3
- **Kurzform:** R, R−1, R−2, R−3
- **Harmonische Zulässigkeit:** Fläche muss Bassreibungen autorisieren (U) oder chromatisch deklariert sein
- **XYZ:** X 0.0–0.5 · Y 0.1–0.7 · Z 0.3–0.7
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Wechselnde Basslinie unter statischer LF-Fläche.

### JG-B-007 · Bass folgt der Umkehrung (Basston des Voicings)

- **Periode:** 3840 Ticks (4 Viertel) · **Register:** C1–C3 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/3820/76/R
- **Kurzform:** Basston laut Harmonievorlage
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.0–1.0 · Z 0.0–0.5
- **Kombination:** Schichtmodelle: JG-P-010; Studien: JG-S-013
- **Evidenz:** N · **Quelle:** alle JG-H · **Hinweis:** Standardfall: verbindlicher Bass jeder JG-H-Vorlage.

### JG-B-008 · Isolierte fallende Oktave auf unbetonter Zählzeit

- **Periode:** 15360 Ticks (16 Viertel) · **Register:** C1–C3 · **Rollen:** KB, TU
- **Noten (Einsatz/Dauer/Velocity/Regel):** 1440/960/78/O · 2400/1920/70/R
- **Kurzform:** O → R, danach Stille
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X 0.0–0.5 · Y 0.0–0.5 · Z 0.2–0.6
- **Kombination:** Studien: JG-S-002
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR (Leviathan) · **Hinweis:** Die Stille nach dem Ereignis gehört zur Vorlage.

### JG-B-009 · KB-Ostinato 3+3+2

- **Periode:** 3840 Ticks (4 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/600/100/R · 1440/600/84/R · 2880/600/92/O
- **Kurzform:** R R O
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.5–1.0 · Z 0.5–1.0
- **Kombination:** Schichtmodelle: JG-P-001; Studien: JG-S-015
- **Evidenz:** I/E · **Quelle:** Q-OMNI-R

### JG-B-010 · KB-Ostinato 2+3+3 mit Quinte

- **Periode:** 3840 Ticks (4 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/600/100/R · 960/600/84/5 · 2400/600/90/R
- **Kurzform:** R 5 R
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.5–1.0 · Z 0.5–1.0
- **Kombination:** Studien: JG-S-035
- **Evidenz:** E · **Quelle:** —

### JG-B-011 · KB 7-Achtel-Zyklus

- **Periode:** 3360 Ticks (3.5 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/400/100/R · 960/400/80/R · 1920/400/90/O · 2400/400/70/5
- **Kurzform:** R R O 5 (2+2+1+2)
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.5–1.0 · Z 0.6–1.0
- **Kombination:** Schichtmodelle: JG-P-008, JG-P-012; Studien: JG-S-008, JG-S-025, JG-S-034
- **Evidenz:** E · **Quelle:** Q-OMNI-R · **Hinweis:** Startet bei Akkordwechsel NICHT neu; Tonhöhen folgen der aktuell gültigen Harmonie.

### JG-B-012 · KB 5-Achtel-Zyklus

- **Periode:** 2400 Ticks (2.5 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/1300/98/R · 1440/800/80/R
- **Kurzform:** R(3) R(2)
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.4–1.0 · Z 0.5–0.9
- **Kombination:** Studien: JG-S-025
- **Evidenz:** E · **Quelle:** —

### JG-B-013 · KB 11-Achtel-Zyklus, stampfend

- **Periode:** 5280 Ticks (5.5 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/1300/104/R · 1440/1300/90/R · 2880/840/96/5 · 3840/1300/92/R
- **Kurzform:** R R 5 R (3+3+2+3)
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X 0.0–0.5 · Y 0.6–1.0 · Z 0.6–1.0
- **Kombination:** Studien: JG-S-025, JG-S-027
- **Evidenz:** H · **Quelle:** Q-JGO-C1 (Fanrezension)

### JG-B-014 · KB 13-Sechzehntel-Zyklus

- **Periode:** 3120 Ticks (3.25 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/600/100/R · 720/600/76/R · 1440/600/84/O · 2160/840/90/R-1
- **Kurzform:** R R O R−1
- **Harmonische Zulässigkeit:** R−1 nur, wenn Tonvorrat chromatisch/oktatonisch oder als V zu R
- **XYZ:** X 0.0–0.5 · Y 0.5–1.0 · Z 0.7–1.0
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-B-015 · Stampfender Achtelbass mit 3+3+2-Akzent

- **Periode:** 3840 Ticks (4 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/380/104/R · 480/380/64/R · 960/380/64/R · 1440/380/104/R · 1920/380/64/R · 2400/380/64/R · 2880/380/104/R · 3360/380/64/R
- **Kurzform:** R ×8, Akzente 1/4/7
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.6–1.0 · Z 0.6–1.0
- **Kombination:** —
- **Evidenz:** I · **Quelle:** Q-JGO-C1 (stampfende Basslinie), Q-OMNI-R

### JG-B-016 · Antwortbass (Dialog)

- **Periode:** 7680 Ticks (8 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 5280/1440/76/R · 6720/920/64/O
- **Kurzform:** schweigt, antwortet spät mit R → O
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.1–0.7 · Z 0.2–0.6
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Einsatz bevorzugt nach Ende einer TU-/HM-Phrase.

### JG-B-017 · Melodisches phrygisches Bassostinato

- **Periode:** 7680 Ticks (8 Viertel) · **Register:** C1–C3 · **Rollen:** KB, LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/940/90/R · 960/940/74/R+1 · 1920/1900/84/R · 3840/940/86/R+3 · 4800/940/72/R+1 · 5760/1900/80/R
- **Kurzform:** R ♭2 R | ♭3 ♭2 R
- **Harmonische Zulässigkeit:** Tonvorrat phrygisch (oder oktatonisch für ♭2/♭3)
- **XYZ:** X 0.0–0.4 · Y 0.3–0.9 · Z 0.2–0.6
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-B-018 · Doppelpedal Grundton + Quinte

- **Periode:** 15360 Ticks (16 Viertel) · **Register:** C1–C3 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/15340/74/P · 0/15340/66/P+7
- **Kurzform:** P + Quinte
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.4–1.0 · Z 0.0–0.4
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Monumentale Stabilität.

### JG-B-019 · Großterzwanderung des Basses (hexatonisch)

- **Periode:** 46080 Ticks (48 Viertel) · **Register:** C1–A2 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/15340/76/R · 15360/15340/76/R-4 · 30720/15340/76/R-8
- **Kurzform:** R, R−4, R−8
- **Harmonische Zulässigkeit:** Mit G1-/G4-Zyklen
- **XYZ:** X 0.2–0.8 · Y 0.2–0.8 · Z 0.1–0.5
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-B-020 · Synkopischer Zweiton-Bass lang–kurz

- **Periode:** 3840 Ticks (4 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/2380/92/R · 3360/460/74/O
- **Kurzform:** R (lang) … O (Antizipation)
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.4–1.0 · Z 0.3–0.7
- **Kombination:** Studien: JG-S-028
- **Evidenz:** E · **Quelle:** —

### JG-B-021 · Schrittbass diatonisch abwärts (Choralbass)

- **Periode:** 15360 Ticks (16 Viertel) · **Register:** C1–C3 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/3820/80/R · 3840/3820/80/R · 7680/3820/80/R · 11520/3820/80/R
- **Kurzform:** folgt den Choral-Grundtönen schrittweise
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X 0.0–0.6 · Y 0.4–1.0 · Z 0.0–0.3
- **Kombination:** Schichtmodelle: JG-P-001
- **Evidenz:** E · **Quelle:** Q-STEIN (Choral)

### JG-B-022 · Puls-Bass mit vertauschtem Backbeat

- **Periode:** 3840 Ticks (4 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/380/60/R · 480/380/60/R · 960/380/60/R · 1440/380/98/R · 1920/380/60/R · 2400/380/60/R · 2880/380/60/5 · 3360/380/98/5
- **Kurzform:** R-Achtel, Akzente 2+/4+
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.3–0.9 · Z 0.5–0.9
- **Kombination:** Schichtmodelle: JG-P-014; Studien: JG-S-021
- **Evidenz:** N (Technik) · **Quelle:** Q-CAIRNS

### JG-B-023 · Hemiolen-Bass (punktierte Halbe)

- **Periode:** 2880 Ticks (3 Viertel) · **Register:** C1–C3 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/2850/84/R
- **Kurzform:** R alle 3 Viertel
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.4–1.0 · Z 0.1–0.5
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

### JG-B-024 · Langer Bass mit Wiederaufnahme

- **Periode:** 15360 Ticks (16 Viertel) · **Register:** C1–C3 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/7660/72/R
- **Kurzform:** R 2 Takte, 2 Takte Pause
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.0–0.6 · Z 0.0–0.4
- **Kombination:** Studien: JG-S-018
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Reduktion und Wiederaufnahme im Bass.

### JG-B-025 · Tiefe Oktav-Gewichtsschicht 3+3+2 Viertel

- **Periode:** 7680 Ticks (8 Viertel) · **Register:** C1–C3 · **Rollen:** LB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/2850/100/R · 0/2850/86/O · 2880/2850/96/R · 2880/2850/82/O · 5760/1890/98/R · 5760/1890/84/O
- **Kurzform:** R+O auf 3+3+2 Viertel
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X 0.0–0.6 · Y 0.7–1.0 · Z 0.0–0.4
- **Kombination:** Schichtmodelle: JG-P-016; Studien: JG-S-009
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Kraft ohne Hektik.

### JG-B-026 · Kontrahierende Bassfigur 7 → 6 → 5 Achtel

- **Periode:** 8640 Ticks (9 Viertel) · **Register:** C1–C3 · **Rollen:** KB
- **Noten (Einsatz/Dauer/Velocity/Regel):** 0/1420/96/R · 1440/940/80/R · 2400/940/86/O · 3360/1420/96/R · 4800/1420/82/R · 6240/1420/96/R · 7680/940/84/O
- **Kurzform:** 3+2+2 | 3+3 | 3+2
- **Harmonische Zulässigkeit:** folgt der Harmonie (R = Basston des aktuellen Klangs)
- **XYZ:** X alle · Y 0.5–1.0 · Z 0.6–1.0
- **Kombination:** —
- **Evidenz:** I (Prinzip) · **Quelle:** Q-ASK

## 8. Geordnete Ostinato- und Sequencer-Figuren JG-Q

Tonhöhen sind als Intervall zum Anker angegeben (Anker = Grundton der gültigen Harmonie oder fester Start-/Reihenton). Die Tabelle zeigt die Referenzrealisierung im Referenzkontext mit geprüften Tonabsichten. Die Ordnung der Töne ist Teil der Identität.

### JG-Q-001 · Moll-Septakkord-Arpeggio in Triolen, aufwärts

- **Periode:** 3840 Ticks (4 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** Cm7 · **Tonvorrat:** C-dorisch
- **Rollen:** AR, GS, HM · **Register:** G3–C6 · **XYZ:** X 0.0–0.6 · Y 0.2–0.8 · Z 0.3–0.8
- **Kombination:** Schichtmodelle: JG-P-001, JG-P-007; Studien: JG-S-015
- **Evidenz:** N (Akkordtyp und Rhythmusart) / E · **Quelle:** Q-STEIN (Patton-Echo-Motiv: Moll-Septakkord) · **Hinweis:** Eigene Rhythmisierung; Kopf aus drei Triolenachteln mit gehaltenem vierten Ton. Nicht als Patton-Zitat ausspielen.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 0 (T1/1) | 300 | 92 | +0 | A | Cm7 |
| 2 | E♭4 (63) | 320 (T1/1.333) | 300 | 76 | +3 | A | Cm7 |
| 3 | G4 (67) | 640 (T1/1.667) | 300 | 82 | +7 | A | Cm7 |
| 4 | B♭4 (70) | 960 (T1/2) | 1440 | 88 | +10 | A | Cm7 |

### JG-Q-002 · Moll-Septakkord-Arpeggio, Krebs

- **Periode:** 3840 Ticks (4 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** Cm7 · **Tonvorrat:** C-dorisch
- **Rollen:** AR, GS · **Register:** G3–C6 · **XYZ:** X 0.0–0.6 · Y 0.2–0.8 · Z 0.3–0.8
- **Kombination:** Schichtmodelle: JG-P-001
- **Evidenz:** N (Krebs belegt) / E · **Quelle:** Q-STEIN

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | B♭4 (70) | 0 (T1/1) | 300 | 92 | +10 | A | Cm7 |
| 2 | G4 (67) | 320 (T1/1.333) | 300 | 76 | +7 | A | Cm7 |
| 3 | E♭4 (63) | 640 (T1/1.667) | 300 | 82 | +3 | A | Cm7 |
| 4 | C4 (60) | 960 (T1/2) | 1440 | 88 | +0 | A | Cm7 |

### JG-Q-003 · Reihen-Ostinato A in Sechzehnteln (Periode 3 Viertel)

- **Periode:** 2880 Ticks (3 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** {C C♯ D E♭ E F F♯ G A♭ A B♭ B} · **Tonvorrat:** chromatisch (Reihe A, geordnet)
- **Rollen:** AR · **Register:** C4–C6 · **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.4–0.9
- **Kombination:** Schichtmodelle: JG-P-005; Studien: JG-S-018
- **Evidenz:** N (Verfahren) / E (Reihe) · **Quelle:** Q-MINN (Reihe als Klavier-Ostinato) · **Hinweis:** Periode 12 Sechzehntel gegen 16 im Takt: Phasenverschiebung um ein Viertel pro Takt. Transposition nur als Langzeitparameter (JG-E-003).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 0 (T1/1) | 210 | 74 | +0 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 2 | B4 (71) | 240 (T1/1.25) | 210 | 52 | +11 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 3 | E♭4 (63) | 480 (T1/1.5) | 210 | 52 | +3 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 4 | D4 (62) | 720 (T1/1.75) | 210 | 74 | +2 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 5 | G♭4 (66) | 960 (T1/2) | 210 | 52 | +6 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 6 | F4 (65) | 1200 (T1/2.25) | 210 | 52 | +5 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 7 | A4 (69) | 1440 (T1/2.5) | 210 | 74 | +9 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 8 | A♭4 (68) | 1680 (T1/2.75) | 210 | 52 | +8 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 9 | D♭4 (61) | 1920 (T1/3) | 210 | 52 | +1 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 10 | G4 (67) | 2160 (T1/3.25) | 210 | 74 | +7 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 11 | B♭4 (70) | 2400 (T1/3.5) | 210 | 52 | +10 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 12 | E4 (64) | 2640 (T1/3.75) | 210 | 52 | +4 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |

### JG-Q-004 · Reihen-Ostinato A in Achteln mit Atempause

- **Periode:** 6720 Ticks (7 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** {C C♯ D E♭ E F F♯ G A♭ A B♭ B} · **Tonvorrat:** chromatisch (Reihe A)
- **Rollen:** AR, TU · **Register:** C3–C6 · **XYZ:** X 0.0–0.5 · Y 0.0–0.5 · Z 0.3–0.8
- **Kombination:** Studien: JG-S-018
- **Evidenz:** E · **Quelle:** Q-MINN · **Hinweis:** 12 Töne + 2 Achtel Pause = 14 Achtel.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 0 (T1/1) | 420 | 70 | +0 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 2 | B4 (71) | 480 (T1/1.5) | 420 | 54 | +11 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 3 | E♭4 (63) | 960 (T1/2) | 420 | 54 | +3 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 4 | D4 (62) | 1440 (T1/2.5) | 420 | 54 | +2 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 5 | G♭4 (66) | 1920 (T1/3) | 420 | 70 | +6 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 6 | F4 (65) | 2400 (T1/3.5) | 420 | 54 | +5 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 7 | A4 (69) | 2880 (T1/4) | 420 | 54 | +9 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 8 | A♭4 (68) | 3360 (T1/4.5) | 420 | 54 | +8 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 9 | D♭4 (61) | 3840 (T2/1) | 420 | 70 | +1 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 10 | G4 (67) | 4320 (T2/1.5) | 420 | 54 | +7 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 11 | B♭4 (70) | 4800 (T2/2) | 420 | 54 | +10 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 12 | E4 (64) | 5280 (T2/2.5) | 420 | 54 | +4 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |

### JG-Q-005 · Reihe B als Dyaden-Ostinato (zweistimmig)

- **Periode:** 5760 Ticks (6 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** {C C♯ D E♭ E F F♯ G A♭ A B♭ B} · **Tonvorrat:** chromatisch (Reihe B)
- **Rollen:** AR, KF · **Register:** C3–C6 · **XYZ:** X 0.0–0.5 · Y 0.0–0.5 · Z 0.3–0.7
- **Kombination:** —
- **Evidenz:** E · **Quelle:** Q-MINN · **Hinweis:** Periode 6 Viertel (1,5 Takte). Dyade = Reihenpaar 1–2, 3–4 usw.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 0 (T1/1) | 920 | 66 | +0 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 2 | G4 (67) | 0 (T1/1) | 920 | 58 | +7 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 3 | D♭4 (61) | 960 (T1/2) | 920 | 66 | +1 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 4 | G♭4 (66) | 960 (T1/2) | 920 | 58 | +6 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 5 | D4 (62) | 1920 (T1/3) | 920 | 66 | +2 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 6 | B4 (71) | 1920 (T1/3) | 920 | 58 | +11 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 7 | E♭4 (63) | 2880 (T1/4) | 920 | 66 | +3 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 8 | B♭4 (70) | 2880 (T1/4) | 920 | 58 | +10 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 9 | F4 (65) | 3840 (T2/1) | 920 | 58 | +5 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 10 | A♭4 (68) | 3840 (T2/1) | 920 | 66 | +8 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 11 | E4 (64) | 4800 (T2/2) | 920 | 58 | +4 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 12 | A4 (69) | 4800 (T2/2) | 920 | 66 | +9 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |

### JG-Q-006 · Oktatonische Skala aufwärts in Sechzehnteln (8 Töne)

- **Periode:** 1920 Ticks (2 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** C|F♯ · **Tonvorrat:** OCT0
- **Rollen:** AR · **Register:** C4–C6 · **XYZ:** X 0.1–0.6 · Y 0.4–1.0 · Z 0.6–1.0
- **Kombination:** Schichtmodelle: JG-P-008; Studien: JG-S-008, JG-S-025
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Periode ein halber Takt; mechanisch.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 0 (T1/1) | 210 | 80 | +0 | A | C|F♯ |
| 2 | C♯4 (61) | 240 (T1/1.25) | 210 | 56 | +1 | A | C|F♯ |
| 3 | D♯4 (63) | 480 (T1/1.5) | 210 | 56 | +3 | V | C|F♯ |
| 4 | E4 (64) | 720 (T1/1.75) | 210 | 56 | +4 | A | C|F♯ |
| 5 | F♯4 (66) | 960 (T1/2) | 210 | 56 | +6 | A | C|F♯ |
| 6 | G4 (67) | 1200 (T1/2.25) | 210 | 56 | +7 | A | C|F♯ |
| 7 | A4 (69) | 1440 (T1/2.5) | 210 | 56 | +9 | V | C|F♯ |
| 8 | A♯4 (70) | 1680 (T1/2.75) | 210 | 56 | +10 | A | C|F♯ |

### JG-Q-007 · Oktatonische Zelle (0 1 3) in 5er-Gruppen

- **Periode:** 1200 Ticks (1.25 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** C7 · **Tonvorrat:** OCT0
- **Rollen:** AR · **Register:** C4–C6 · **XYZ:** X 0.0–0.5 · Y 0.2–0.8 · Z 0.6–1.0
- **Kombination:** Studien: JG-S-025
- **Evidenz:** E · **Quelle:** — · **Hinweis:** C♯ ist oktatonischer Durchgang (T) zwischen C und E♭.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 0 (T1/1) | 210 | 86 | +0 | A | C7 |
| 2 | D♭4 (61) | 240 (T1/1.25) | 210 | 60 | +1 | T | C7 |
| 3 | E♭4 (63) | 480 (T1/1.5) | 210 | 64 | +3 | T | C7 |
| 4 | D♭4 (61) | 720 (T1/1.75) | 210 | 58 | +1 | V | C7 |
| 5 | C4 (60) | 960 (T1/2) | 210 | 54 | +0 | A | C7 |

### JG-Q-008 · Hexatonische Zelle (0 1 4) im 7-Achtel-Zyklus

- **Periode:** 3360 Ticks (3.5 Viertel) · **Anker (Referenz):** D4 · **Referenzkontext:** Dm · **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Rollen:** AR, GS · **Register:** D3–D6 · **XYZ:** X 0.0–0.5 · Y 0.2–0.7 · Z 0.5–0.9
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Zelle C♯–D–F = Tonmenge (0 1 4) ab C♯, geordnet D–C♯–F–C♯–D. C♯ ist hexatonischer Nachbarton (V/T), F Akkordton.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D4 (62) | 0 (T1/1) | 420 | 90 | +0 | A | Dm |
| 2 | D♭4 (61) | 480 (T1/1.5) | 420 | 62 | -1 | T | Dm |
| 3 | F4 (65) | 960 (T1/2) | 900 | 78 | +3 | A | Dm |
| 4 | D♭4 (61) | 1920 (T1/3) | 420 | 66 | -1 | V | Dm |
| 5 | D4 (62) | 2400 (T1/3.5) | 900 | 74 | +0 | A | Dm |

### JG-Q-009 · Akkordton-Ostinato 3+3+2 (R–5–O)

- **Periode:** 3840 Ticks (4 Viertel) · **Anker (Referenz):** C3 · **Referenzkontext:** C · **Tonvorrat:** C-ionisch
- **Rollen:** AR, KB · **Register:** C2–C5 · **XYZ:** X alle · Y 0.4–1.0 · Z 0.4–0.9
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C3 (48) | 0 (T1/1) | 600 | 96 | +0 | A | C |
| 2 | G3 (55) | 1440 (T1/2.5) | 600 | 80 | +7 | A | C |
| 3 | C4 (60) | 2880 (T1/4) | 600 | 88 | +12 | A | C |

### JG-Q-010 · Tick-Tack Halbtonwechsel mit verschobenem Akzent

- **Periode:** 3840 Ticks (4 Viertel) · **Anker (Referenz):** C5 · **Referenzkontext:** C · **Tonvorrat:** C-ionisch
- **Rollen:** AR · **Register:** C4–C6 · **XYZ:** X 0.2–0.7 · Y 0.0–0.6 · Z 0.5–1.0
- **Kombination:** Schichtmodelle: JG-P-014; Studien: JG-S-021
- **Evidenz:** I · **Quelle:** Rezensionen „Tick-Tack“ · **Hinweis:** B ist Unterwechselton (V) zu C.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C5 (72) | 0 (T1/1) | 300 | 50 | +0 | A | C |
| 2 | B4 (71) | 480 (T1/1.5) | 300 | 84 | -1 | V | C |
| 3 | C5 (72) | 960 (T1/2) | 300 | 50 | +0 | A | C |
| 4 | B4 (71) | 1440 (T1/2.5) | 300 | 50 | -1 | V | C |
| 5 | C5 (72) | 1920 (T1/3) | 300 | 84 | +0 | A | C |
| 6 | B4 (71) | 2400 (T1/3.5) | 300 | 50 | -1 | V | C |
| 7 | C5 (72) | 2880 (T1/4) | 300 | 50 | +0 | A | C |
| 8 | B4 (71) | 3360 (T1/4.5) | 300 | 84 | -1 | T | C |

### JG-Q-011 · Flüsterpuls: Tonwiederholung mit Akzentmaske 3+3+3+3+4

- **Periode:** 3840 Ticks (4 Viertel) · **Anker (Referenz):** A4 · **Referenzkontext:** Am · **Tonvorrat:** A-äolisch
- **Rollen:** AR · **Register:** A3–A5 · **XYZ:** X alle · Y 0.0–0.5 · Z 0.4–0.9
- **Kombination:** Schichtmodelle: JG-P-013; Studien: JG-S-020, JG-S-025
- **Evidenz:** I · **Quelle:** Q-HOLLOW (Rezension „flüsternder Synthesizer-Puls“) · **Hinweis:** Klangfarbe extern; MIDI liefert nur Puls und Akzente.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | A4 (69) | 0 (T1/1) | 180 | 70 | +0 | A | Am |
| 2 | A4 (69) | 240 (T1/1.25) | 180 | 34 | +0 | A | Am |
| 3 | A4 (69) | 480 (T1/1.5) | 180 | 34 | +0 | A | Am |
| 4 | A4 (69) | 720 (T1/1.75) | 180 | 70 | +0 | A | Am |
| 5 | A4 (69) | 960 (T1/2) | 180 | 34 | +0 | A | Am |
| 6 | A4 (69) | 1200 (T1/2.25) | 180 | 34 | +0 | A | Am |
| 7 | A4 (69) | 1440 (T1/2.5) | 180 | 70 | +0 | A | Am |
| 8 | A4 (69) | 1680 (T1/2.75) | 180 | 34 | +0 | A | Am |
| 9 | A4 (69) | 1920 (T1/3) | 180 | 34 | +0 | A | Am |
| 10 | A4 (69) | 2160 (T1/3.25) | 180 | 70 | +0 | A | Am |
| 11 | A4 (69) | 2400 (T1/3.5) | 180 | 34 | +0 | A | Am |
| 12 | A4 (69) | 2640 (T1/3.75) | 180 | 34 | +0 | A | Am |
| 13 | A4 (69) | 2880 (T1/4) | 180 | 70 | +0 | A | Am |
| 14 | A4 (69) | 3120 (T1/4.25) | 180 | 34 | +0 | A | Am |
| 15 | A4 (69) | 3360 (T1/4.5) | 180 | 34 | +0 | A | Am |
| 16 | A4 (69) | 3600 (T1/4.75) | 180 | 34 | +0 | A | Am |

### JG-Q-012 · Ausgeschriebenes Echo-Ostinato (Zelle + 2 Kopien)

- **Periode:** 7680 Ticks (8 Viertel) · **Anker (Referenz):** A4 · **Referenzkontext:** Am · **Tonvorrat:** A-äolisch
- **Rollen:** AR, GS, TU · **Register:** A3–A5 · **XYZ:** X alle · Y 0.1–0.7 · Z 0.3–0.8
- **Kombination:** Schichtmodelle: JG-P-001
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN · **Hinweis:** Zweiter Takt bleibt frei (Nachklang).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | A4 (69) | 0 (T1/1) | 300 | 92 | +0 | A | Am |
| 2 | C5 (72) | 320 (T1/1.333) | 300 | 80 | +3 | A | Am |
| 3 | E5 (76) | 640 (T1/1.667) | 940 | 84 | +7 | A | Am |
| 4 | A4 (69) | 1440 (T1/2.5) | 300 | 70 | +0 | A | Am |
| 5 | C5 (72) | 1760 (T1/2.833) | 300 | 60 | +3 | A | Am |
| 6 | E5 (76) | 2080 (T1/3.167) | 940 | 62 | +7 | A | Am |
| 7 | A4 (69) | 3360 (T1/4.5) | 300 | 52 | +0 | A | Am |
| 8 | C5 (72) | 3680 (T1/4.833) | 300 | 44 | +3 | A | Am |
| 9 | E5 (76) | 4000 (T2/1.167) | 940 | 46 | +7 | A | Am |

### JG-Q-013 · Ganzton-Fragment (vier Töne) in Sechsergruppen

- **Periode:** 2880 Ticks (3 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** C+ · **Tonvorrat:** Ganzton {C D E F♯ G♯ A♯}
- **Rollen:** AR · **Register:** C4–C6 · **XYZ:** X 0.4–0.8 · Y 0.0–0.6 · Z 0.4–0.8
- **Kombination:** Studien: JG-S-036
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 0 (T1/1) | 420 | 84 | +0 | A | C+ |
| 2 | D4 (62) | 480 (T1/1.5) | 420 | 60 | +2 | V | C+ |
| 3 | E4 (64) | 960 (T1/2) | 420 | 66 | +4 | A | C+ |
| 4 | G♭4 (66) | 1440 (T1/2.5) | 900 | 72 | +6 | V | C+ |
| 5 | E4 (64) | 2400 (T1/3.5) | 420 | 56 | +4 | A | C+ |

### JG-Q-014 · Vermindertes Triolen-Arpeggio (mechanisch)

- **Periode:** 3840 Ticks (4 Viertel) · **Anker (Referenz):** C4 · **Referenzkontext:** C°7 · **Tonvorrat:** OCT0
- **Rollen:** AR · **Register:** C4–C6 · **XYZ:** X 0.0–0.5 · Y 0.4–1.0 · Z 0.6–1.0
- **Kombination:** Studien: JG-S-025, JG-S-034
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Vierer-Tonfolge gegen Dreier-Unterteilung: Akzent wandert.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 0 (T1/1) | 300 | 82 | +0 | A | C°7 |
| 2 | E♭4 (63) | 320 (T1/1.333) | 300 | 54 | +3 | A | C°7 |
| 3 | G♭4 (66) | 640 (T1/1.667) | 300 | 54 | +6 | A | C°7 |
| 4 | A4 (69) | 960 (T1/2) | 300 | 54 | +9 | A | C°7 |
| 5 | C4 (60) | 1280 (T1/2.333) | 300 | 82 | +0 | A | C°7 |
| 6 | E♭4 (63) | 1600 (T1/2.667) | 300 | 54 | +3 | A | C°7 |
| 7 | G♭4 (66) | 1920 (T1/3) | 300 | 54 | +6 | A | C°7 |
| 8 | A4 (69) | 2240 (T1/3.333) | 300 | 54 | +9 | A | C°7 |
| 9 | C4 (60) | 2560 (T1/3.667) | 300 | 82 | +0 | A | C°7 |
| 10 | E♭4 (63) | 2880 (T1/4) | 300 | 54 | +3 | A | C°7 |
| 11 | G♭4 (66) | 3200 (T1/4.333) | 300 | 54 | +6 | A | C°7 |
| 12 | A4 (69) | 3520 (T1/4.667) | 300 | 54 | +9 | A | C°7 |

### JG-Q-015 · Quartenkette (9-Sechzehntel-Periode)

- **Periode:** 2160 Ticks (2.25 Viertel) · **Anker (Referenz):** D4 · **Referenzkontext:** DQ4 · **Tonvorrat:** D-dorisch
- **Rollen:** AR, TU · **Register:** D3–D6 · **XYZ:** X 0.4–0.9 · Y 0.0–0.7 · Z 0.3–0.7
- **Kombination:** —
- **Evidenz:** H/E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D4 (62) | 0 (T1/1) | 420 | 84 | +0 | A | DQ4 |
| 2 | G4 (67) | 480 (T1/1.5) | 420 | 60 | +5 | A | DQ4 |
| 3 | C5 (72) | 960 (T1/2) | 420 | 64 | +10 | A | DQ4 |
| 4 | F5 (77) | 1440 (T1/2.5) | 660 | 70 | +15 | A | DQ4 |

### JG-Q-016 · Dreier-Akzent im Sechzehntelpuls (3 gegen 4)

- **Periode:** 3840 Ticks (4 Viertel) · **Anker (Referenz):** D4 · **Referenzkontext:** Dm · **Tonvorrat:** D-äolisch
- **Rollen:** AR · **Register:** D3–D6 · **XYZ:** X 0.0–0.6 · Y 0.3–0.9 · Z 0.6–1.0
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D4 (62) | 0 (T1/1) | 200 | 80 | +0 | A | Dm |
| 2 | A4 (69) | 240 (T1/1.25) | 200 | 44 | +7 | A | Dm |
| 3 | F4 (65) | 480 (T1/1.5) | 200 | 44 | +3 | A | Dm |
| 4 | D4 (62) | 720 (T1/1.75) | 200 | 80 | +0 | A | Dm |
| 5 | A4 (69) | 960 (T1/2) | 200 | 44 | +7 | A | Dm |
| 6 | F4 (65) | 1200 (T1/2.25) | 200 | 44 | +3 | A | Dm |
| 7 | D4 (62) | 1440 (T1/2.5) | 200 | 80 | +0 | A | Dm |
| 8 | A4 (69) | 1680 (T1/2.75) | 200 | 44 | +7 | A | Dm |
| 9 | F4 (65) | 1920 (T1/3) | 200 | 44 | +3 | A | Dm |
| 10 | D4 (62) | 2160 (T1/3.25) | 200 | 80 | +0 | A | Dm |
| 11 | A4 (69) | 2400 (T1/3.5) | 200 | 44 | +7 | A | Dm |
| 12 | F4 (65) | 2640 (T1/3.75) | 200 | 44 | +3 | A | Dm |
| 13 | D4 (62) | 2880 (T1/4) | 200 | 80 | +0 | A | Dm |
| 14 | A4 (69) | 3120 (T1/4.25) | 200 | 44 | +7 | A | Dm |
| 15 | F4 (65) | 3360 (T1/4.5) | 200 | 44 | +3 | A | Dm |
| 16 | D4 (62) | 3600 (T1/4.75) | 200 | 80 | +0 | A | Dm |

### JG-Q-017 · Wachsendes Ostinato (4 → 5 → 6 Töne)

- **Periode:** 7200 Ticks (7.5 Viertel) · **Anker (Referenz):** E3 · **Referenzkontext:** Em7 · **Tonvorrat:** E-äolisch
- **Rollen:** AR, KB · **Register:** E2–E5 · **XYZ:** X alle · Y 0.4–1.0 · Z 0.5–1.0
- **Kombination:** —
- **Evidenz:** I (Prinzip) · **Quelle:** Q-ASK

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | E3 (52) | 0 (T1/1) | 420 | 92 | +0 | A | Em7 |
| 2 | G3 (55) | 480 (T1/1.5) | 420 | 64 | +3 | A | Em7 |
| 3 | B3 (59) | 960 (T1/2) | 420 | 70 | +7 | A | Em7 |
| 4 | G3 (55) | 1440 (T1/2.5) | 420 | 60 | +3 | A | Em7 |
| 5 | E3 (52) | 1920 (T1/3) | 420 | 92 | +0 | A | Em7 |
| 6 | G3 (55) | 2400 (T1/3.5) | 420 | 64 | +3 | A | Em7 |
| 7 | B3 (59) | 2880 (T1/4) | 420 | 70 | +7 | A | Em7 |
| 8 | D4 (62) | 3360 (T1/4.5) | 420 | 66 | +10 | A | Em7 |
| 9 | B3 (59) | 3840 (T2/1) | 420 | 60 | +7 | A | Em7 |
| 10 | E3 (52) | 4320 (T2/1.5) | 420 | 92 | +0 | A | Em7 |
| 11 | G3 (55) | 4800 (T2/2) | 420 | 64 | +3 | A | Em7 |
| 12 | B3 (59) | 5280 (T2/2.5) | 420 | 70 | +7 | A | Em7 |
| 13 | D4 (62) | 5760 (T2/3) | 420 | 66 | +10 | A | Em7 |
| 14 | E4 (64) | 6240 (T2/3.5) | 420 | 72 | +12 | A | Em7 |
| 15 | B3 (59) | 6720 (T2/4) | 420 | 58 | +7 | A | Em7 |

### JG-Q-018 · Schrumpfendes Ostinato (6 → 5 → 4 Töne)

- **Periode:** 7200 Ticks (7.5 Viertel) · **Anker (Referenz):** E3 · **Referenzkontext:** Em7 · **Tonvorrat:** E-äolisch
- **Rollen:** AR, KB · **Register:** E2–E5 · **XYZ:** X alle · Y 0.4–1.0 · Z 0.5–1.0
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | E3 (52) | 0 (T1/1) | 420 | 92 | +0 | A | Em7 |
| 2 | G3 (55) | 480 (T1/1.5) | 420 | 64 | +3 | A | Em7 |
| 3 | B3 (59) | 960 (T1/2) | 420 | 70 | +7 | A | Em7 |
| 4 | D4 (62) | 1440 (T1/2.5) | 420 | 66 | +10 | A | Em7 |
| 5 | E4 (64) | 1920 (T1/3) | 420 | 72 | +12 | A | Em7 |
| 6 | B3 (59) | 2400 (T1/3.5) | 420 | 58 | +7 | A | Em7 |
| 7 | E3 (52) | 2880 (T1/4) | 420 | 92 | +0 | A | Em7 |
| 8 | G3 (55) | 3360 (T1/4.5) | 420 | 64 | +3 | A | Em7 |
| 9 | B3 (59) | 3840 (T2/1) | 420 | 70 | +7 | A | Em7 |
| 10 | D4 (62) | 4320 (T2/1.5) | 420 | 66 | +10 | A | Em7 |
| 11 | B3 (59) | 4800 (T2/2) | 420 | 60 | +7 | A | Em7 |
| 12 | E3 (52) | 5280 (T2/2.5) | 420 | 92 | +0 | A | Em7 |
| 13 | G3 (55) | 5760 (T2/3) | 420 | 64 | +3 | A | Em7 |
| 14 | B3 (59) | 6240 (T2/3.5) | 420 | 70 | +7 | A | Em7 |
| 15 | G3 (55) | 6720 (T2/4) | 420 | 60 | +3 | A | Em7 |

### JG-Q-019 · Weites lyrisches Arpeggio (maj9), Periode 6 Achtel

- **Periode:** 2880 Ticks (3 Viertel) · **Anker (Referenz):** C3 · **Referenzkontext:** Cmaj9 · **Tonvorrat:** C-lydisch
- **Rollen:** AR · **Register:** C3–E5 · **XYZ:** X 0.6–1.0 · Y 0.0–0.6 · Z 0.0–0.4
- **Kombination:** Schichtmodelle: JG-P-011; Studien: JG-S-013
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Sechser-Periode im 4/4 = sanfte Hemiole; Töne überlappen (Pedal-artig).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C3 (48) | 0 (T1/1) | 900 | 70 | +0 | A | Cmaj9 |
| 2 | G3 (55) | 480 (T1/1.5) | 900 | 54 | +7 | A | Cmaj9 |
| 3 | D4 (62) | 960 (T1/2) | 900 | 58 | +14 | A | Cmaj9 |
| 4 | E4 (64) | 1440 (T1/2.5) | 900 | 56 | +16 | A | Cmaj9 |
| 5 | B3 (59) | 1920 (T1/3) | 900 | 52 | +11 | A | Cmaj9 |
| 6 | G3 (55) | 2400 (T1/3.5) | 420 | 50 | +7 | A | Cmaj9 |

### JG-Q-020 · Pendel-Arpeggio um den Gemeinsamton (G1)

- **Periode:** 7680 Ticks (8 Viertel) · **Anker (Referenz):** D4 · **Referenzkontext:** Dm, F♯m · **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Rollen:** AR · **Register:** D4–D6 · **XYZ:** X 0.0–0.5 · Y 0.1–0.7 · Z 0.3–0.7
- **Kombination:** —
- **Evidenz:** E · **Quelle:** Q-LEHM-S · **Hinweis:** A (Anker+7) eröffnet jede Hälfte: hörbarer Gemeinsamton.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | A4 (69) | 0 (T1/1) | 420 | 84 | +7 | A | Dm |
| 2 | D4 (62) | 480 (T1/1.5) | 420 | 60 | +0 | A | Dm |
| 3 | F4 (65) | 960 (T1/2) | 420 | 64 | +3 | A | Dm |
| 4 | A4 (69) | 1440 (T1/2.5) | 900 | 70 | +7 | A | Dm |
| 5 | D4 (62) | 2400 (T1/3.5) | 420 | 58 | +0 | A | Dm |
| 6 | F4 (65) | 2880 (T1/4) | 900 | 62 | +3 | A | Dm |
| 7 | A4 (69) | 3840 (T2/1) | 420 | 84 | +7 | A | F♯m |
| 8 | C♯5 (73) | 4320 (T2/1.5) | 420 | 60 | +11 | A | F♯m |
| 9 | F♯4 (66) | 4800 (T2/2) | 420 | 64 | +4 | A | F♯m |
| 10 | A4 (69) | 5280 (T2/2.5) | 900 | 70 | +7 | A | F♯m |
| 11 | C♯5 (73) | 6240 (T2/3.5) | 420 | 58 | +11 | A | F♯m |
| 12 | F♯4 (66) | 6720 (T2/4) | 900 | 62 | +4 | A | F♯m |

### JG-Q-021 · Hybrid-Sequencer-Bassmotiv (9 Sechzehntel)

- **Periode:** 2160 Ticks (2.25 Viertel) · **Anker (Referenz):** E2 · **Referenzkontext:** Em7 · **Tonvorrat:** E-äolisch
- **Rollen:** KB, AR · **Register:** E1–E4 · **XYZ:** X 0.0–0.5 · Y 0.4–1.0 · Z 0.6–1.0
- **Kombination:** —
- **Evidenz:** I/E · **Quelle:** Q-RUNAWAY-R (Rezensionen Runaway) · **Hinweis:** Lange gleichbleibende Sequenzen sind für Goldsmith nicht als Kernverfahren belegt: Ton- und Harmoniewechsel zulassen.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | E2 (40) | 0 (T1/1) | 200 | 100 | +0 | A | Em7 |
| 2 | E2 (40) | 480 (T1/1.5) | 200 | 72 | +0 | A | Em7 |
| 3 | E3 (52) | 720 (T1/1.75) | 200 | 80 | +12 | A | Em7 |
| 4 | B2 (47) | 1200 (T1/2.25) | 200 | 70 | +7 | A | Em7 |
| 5 | D3 (50) | 1680 (T1/2.75) | 200 | 86 | +10 | A | Em7 |

### JG-Q-022 · Superpositions-Arpeggio (Fremdschicht über Basis)

- **Periode:** 3840 Ticks (4 Viertel) · **Anker (Referenz):** E♭4 · **Referenzkontext:** Em7|E♭ · **Tonvorrat:** chromatisch (G8)
- **Rollen:** AR, KF, GS · **Register:** E♭4–E♭6 · **XYZ:** X 0.0–0.4 · Y 0.3–0.9 · Z 0.4–0.9
- **Autorisiert:** E (Fremdschicht); B (Fremdschicht); D (Fremdschicht)
- **Kombination:** Schichtmodelle: JG-P-002; Studien: JG-S-017
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN · **Hinweis:** Anker = Basis-Grundton E♭; gespielt wird Em7 (E G B D) über der E♭-Basis.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | E4 (64) | 0 (T1/1) | 300 | 82 | +1 | A | Em7|E♭ |
| 2 | G4 (67) | 320 (T1/1.333) | 300 | 64 | +4 | A | Em7|E♭ |
| 3 | B4 (71) | 640 (T1/1.667) | 300 | 70 | +8 | A | Em7|E♭ |
| 4 | D5 (74) | 960 (T1/2) | 1920 | 74 | +11 | A | Em7|E♭ |

## 9. Tupfer-Motive JG-TU

TU ist tonal und harmonisch nutzbar. Jede Vorlage ist ein seltenes Ereignis innerhalb ihrer Periode; der Rest der Periode ist Stille. TU darf vollständig und beliebig lange schweigen.

### JG-TU-001 · Isolierter hoher Einzelton

- **Periode:** 15360 Ticks (4 Takte) · **Anker (Referenz):** E6 · **Referenzkontext:** Am · **Tonvorrat:** A-äolisch
- **XYZ:** X alle · Y 0.0–0.4 · Z 0.1–0.6
- **Echo:** kein Echo
- **Kombination:** Schichtmodelle: JG-P-003; Studien: JG-S-001, JG-S-002, JG-S-010, JG-S-018, JG-S-026, JG-S-034
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR · **Hinweis:** Ton = Akkordton (Quinte); Position nicht auf Zählzeit.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | E6 (88) | 1200 (T1/2.25) | 1920 | 58 | +0 | A | Am |

### JG-TU-002 · Fallende Oktave auf unbetonter Zählzeit

- **Periode:** 15360 Ticks (4 Takte) · **Anker (Referenz):** D3 · **Referenzkontext:** Dm · **Tonvorrat:** D-äolisch
- **XYZ:** X 0.0–0.5 · Y 0.0–0.5 · Z 0.2–0.6
- **Kombination:** Studien: JG-S-002, JG-S-016, JG-S-023
- **Evidenz:** N · **Quelle:** Q-FAIR (Leviathan) · **Hinweis:** Rest der Periode bleibt leer.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D4 (62) | 1440 (T1/2.5) | 720 | 70 | +12 | A | Dm |
| 2 | D3 (50) | 1920 (T1/3) | 1440 | 62 | +0 | A | Dm |

### JG-TU-003 · Halbton-Zweitonzelle aufwärts (kurz–lang)

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** E5 · **Referenzkontext:** E · **Tonvorrat:** OCT2
- **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.3–0.8
- **Echo:** Echo: GS eine Oktave tiefer, Verzögerung 1 Takt
- **Kombination:** Studien: JG-S-017
- **Evidenz:** N (Zweitonmotivik allgemein) / E · **Quelle:** Rezensionen Alien · **Hinweis:** F über E-Dur ist oktatonischer Nachbarton (T).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | E5 (76) | 480 (T1/1.5) | 480 | 72 | +0 | A | E |
| 2 | F5 (77) | 960 (T1/2) | 2880 | 64 | +1 | T | E |

### JG-TU-004 · Ganzton-Seufzer abwärts

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** C5 · **Referenzkontext:** Cm · **Tonvorrat:** C-äolisch
- **XYZ:** X 0.1–0.6 · Y 0.0–0.5 · Z 0.0–0.4
- **Kombination:** Studien: JG-S-005, JG-S-011, JG-S-030
- **Evidenz:** N (Seufzerfigur) · **Quelle:** Q-FAIR (First Contact) · **Hinweis:** D ist Vorhalt (V) zu C.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D5 (74) | 0 (T1/1) | 1440 | 66 | +2 | V | Cm |
| 2 | C5 (72) | 1440 (T1/2.5) | 1920 | 56 | +0 | A | Cm |

### JG-TU-005 · Tritonus-Zelle (Sprung)

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** C4 · **Referenzkontext:** C7 · **Tonvorrat:** OCT0
- **XYZ:** X 0.0–0.4 · Y 0.2–0.8 · Z 0.4–0.9
- **Kombination:** Studien: JG-S-025
- **Evidenz:** E · **Quelle:** — · **Hinweis:** F♯ = oktatonischer Ton zu C7 (T).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C4 (60) | 960 (T1/2) | 480 | 76 | +0 | A | C7 |
| 2 | G♭4 (66) | 1440 (T1/2.5) | 1440 | 66 | +6 | T | C7 |

### JG-TU-006 · Ritual-Tonwiederholung 2+3

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** D4 · **Referenzkontext:** Dm · **Tonvorrat:** D-phrygisch
- **XYZ:** X 0.0–0.4 · Y 0.2–0.8 · Z 0.0–0.5
- **Kombination:** Schichtmodelle: JG-P-009; Studien: JG-S-003
- **Evidenz:** N (Zellbau) · **Quelle:** Q-INDR · **Hinweis:** Eine Tonhöhe, Identität = Rhythmus.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D4 (62) | 0 (T1/1) | 400 | 84 | +0 | A | Dm |
| 2 | D4 (62) | 480 (T1/1.5) | 400 | 70 | +0 | A | Dm |
| 3 | D4 (62) | 1440 (T1/2.5) | 400 | 80 | +0 | A | Dm |
| 4 | D4 (62) | 1920 (T1/3) | 400 | 66 | +0 | A | Dm |
| 5 | D4 (62) | 2400 (T1/3.5) | 400 | 66 | +0 | A | Dm |

### JG-TU-007 · Echo-Paar im Triolenabstand

- **Periode:** 3840 Ticks (1 Takte) · **Anker (Referenz):** A5 · **Referenzkontext:** Am · **Tonvorrat:** A-äolisch
- **XYZ:** X alle · Y 0.0–0.6 · Z 0.2–0.7
- **Kombination:** Schichtmodelle: JG-P-007; Studien: JG-S-001, JG-S-017, JG-S-022, JG-S-023, JG-S-028, JG-S-036
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN · **Hinweis:** Ausgeschriebenes Echo, abnehmende Velocity.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | A5 (81) | 0 (T1/1) | 300 | 76 | +0 | A | Am |
| 2 | A5 (81) | 320 (T1/1.333) | 300 | 56 | +0 | A | Am |
| 3 | A5 (81) | 640 (T1/1.667) | 300 | 40 | +0 | A | Am |

### JG-TU-008 · Dreiton-Frage (offen endend)

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** C5 · **Referenzkontext:** Cm · **Tonvorrat:** C-äolisch
- **XYZ:** X 0.1–0.6 · Y 0.0–0.6 · Z 0.3–0.7
- **Kombination:** Studien: JG-S-007
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Endet auf A♭ (T, ♭6) ohne Auflösung.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C5 (72) | 0 (T1/1) | 480 | 70 | +0 | A | Cm |
| 2 | E♭5 (75) | 480 (T1/1.5) | 480 | 64 | +3 | A | Cm |
| 3 | A♭5 (80) | 960 (T1/2) | 2880 | 68 | +8 | T | Cm |

### JG-TU-009 · Dreiton-Antwort (schließend)

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** C5 · **Referenzkontext:** Cm · **Tonvorrat:** C-äolisch
- **XYZ:** X 0.1–0.6 · Y 0.0–0.6 · Z 0.1–0.5
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Antwort auf JG-TU-008: A♭ → G (V) → C (A).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | A♭5 (80) | 0 (T1/1) | 480 | 66 | +8 | V | Cm |
| 2 | G5 (79) | 480 (T1/1.5) | 480 | 60 | +7 | A | Cm |
| 3 | C5 (72) | 960 (T1/2) | 2880 | 62 | +0 | A | Cm |

### JG-TU-010 · Großterz-Echo in Diminution

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** C5 · **Referenzkontext:** C|E · **Tonvorrat:** hexatonisch {B C D♯ E G G♯}
- **XYZ:** X 0.3–0.8 · Y 0.0–0.6 · Z 0.3–0.8
- **Kombination:** Schichtmodelle: JG-P-002; Studien: JG-S-014
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN (Diminution + Großterztransposition) · **Hinweis:** Zweitonzelle C–E♭ → Kopie halbiert und +4 (E–G) → nochmals +4 (A♭–B). Kontext: hexatonisches Feld C|E.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C5 (72) | 0 (T1/1) | 960 | 72 | +0 | A | C|E |
| 2 | E♭5 (75) | 960 (T1/2) | 960 | 66 | +3 | V | C|E |
| 3 | E5 (76) | 1920 (T1/3) | 480 | 58 | +4 | A | C|E |
| 4 | G5 (79) | 2400 (T1/3.5) | 480 | 54 | +7 | A | C|E |
| 5 | A♭5 (80) | 2880 (T1/4) | 480 | 48 | +8 | A | C|E |
| 6 | B5 (83) | 3360 (T1/4.5) | 480 | 44 | +11 | A | C|E |

### JG-TU-011 · Tiefer Quintentupfer

- **Periode:** 15360 Ticks (4 Takte) · **Anker (Referenz):** D2 · **Referenzkontext:** Dm · **Tonvorrat:** D-äolisch
- **XYZ:** X 0.0–0.5 · Y 0.2–0.8 · Z 0.1–0.5
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D2 (38) | 2160 (T1/3.25) | 960 | 74 | +0 | A | Dm |
| 2 | A2 (45) | 2160 (T1/3.25) | 960 | 66 | +7 | A | Dm |

### JG-TU-012 · Additiver Clusterton

- **Periode:** 3840 Ticks (1 Takte) · **Anker (Referenz):** C4 · **Referenzkontext:** {C D} · **Tonvorrat:** chromatisch
- **XYZ:** X 0.0–0.4 · Y 0.0–0.6 · Z 0.4–0.9
- **Autorisiert:** C♯ (Clusterfeld)
- **Kombination:** Schichtmodelle: JG-P-005, JG-P-012, JG-P-017; Studien: JG-S-019
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR · **Hinweis:** Fügt einem liegenden Klang den nächsten Clusterton hinzu (U, autorisiert durch Clusterfeld).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D♭4 (61) | 1280 (T1/2.333) | 2560 | 56 | +1 | T | {C D} |

### JG-TU-013 · Kleinterz-Pendeltupfer

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** C5 · **Referenzkontext:** C°7 · **Tonvorrat:** OCT0
- **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.3–0.8
- **Kombination:** Schichtmodelle: JG-P-013; Studien: JG-S-020
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | C5 (72) | 480 (T1/1.5) | 480 | 68 | +0 | A | C°7 |
| 2 | A4 (69) | 1440 (T1/2.5) | 480 | 60 | -3 | A | C°7 |
| 3 | C5 (72) | 2880 (T1/4) | 480 | 56 | +0 | A | C°7 |

### JG-TU-014 · Hohe Sekundreibung (Dyade)

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** B5 · **Referenzkontext:** Em · **Tonvorrat:** E-phrygisch
- **XYZ:** X 0.0–0.4 · Y 0.0–0.4 · Z 0.3–0.7
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** C über Em = ♭6 (T in E-Phrygisch).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | B5 (83) | 240 (T1/1.25) | 2880 | 52 | +0 | A | Em |
| 2 | C6 (84) | 240 (T1/1.25) | 2880 | 48 | +1 | T | Em |

### JG-TU-015 · Registersprung tief–hoch

- **Periode:** 15360 Ticks (4 Takte) · **Anker (Referenz):** A1 · **Referenzkontext:** Am · **Tonvorrat:** A-äolisch
- **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.3–0.7
- **Kombination:** Studien: JG-S-001, JG-S-018
- **Evidenz:** N (Registerextreme) · **Quelle:** Q-FAIR (Leviathan) · **Hinweis:** Leere Mitte.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | A1 (33) | 960 (T1/2) | 480 | 74 | +0 | A | Am |
| 2 | A4 (69) | 2400 (T1/3.5) | 1920 | 54 | +36 | A | Am |

### JG-TU-016 · Erinnerungsfragment (Kopf eines bekannten Motivs)

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** G4 · **Referenzkontext:** Gm · **Tonvorrat:** G-äolisch
- **XYZ:** X alle · Y 0.0–0.5 · Z 0.1–0.6
- **Kombination:** Studien: JG-S-023
- **Evidenz:** E · **Quelle:** Q-STEIN (Umfärbung) · **Hinweis:** Die Referenz zeigt eine kleine Terz aufwärts. Zur Laufzeit übernimmt das Fragment Intervall und Rhythmus der ersten zwei Töne des aktuell gespeicherten Motivs.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | G4 (67) | 480 (T1/1.5) | 960 | 64 | +0 | A | Gm |
| 2 | B♭4 (70) | 1440 (T1/2.5) | 1920 | 58 | +3 | A | Gm |

### JG-TU-017 · Fallende Glockenquarte

- **Periode:** 15360 Ticks (4 Takte) · **Anker (Referenz):** A4 · **Referenzkontext:** Dm · **Tonvorrat:** D-äolisch
- **XYZ:** X 0.0–0.6 · Y 0.2–0.8 · Z 0.0–0.4
- **Kombination:** Studien: JG-S-010, JG-S-026, JG-S-031
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | A4 (69) | 0 (T1/1) | 1920 | 70 | +0 | A | Dm |
| 2 | E4 (64) | 1920 (T1/3) | 3840 | 60 | -5 | T | Dm |

### JG-TU-018 · Heartstring-Ton ♭6 → 5

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** C5 · **Referenzkontext:** C · **Tonvorrat:** C-Dur mit ♭6
- **XYZ:** X 0.4–0.9 · Y 0.0–0.5 · Z 0.0–0.4
- **Kombination:** Schichtmodelle: JG-P-018; Studien: JG-S-024
- **Evidenz:** N (Schema) · **Quelle:** Q-SCHN · **Hinweis:** A♭ ist V zu G.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | A♭5 (80) | 960 (T1/2) | 1920 | 62 | +8 | V | C |
| 2 | G5 (79) | 2880 (T1/4) | 2880 | 56 | +7 | A | C |

### JG-TU-019 · Ritual-Zelle verdichtet (fünf Sechzehntel)

- **Periode:** 3840 Ticks (1 Takte) · **Anker (Referenz):** D4 · **Referenzkontext:** Dm · **Tonvorrat:** D-phrygisch
- **XYZ:** X 0.0–0.4 · Y 0.4–1.0 · Z 0.4–0.8
- **Kombination:** Studien: JG-S-004
- **Evidenz:** N (Kompression) / E · **Quelle:** Q-INDR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | D4 (62) | 0 (T1/1) | 200 | 80 | +0 | A | Dm |
| 2 | D4 (62) | 240 (T1/1.25) | 200 | 76 | +0 | A | Dm |
| 3 | D4 (62) | 480 (T1/1.5) | 200 | 72 | +0 | A | Dm |
| 4 | D4 (62) | 720 (T1/1.75) | 200 | 68 | +0 | A | Dm |
| 5 | D4 (62) | 960 (T1/2) | 200 | 64 | +0 | A | Dm |

### JG-TU-020 · Spiegel der Halbtonzelle (abwärts)

- **Periode:** 7680 Ticks (2 Takte) · **Anker (Referenz):** F5 · **Referenzkontext:** B♭m · **Tonvorrat:** B♭-äolisch
- **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.3–0.8
- **Autorisiert:** E (Umkehrung, unaufgelöst)
- **Kombination:** Studien: JG-S-023
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Umkehrung von JG-TU-003. E liegt außerhalb B♭-Äolisch und ist als unaufgelöster Ton (U) autorisiert.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | F5 (77) | 480 (T1/1.5) | 480 | 72 | +0 | A | B♭m |
| 2 | E5 (76) | 960 (T1/2) | 2880 | 64 | -1 | U | B♭m |

### JG-TU-021 · Unaufgelöster Einzelton gegen Liegeton

- **Periode:** 15360 Ticks (4 Takte) · **Anker (Referenz):** D5 · **Referenzkontext:** Dm · **Tonvorrat:** D-äolisch
- **XYZ:** X 0.0–0.4 · Y 0.0–0.4 · Z 0.4–0.8
- **Autorisiert:** E♭ (unaufgelöst gegen Liegeton D)
- **Kombination:** Schichtmodelle: JG-P-006, JG-P-015; Studien: JG-S-006, JG-S-023
- **Evidenz:** E · **Quelle:** Q-FAIR · **Hinweis:** E♭ gegen Dm: bewusst unaufgelöst (U), nur zulässig, wenn ein Liegeton D oder ein G5-Kontext besteht.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | E♭5 (75) | 5040 (T2/2.25) | 2880 | 50 | +1 | U | Dm |

### JG-TU-022 · Oktav-Unisono in Registerextremen

- **Periode:** 15360 Ticks (4 Takte) · **Anker (Referenz):** F♯1 · **Referenzkontext:** Bm · **Tonvorrat:** B-äolisch
- **XYZ:** X 0.0–0.5 · Y 0.2–0.7 · Z 0.2–0.6
- **Kombination:** Studien: JG-S-001
- **Evidenz:** E · **Quelle:** Q-FAIR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Intervall zum Anker | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|---|
| 1 | G♭1 (30) | 1440 (T1/2.5) | 1920 | 66 | +0 | A | Bm |
| 2 | G♭4 (66) | 1440 (T1/2.5) | 1920 | 56 | +36 | A | Bm |

## 10. Gegenstimmen und Hauptmelodien JG-M

Jeder Ton mit Einsatz, Dauer, Velocity, Tonabsicht und gültigem Klang. Alle Linien sind in Referenzlage notiert und transponierbar; der Referenzkontext gibt die Harmonie an, gegen die die Tonabsichten geprüft wurden.

### JG-M-001 · Melancholischer Bogen über Ganzton-Mollpendel (HM)

- **Funktion:** Lange, gesangliche Linie mit expressivem Septimsprung; endet offen auf der None.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** F4–F5 · **Rollen:** HM
- **Referenzkontext:** Fm (0–7680) → E♭m (7680–15360) → Fm (15360–23040) → E♭m (23040–30720) · **Tonvorrat:** B♭-äolisch
- **Passende Harmonievorlage:** JG-H-041
- **XYZ:** X 0.1–0.5 · Y 0.1–0.6 · Z 0.0–0.4
- **Kombination:** Studien: JG-S-012
- **Evidenz:** E · **Quelle:** Q-FAIR (G9) · **Hinweis:** Harmonie: JG-H-040 oder JG-H-041.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | C5 (72) | 0 (T1/1) | 2880 | 66 | A | Fm |
| 2 | B♭4 (70) | 2880 (T1/4) | 960 | 58 | V | Fm |
| 3 | A♭4 (68) | 3840 (T2/1) | 1440 | 62 | A | Fm |
| 4 | G♭4 (66) | 5280 (T2/2.5) | 480 | 54 | V | Fm |
| 5 | F4 (65) | 5760 (T2/3) | 1920 | 58 | A | Fm |
| 6 | E♭5 (75) | 7680 (T3/1) | 2400 | 70 | A | E♭m |
| 7 | D♭5 (73) | 10080 (T3/3.5) | 480 | 60 | T | E♭m |
| 8 | B♭4 (70) | 10560 (T3/4) | 960 | 60 | A | E♭m |
| 9 | G♭4 (66) | 11520 (T4/1) | 2880 | 56 | A | E♭m |
| 10 | A♭4 (68) | 15360 (T5/1) | 960 | 60 | A | Fm |
| 11 | C5 (72) | 16320 (T5/2) | 960 | 64 | A | Fm |
| 12 | F5 (77) | 17280 (T5/3) | 1920 | 72 | A | Fm |
| 13 | E♭5 (75) | 19200 (T6/1) | 1440 | 66 | T | Fm |
| 14 | D♭5 (73) | 20640 (T6/2.5) | 480 | 58 | V | Fm |
| 15 | C5 (72) | 21120 (T6/3) | 1920 | 62 | A | Fm |
| 16 | B♭4 (70) | 23040 (T7/1) | 1920 | 60 | A | E♭m |
| 17 | G♭4 (66) | 24960 (T7/3) | 960 | 56 | A | E♭m |
| 18 | A♭4 (68) | 25920 (T7/4) | 960 | 58 | T | E♭m |
| 19 | F4 (65) | 26880 (T8/1) | 3840 | 54 | T | E♭m |

### JG-M-002 · Schlichtes Wiegenlied (konsonant) (HM)

- **Funktion:** Stufenweise, kinderliedhafte Linie; bedrohlich erst durch Kombination mit Fremdschichten (JG-P-006).
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** F4–F5 · **Rollen:** HM
- **Referenzkontext:** F (0–3840) → Dm (3840–7680) → Gm7 (7680–11520) → C7sus4 (11520–15360) → F (15360–19200) → Dm (19200–23040) → Gm7 (23040–26880) → C7sus4 (26880–30720) · **Tonvorrat:** F-ionisch
- **Passende Harmonievorlage:** JG-H-059
- **XYZ:** X 0.6–1.0 · Y 0.0–0.4 · Z 0.0–0.3
- **Kombination:** Schichtmodelle: JG-P-006; Studien: JG-S-005, JG-S-006
- **Evidenz:** I · **Quelle:** Rezensionen Poltergeist

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A4 (69) | 0 (T1/1) | 960 | 58 | A | F |
| 2 | C5 (72) | 960 (T1/2) | 960 | 58 | A | F |
| 3 | A4 (69) | 1920 (T1/3) | 960 | 58 | A | F |
| 4 | F4 (65) | 2880 (T1/4) | 960 | 58 | A | F |
| 5 | D5 (74) | 3840 (T2/1) | 1440 | 58 | A | Dm |
| 6 | C5 (72) | 5280 (T2/2.5) | 480 | 58 | T | Dm |
| 7 | A4 (69) | 5760 (T2/3) | 1920 | 58 | A | Dm |
| 8 | B♭4 (70) | 7680 (T3/1) | 960 | 58 | A | Gm7 |
| 9 | A4 (69) | 8640 (T3/2) | 960 | 58 | V | Gm7 |
| 10 | G4 (67) | 9600 (T3/3) | 960 | 58 | A | Gm7 |
| 11 | F4 (65) | 10560 (T3/4) | 960 | 58 | A | Gm7 |
| 12 | G4 (67) | 11520 (T4/1) | 2880 | 58 | A | C7sus4 |
| 13 | A4 (69) | 15360 (T5/1) | 960 | 58 | A | F |
| 14 | C5 (72) | 16320 (T5/2) | 960 | 58 | A | F |
| 15 | F5 (77) | 17280 (T5/3) | 1920 | 58 | A | F |
| 16 | E5 (76) | 19200 (T6/1) | 960 | 58 | V | Dm |
| 17 | D5 (74) | 20160 (T6/2) | 960 | 58 | A | Dm |
| 18 | C5 (72) | 21120 (T6/3) | 1920 | 58 | V | Dm |
| 19 | B♭4 (70) | 23040 (T7/1) | 1440 | 58 | A | Gm7 |
| 20 | A4 (69) | 24480 (T7/2.5) | 480 | 58 | V | Gm7 |
| 21 | G4 (67) | 24960 (T7/3) | 1920 | 58 | A | Gm7 |
| 22 | F4 (65) | 26880 (T8/1) | 3840 | 58 | A | C7sus4 |

### JG-M-003 · Fragende Linie, endet auf der lydischen Quarte (HM)

- **Funktion:** Kurze Phrase, die auf F♯ (♯4 über C) stehen bleibt: Frage ohne Antwort.
- **Gesamtdauer:** 15360 Ticks (4 Takte) · **Register:** E4–D5 · **Rollen:** HM, GS
- **Referenzkontext:** C (0–7680) → D/C (7680–15360) · **Tonvorrat:** C-lydisch
- **Passende Harmonievorlage:** JG-H-025
- **XYZ:** X 0.6–1.0 · Y 0.0–0.5 · Z 0.2–0.5
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | G4 (67) | 0 (T1/1) | 1920 | 60 | A | C |
| 2 | E4 (64) | 1920 (T1/3) | 960 | 60 | A | C |
| 3 | G4 (67) | 2880 (T1/4) | 960 | 60 | A | C |
| 4 | C5 (72) | 3840 (T2/1) | 2880 | 60 | A | C |
| 5 | D5 (74) | 7680 (T3/1) | 960 | 60 | A | D/C |
| 6 | C5 (72) | 8640 (T3/2) | 960 | 60 | A | D/C |
| 7 | A4 (69) | 9600 (T3/3) | 1920 | 60 | A | D/C |
| 8 | G♭4 (66) | 11520 (T4/1) | 3840 | 60 | A | D/C |

### JG-M-004 · Seufzerpaar (Halbton und Ganzton) (GS)

- **Funktion:** Zwei Vorhaltsseufzer mit Pausen; unter Dialog nahezu unauffällig.
- **Gesamtdauer:** 7680 Ticks (2 Takte) · **Register:** C5–F5 · **Rollen:** GS, TU
- **Referenzkontext:** Am (0–7680) · **Tonvorrat:** A-äolisch
- **XYZ:** X 0.1–0.6 · Y 0.0–0.5 · Z 0.1–0.5
- **Kombination:** Schichtmodelle: JG-P-004, JG-P-010; Studien: JG-S-007, JG-S-024, JG-S-026
- **Evidenz:** N (Seufzerfigur) · **Quelle:** Q-FAIR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | F5 (77) | 960 (T1/2) | 960 | 60 | V | Am |
| 2 | E5 (76) | 1920 (T1/3) | 1920 | 52 | A | Am |
| 3 | D5 (74) | 4800 (T2/2) | 960 | 58 | V | Am |
| 4 | C5 (72) | 5760 (T2/3) | 1920 | 50 | A | Am |

### JG-M-005 · Gegenstimme zum Moll-Linienklischee (GS)

- **Funktion:** Steigende Gegenbewegung zur fallenden chromatischen Innenstimme von JG-H-054.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** B4–G5 · **Rollen:** GS
- **Referenzkontext:** Am (0–7680) → Am(maj7) (7680–15360) → Am7 (15360–23040) → Am6 (23040–30720) · **Tonvorrat:** A-melodisch Moll
- **Lokale Tonvorräte:** A-melodisch Moll (0–15360); A-äolisch (15360–23040); A-dorisch (23040–30720)
- **Passende Harmonievorlage:** JG-H-054
- **XYZ:** X 0.2–0.6 · Y 0.0–0.5 · Z 0.0–0.4
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | E5 (76) | 0 (T1/1) | 3840 | 60 | A | Am |
| 2 | D5 (74) | 3840 (T2/1) | 1920 | 60 | V | Am |
| 3 | C5 (72) | 5760 (T2/3) | 1920 | 60 | A | Am |
| 4 | B4 (71) | 7680 (T3/1) | 3840 | 60 | V | Am(maj7) |
| 5 | C5 (72) | 11520 (T4/1) | 1920 | 60 | A | Am(maj7) |
| 6 | E5 (76) | 13440 (T4/3) | 1920 | 60 | A | Am(maj7) |
| 7 | G5 (79) | 15360 (T5/1) | 3840 | 60 | A | Am7 |
| 8 | F5 (77) | 19200 (T6/1) | 1920 | 60 | V | Am7 |
| 9 | E5 (76) | 21120 (T6/3) | 1920 | 60 | A | Am7 |
| 10 | G♭5 (78) | 23040 (T7/1) | 3840 | 60 | A | Am6 |
| 11 | E5 (76) | 26880 (T8/1) | 1920 | 60 | A | Am6 |
| 12 | C5 (72) | 28800 (T8/3) | 1920 | 60 | A | Am6 |

### JG-M-006 · Keimzelle mit additiver Enthüllung (HM)

- **Funktion:** Halbtonzelle G–A♭ wird schrittweise erweitert (2 → 3 → 4 → 5 Töne): additive Motiventhüllung.
- **Gesamtdauer:** 23040 Ticks (6 Takte) · **Register:** G4–E♭5 · **Rollen:** HM, TU
- **Referenzkontext:** Cm (0–15360) → G (15360–23040) · **Tonvorrat:** C-harmonisch Moll
- **XYZ:** X 0.0–0.5 · Y 0.2–0.8 · Z 0.3–0.8
- **Kombination:** Schichtmodelle: JG-P-007; Studien: JG-S-022
- **Evidenz:** N (Prinzip) · **Quelle:** Q-STEIN (additive Enthüllung)

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | G4 (67) | 960 (T1/2) | 960 | 66 | A | Cm |
| 2 | A♭4 (68) | 1920 (T1/3) | 1920 | 62 | V | Cm |
| 3 | G4 (67) | 8640 (T3/2) | 480 | 66 | A | Cm |
| 4 | A♭4 (68) | 9120 (T3/2.5) | 480 | 62 | T | Cm |
| 5 | C5 (72) | 9600 (T3/3) | 1920 | 68 | A | Cm |
| 6 | G4 (67) | 12480 (T4/2) | 480 | 66 | A | Cm |
| 7 | A♭4 (68) | 12960 (T4/2.5) | 480 | 62 | T | Cm |
| 8 | C5 (72) | 13440 (T4/3) | 960 | 68 | A | Cm |
| 9 | B4 (71) | 14400 (T4/4) | 960 | 60 | T | Cm |
| 10 | G4 (67) | 16320 (T5/2) | 480 | 66 | A | G |
| 11 | A♭4 (68) | 16800 (T5/2.5) | 480 | 62 | T | G |
| 12 | C5 (72) | 17280 (T5/3) | 480 | 68 | T | G |
| 13 | E♭5 (75) | 17760 (T5/3.5) | 1440 | 72 | V | G |
| 14 | D5 (74) | 19200 (T6/1) | 2880 | 64 | A | G |

### JG-M-007 · Echo-Empfänger: Oktavkopie mit Verzögerung (GS)

- **Funktion:** Ausgeschriebenes Echo des dritten Abschnitts von JG-M-006, eine Oktave tiefer, um drei Achtel verzögert, leiser.
- **Gesamtdauer:** 15360 Ticks (4 Takte) · **Register:** G3–C4 · **Rollen:** GS
- **Referenzkontext:** Cm (0–15360) · **Tonvorrat:** C-harmonisch Moll
- **XYZ:** X 0.0–0.5 · Y 0.2–0.8 · Z 0.3–0.8
- **Kombination:** Schichtmodelle: JG-P-007
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | G3 (55) | 10080 (T3/3.5) | 480 | 50 | A | Cm |
| 2 | A♭3 (56) | 10560 (T3/4) | 480 | 46 | T | Cm |
| 3 | C4 (60) | 11040 (T3/4.5) | 1920 | 48 | A | Cm |

### JG-M-008 · Weite Science-Fiction-Linie über Großterzkreis (HM)

- **Funktion:** Große Intervalle, nur Akkordtöne und maj7: Erhabenheit ohne Fanfare.
- **Gesamtdauer:** 23040 Ticks (6 Takte) · **Register:** F♯4–G♭5 · **Rollen:** HM
- **Referenzkontext:** D (0–7680) → B♭ (7680–15360) → G♭ (15360–23040) · **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Passende Harmonievorlage:** JG-H-024
- **XYZ:** X 0.6–1.0 · Y 0.3–1.0 · Z 0.1–0.5
- **Kombination:** Schichtmodelle: JG-P-011; Studien: JG-S-013
- **Evidenz:** E · **Quelle:** Q-MURPHY-S

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | G♭4 (66) | 0 (T1/1) | 1920 | 62 | A | D |
| 2 | A4 (69) | 1920 (T1/3) | 1920 | 66 | A | D |
| 3 | D5 (74) | 3840 (T2/1) | 3840 | 72 | A | D |
| 4 | F5 (77) | 7680 (T3/1) | 2880 | 74 | A | B♭ |
| 5 | D5 (74) | 10560 (T3/4) | 960 | 64 | A | B♭ |
| 6 | B♭4 (70) | 11520 (T4/1) | 3840 | 66 | A | B♭ |
| 7 | D♭5 (73) | 15360 (T5/1) | 1920 | 68 | A | G♭ |
| 8 | G♭5 (78) | 17280 (T5/3) | 1920 | 74 | A | G♭ |
| 9 | F5 (77) | 19200 (T6/1) | 960 | 64 | T | G♭ |
| 10 | D♭5 (73) | 20160 (T6/2) | 2880 | 62 | A | G♭ |

### JG-M-009 · Monodische Ritual-Linie über Bordun (HM)

- **Funktion:** Tonwiederholung, Quartsprung, phrygischer Abstieg: einstimmig, ohne Chor, ohne Text.
- **Gesamtdauer:** 23040 Ticks (6 Takte) · **Register:** D4–B♭4 · **Rollen:** HM
- **Referenzkontext:** D5 (0–23040) · **Tonvorrat:** D-phrygisch
- **Passende Harmonievorlage:** JG-H-067
- **XYZ:** X 0.0–0.3 · Y 0.3–0.9 · Z 0.0–0.4
- **Kombination:** Schichtmodelle: JG-P-009; Studien: JG-S-003
- **Evidenz:** N (Ritualtempo, Monodie) / E · **Quelle:** Q-INDR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | D4 (62) | 0 (T1/1) | 960 | 80 | A | D5 |
| 2 | D4 (62) | 960 (T1/2) | 960 | 70 | A | D5 |
| 3 | D4 (62) | 1920 (T1/3) | 480 | 76 | A | D5 |
| 4 | D4 (62) | 2400 (T1/3.5) | 480 | 66 | A | D5 |
| 5 | D4 (62) | 2880 (T1/4) | 960 | 70 | A | D5 |
| 6 | G4 (67) | 3840 (T2/1) | 1920 | 84 | T | D5 |
| 7 | F4 (65) | 5760 (T2/3) | 960 | 72 | T | D5 |
| 8 | E♭4 (63) | 6720 (T2/4) | 960 | 70 | V | D5 |
| 9 | D4 (62) | 7680 (T3/1) | 2880 | 74 | A | D5 |
| 10 | A4 (69) | 11520 (T4/1) | 960 | 82 | A | D5 |
| 11 | A4 (69) | 12480 (T4/2) | 960 | 72 | A | D5 |
| 12 | B♭4 (70) | 13440 (T4/3) | 960 | 78 | V | D5 |
| 13 | A4 (69) | 14400 (T4/4) | 960 | 70 | A | D5 |
| 14 | G4 (67) | 15360 (T5/1) | 1920 | 76 | T | D5 |
| 15 | F4 (65) | 17280 (T5/3) | 1920 | 70 | T | D5 |
| 16 | E♭4 (63) | 19200 (T6/1) | 960 | 68 | V | D5 |
| 17 | D4 (62) | 20160 (T6/2) | 2880 | 72 | A | D5 |

### JG-M-010 · Liegeton mit seltener Halbtonhebung (Gegenstimme) (GS)

- **Funktion:** GS als liegende Oberstimme: E5 → F5 → F♯5, je vier Takte. F♯ ist als Liegeton-Hebung autorisiert.
- **Gesamtdauer:** 46080 Ticks (12 Takte) · **Register:** E5–F♯5 · **Rollen:** GS
- **Referenzkontext:** Am (0–46080) · **Tonvorrat:** A-äolisch
- **Autorisiert:** F♯ (Liegeton-Hebung)
- **XYZ:** X 0.0–0.4 · Y 0.0–0.4 · Z 0.2–0.6
- **Kombination:** Schichtmodelle: JG-P-003
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | E5 (76) | 0 (T1/1) | 15360 | 52 | A | Am |
| 2 | F5 (77) | 15360 (T5/1) | 15360 | 54 | T | Am |
| 3 | G♭5 (78) | 30720 (T9/1) | 15360 | 56 | F | Am |

### JG-M-011 · Heartstring-Melodie (HM)

- **Funktion:** Dur-Linie, deren Mittelteil über der ♭6-Färbung ins Bittersüße kippt.
- **Gesamtdauer:** 23040 Ticks (6 Takte) · **Register:** F4–E5 · **Rollen:** HM
- **Referenzkontext:** C (0–7680) → Fm6/C (7680–15360) → C (15360–23040) · **Tonvorrat:** C-Dur mit ♭6
- **Passende Harmonievorlage:** JG-H-051
- **XYZ:** X 0.5–0.9 · Y 0.0–0.5 · Z 0.0–0.3
- **Kombination:** Studien: JG-S-024
- **Evidenz:** N (Schema) / E · **Quelle:** Q-SCHN

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | G4 (67) | 0 (T1/1) | 1440 | 62 | A | C |
| 2 | C5 (72) | 1440 (T1/2.5) | 480 | 62 | A | C |
| 3 | E5 (76) | 1920 (T1/3) | 1920 | 62 | A | C |
| 4 | D5 (74) | 3840 (T2/1) | 960 | 62 | V | C |
| 5 | C5 (72) | 4800 (T2/2) | 2880 | 62 | A | C |
| 6 | A♭4 (68) | 7680 (T3/1) | 1920 | 62 | A | Fm6/C |
| 7 | G4 (67) | 9600 (T3/3) | 960 | 62 | V | Fm6/C |
| 8 | F4 (65) | 10560 (T3/4) | 960 | 62 | A | Fm6/C |
| 9 | D5 (74) | 11520 (T4/1) | 3840 | 62 | A | Fm6/C |
| 10 | E5 (76) | 15360 (T5/1) | 1920 | 62 | A | C |
| 11 | D5 (74) | 17280 (T5/3) | 960 | 62 | V | C |
| 12 | C5 (72) | 18240 (T5/4) | 4800 | 62 | A | C |

### JG-M-012 · Jazzig-melancholische Linie (ohne Swing) (HM)

- **Funktion:** Gerade Achtel, erweiterte Akkordtöne als Zieltöne (♯11, None), nostalgische Ruhe.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** E4–F5 · **Rollen:** HM
- **Referenzkontext:** Dm9 (0–7680) → B♭maj7♯11 (7680–15360) → Dm9 (15360–23040) → B♭maj7♯11 (23040–30720) · **Tonvorrat:** D-äolisch
- **Passende Harmonievorlage:** JG-H-055
- **XYZ:** X 0.4–0.7 · Y 0.0–0.5 · Z 0.0–0.3
- **Kombination:** Studien: JG-S-021
- **Evidenz:** I/E · **Quelle:** Q-RH

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A4 (69) | 480 (T1/1.5) | 1440 | 60 | A | Dm9 |
| 2 | C5 (72) | 1920 (T1/3) | 960 | 60 | A | Dm9 |
| 3 | E5 (76) | 2880 (T1/4) | 960 | 60 | A | Dm9 |
| 4 | D5 (74) | 3840 (T2/1) | 1440 | 60 | A | Dm9 |
| 5 | C5 (72) | 5280 (T2/2.5) | 480 | 60 | A | Dm9 |
| 6 | A4 (69) | 5760 (T2/3) | 1920 | 60 | A | Dm9 |
| 7 | E5 (76) | 7680 (T3/1) | 2880 | 60 | A | B♭maj7♯11 |
| 8 | F5 (77) | 10560 (T3/4) | 960 | 60 | A | B♭maj7♯11 |
| 9 | D5 (74) | 11520 (T4/1) | 3840 | 60 | A | B♭maj7♯11 |
| 10 | F5 (77) | 15360 (T5/1) | 960 | 60 | A | Dm9 |
| 11 | E5 (76) | 16320 (T5/2) | 960 | 60 | A | Dm9 |
| 12 | C5 (72) | 17280 (T5/3) | 1920 | 60 | A | Dm9 |
| 13 | A4 (69) | 19200 (T6/1) | 3840 | 60 | A | Dm9 |
| 14 | B♭4 (70) | 23040 (T7/1) | 1920 | 60 | A | B♭maj7♯11 |
| 15 | A4 (69) | 24960 (T7/3) | 960 | 60 | A | B♭maj7♯11 |
| 16 | G4 (67) | 25920 (T7/4) | 960 | 60 | T | B♭maj7♯11 |
| 17 | E4 (64) | 26880 (T8/1) | 3840 | 60 | A | B♭maj7♯11 |

### JG-M-013 · Kontrapunkt in Gegenbewegung zu JG-M-012 (GS)

- **Funktion:** Langsamer, tieferer Gegenpart; bewegt sich, wenn die Hauptstimme liegt.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** A3–F4 · **Rollen:** GS
- **Referenzkontext:** Dm9 (0–7680) → B♭maj7♯11 (7680–15360) → Dm9 (15360–23040) → B♭maj7♯11 (23040–30720) · **Tonvorrat:** D-äolisch
- **Passende Harmonievorlage:** JG-H-055
- **XYZ:** X 0.4–0.7 · Y 0.0–0.5 · Z 0.0–0.3
- **Kombination:** Schichtmodelle: JG-P-014; Studien: JG-S-021
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | F4 (65) | 0 (T1/1) | 5760 | 52 | A | Dm9 |
| 2 | E4 (64) | 5760 (T2/3) | 1920 | 48 | A | Dm9 |
| 3 | D4 (62) | 7680 (T3/1) | 3840 | 50 | A | B♭maj7♯11 |
| 4 | C4 (60) | 11520 (T4/1) | 3840 | 48 | T | B♭maj7♯11 |
| 5 | A3 (57) | 15360 (T5/1) | 3840 | 50 | A | Dm9 |
| 6 | C4 (60) | 19200 (T6/1) | 3840 | 48 | A | Dm9 |
| 7 | D4 (62) | 23040 (T7/1) | 3840 | 50 | A | B♭maj7♯11 |
| 8 | E4 (64) | 26880 (T8/1) | 3840 | 48 | A | B♭maj7♯11 |

### JG-M-014 · Wiegenlied-Fragment mit autorisiertem Fremdton (HM)

- **Funktion:** Konsonante Phrase, deren Höhepunkt der liegende Fremdton F♯ ist: Schönheit und Bedrohung in einer Linie.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** F4–G5 · **Rollen:** HM
- **Referenzkontext:** F (0–7680) → B♭/F (7680–15360) → C/F (15360–23040) → F (23040–30720) · **Tonvorrat:** F-ionisch
- **Autorisiert:** F♯ (Fremdton-Liegeton (JG-H-039))
- **Passende Harmonievorlage:** JG-H-039
- **XYZ:** X 0.4–0.8 · Y 0.0–0.4 · Z 0.2–0.6
- **Kombination:** Studien: JG-S-006
- **Evidenz:** E · **Quelle:** Q-FAIR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | C5 (72) | 0 (T1/1) | 1920 | 60 | A | F |
| 2 | A4 (69) | 1920 (T1/3) | 1920 | 60 | A | F |
| 3 | F4 (65) | 3840 (T2/1) | 1920 | 60 | A | F |
| 4 | G4 (67) | 5760 (T2/3) | 960 | 60 | V | F |
| 5 | A4 (69) | 6720 (T2/4) | 960 | 60 | A | F |
| 6 | B♭4 (70) | 7680 (T3/1) | 1920 | 60 | A | B♭/F |
| 7 | D5 (74) | 9600 (T3/3) | 1920 | 60 | A | B♭/F |
| 8 | G♭5 (78) | 11520 (T4/1) | 2880 | 58 | F | B♭/F |
| 9 | E5 (76) | 15360 (T5/1) | 1920 | 60 | A | C/F |
| 10 | G5 (79) | 17280 (T5/3) | 1920 | 60 | A | C/F |
| 11 | G♭5 (78) | 19200 (T6/1) | 3840 | 56 | F | C/F |
| 12 | F5 (77) | 23040 (T7/1) | 1920 | 60 | A | F |
| 13 | C5 (72) | 24960 (T7/3) | 1920 | 60 | A | F |
| 14 | A4 (69) | 26880 (T8/1) | 3840 | 60 | A | F |

### JG-M-015 · Pendelmelodie um den Gemeinsamton A (HM)

- **Funktion:** Die Linie kehrt immer wieder zu A zurück, während die Harmonie zwischen Dm und F♯m pendelt.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** F4–D5 · **Rollen:** HM, GS
- **Referenzkontext:** Dm (0–7680) → F♯m (7680–15360) → Dm (15360–23040) → F♯m (23040–30720) · **Tonvorrat:** hexatonisch {C♯ D F F♯ A A♯}
- **Passende Harmonievorlage:** JG-H-001
- **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.1–0.5
- **Kombination:** Studien: JG-S-023
- **Evidenz:** E · **Quelle:** Q-LEHM-S

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A4 (69) | 0 (T1/1) | 1920 | 60 | A | Dm |
| 2 | B♭4 (70) | 1920 (T1/3) | 960 | 60 | V | Dm |
| 3 | A4 (69) | 2880 (T1/4) | 960 | 60 | A | Dm |
| 4 | F4 (65) | 3840 (T2/1) | 3840 | 60 | A | Dm |
| 5 | A4 (69) | 7680 (T3/1) | 1920 | 60 | A | F♯m |
| 6 | C♯5 (73) | 9600 (T3/3) | 1920 | 60 | A | F♯m |
| 7 | A4 (69) | 11520 (T4/1) | 1920 | 60 | A | F♯m |
| 8 | F♯4 (66) | 13440 (T4/3) | 1920 | 60 | A | F♯m |
| 9 | A4 (69) | 15360 (T5/1) | 960 | 60 | A | Dm |
| 10 | D5 (74) | 16320 (T5/2) | 2880 | 60 | A | Dm |
| 11 | D♭5 (73) | 19200 (T6/1) | 1920 | 60 | T | Dm |
| 12 | A4 (69) | 21120 (T6/3) | 1920 | 60 | A | Dm |
| 13 | A4 (69) | 23040 (T7/1) | 5760 | 60 | A | F♯m |
| 14 | F♯4 (66) | 28800 (T8/3) | 1920 | 60 | A | F♯m |

### JG-M-016 · Antwort in Diminution mit Großterz-Transposition (GS)

- **Funktion:** Zelle C–D–E♭ in Vierteln; Antwort halbiert und eine große Terz höher (E–F♯–G), dann nochmals (G♯–A♯–B), leiser werdend.
- **Gesamtdauer:** 11520 Ticks (3 Takte) · **Register:** C5–B5 · **Rollen:** GS, TU
- **Referenzkontext:** Cm (0–3840) → Em (3840–7680) → G♯m (7680–11520) · **Tonvorrat:** chromatisch (G8, Echo-Transposition)
- **XYZ:** X 0.0–0.5 · Y 0.1–0.7 · Z 0.4–0.9
- **Kombination:** Schichtmodelle: JG-P-007
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN (Hospital-Cue) · **Hinweis:** Harmoniebegleitung: hexatonische Mollfolge Cm–Em–G♯m (Großterzzyklus).

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | C5 (72) | 0 (T1/1) | 960 | 72 | A | Cm |
| 2 | D5 (74) | 960 (T1/2) | 960 | 68 | V | Cm |
| 3 | E♭5 (75) | 1920 (T1/3) | 1920 | 70 | A | Cm |
| 4 | E5 (76) | 3840 (T2/1) | 480 | 62 | A | Em |
| 5 | G♭5 (78) | 4320 (T2/1.5) | 480 | 58 | V | Em |
| 6 | G5 (79) | 4800 (T2/2) | 960 | 60 | A | Em |
| 7 | G♯5 (80) | 7680 (T3/1) | 480 | 52 | A | G♯m |
| 8 | A♯5 (82) | 8160 (T3/1.5) | 480 | 48 | V | G♯m |
| 9 | B5 (83) | 8640 (T3/2) | 960 | 50 | A | G♯m |

### JG-M-017 · Tiefe Linie „Kraft ohne Hektik“ (HM)

- **Funktion:** Lange Töne in tiefer Lage, große Intervalle, schreitend über dem Moll-Choral.
- **Gesamtdauer:** 23040 Ticks (6 Takte) · **Register:** D3–D4 · **Rollen:** HM, GS
- **Referenzkontext:** Dm (0–3840) → C (3840–7680) → B♭ (7680–11520) → C (11520–15360) → Dm (15360–23040) · **Tonvorrat:** D-äolisch
- **Passende Harmonievorlage:** JG-H-065
- **XYZ:** X 0.0–0.5 · Y 0.6–1.0 · Z 0.0–0.3
- **Kombination:** Schichtmodelle: JG-P-016; Studien: JG-S-009
- **Evidenz:** E · **Quelle:** Q-STEIN (Choral)

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | D3 (50) | 0 (T1/1) | 1920 | 96 | A | Dm |
| 2 | A3 (57) | 1920 (T1/3) | 1920 | 92 | A | Dm |
| 3 | G3 (55) | 3840 (T2/1) | 2880 | 94 | A | C |
| 4 | E3 (52) | 6720 (T2/4) | 960 | 86 | A | C |
| 5 | F3 (53) | 7680 (T3/1) | 1920 | 94 | A | B♭ |
| 6 | D3 (50) | 9600 (T3/3) | 1920 | 90 | A | B♭ |
| 7 | E3 (52) | 11520 (T4/1) | 1920 | 92 | A | C |
| 8 | G3 (55) | 13440 (T4/3) | 1920 | 90 | A | C |
| 9 | A3 (57) | 15360 (T5/1) | 3840 | 98 | A | Dm |
| 10 | D4 (62) | 19200 (T6/1) | 3840 | 100 | A | Dm |

### JG-M-018 · Ostinate Gegenstimme mit Periode 5 Viertel (GS)

- **Funktion:** Dreitonfigur (A–G–E), Periode 5 Viertel: läuft frei gegen den Takt und gegen die Harmoniewechsel.
- **Gesamtdauer:** 4800 Ticks (1.25 Takte) · **Register:** E4–A4 · **Rollen:** GS
- **Referenzkontext:** Am (0–4800) · **Tonvorrat:** A-äolisch
- **XYZ:** X 0.1–0.6 · Y 0.0–0.6 · Z 0.3–0.7
- **Kombination:** —
- **Evidenz:** E · **Quelle:** — · **Hinweis:** Periode = 20 Sechzehntel; nicht bei Akkordwechsel neu starten.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A4 (69) | 0 (T1/1) | 1920 | 58 | A | Am |
| 2 | G4 (67) | 1920 (T1/3) | 960 | 52 | T | Am |
| 3 | E4 (64) | 2880 (T1/4) | 1920 | 54 | A | Am |

### JG-M-019 · Lyrische Reihenmelodie (Reihe A geordnet) (HM)

- **Funktion:** Reihe A in Originalordnung, gedehnt und mit Oktavlagen gesanglich gemacht.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** B♭4–A5 · **Rollen:** HM
- **Referenzkontext:** {C C♯ D E♭ E F F♯ G A♭ A B♭ B} (0–30720) · **Tonvorrat:** chromatisch (Reihe A)
- **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.2–0.7
- **Kombination:** —
- **Evidenz:** N (Verfahren) / E (Reihe) · **Quelle:** Q-MINN · **Hinweis:** Ordnung = Identität; Rhythmus und Register frei.

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | C5 (72) | 0 (T1/1) | 1920 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 2 | B4 (71) | 1920 (T1/3) | 960 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 3 | E♭5 (75) | 2880 (T1/4) | 2880 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 4 | D5 (74) | 5760 (T2/3) | 1920 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 5 | G♭5 (78) | 7680 (T3/1) | 2880 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 6 | F5 (77) | 10560 (T3/4) | 960 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 7 | A5 (81) | 11520 (T4/1) | 3840 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 8 | A♭5 (80) | 15360 (T5/1) | 1920 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 9 | D♭5 (73) | 17280 (T5/3) | 1920 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 10 | G5 (79) | 19200 (T6/1) | 2880 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 11 | B♭4 (70) | 22080 (T6/4) | 960 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |
| 12 | E5 (76) | 23040 (T7/1) | 5760 | 64 | A | {C C♯ D E♭ E F F♯ G A♭ A B♭ B} |

### JG-M-020 · Choral-Tenorlinie (GS)

- **Funktion:** Innenstimme des Moll-Chorals: schrittweise, ruhig, als Gegenstimme unter einer Hauptlinie.
- **Gesamtdauer:** 23040 Ticks (6 Takte) · **Register:** F3–A3 · **Rollen:** GS
- **Referenzkontext:** Dm (0–3840) → C (3840–7680) → B♭ (7680–11520) → C (11520–15360) → Dm (15360–23040) · **Tonvorrat:** D-äolisch
- **Passende Harmonievorlage:** JG-H-065
- **XYZ:** X 0.0–0.5 · Y 0.3–0.9 · Z 0.0–0.3
- **Kombination:** Schichtmodelle: JG-P-001; Studien: JG-S-009
- **Evidenz:** E · **Quelle:** Q-STEIN

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A3 (57) | 0 (T1/1) | 3840 | 66 | A | Dm |
| 2 | G3 (55) | 3840 (T2/1) | 3840 | 62 | A | C |
| 3 | F3 (53) | 7680 (T3/1) | 3840 | 64 | A | B♭ |
| 4 | G3 (55) | 11520 (T4/1) | 3840 | 62 | A | C |
| 5 | A3 (57) | 15360 (T5/1) | 7680 | 66 | A | Dm |

### JG-M-021 · Ambivalente Linie mit Dur-Moll-Terzwechsel (HM)

- **Funktion:** G♯ und G stehen sich in derselben Phrase gegenüber; die Melodie entscheidet sich nicht.
- **Gesamtdauer:** 23040 Ticks (6 Takte) · **Register:** F♯4–E5 · **Rollen:** HM
- **Referenzkontext:** E (0–7680) → Em (7680–15360) → E (15360–23040) · **Tonvorrat:** E-Dur/E-Moll {E F♯ G G♯ A B C C♯ D D♯}
- **Passende Harmonievorlage:** JG-H-062
- **XYZ:** X 0.3–0.7 · Y 0.0–0.6 · Z 0.2–0.6
- **Kombination:** Studien: JG-S-007
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | B4 (71) | 0 (T1/1) | 1920 | 60 | A | E |
| 2 | A♭4 (68) | 1920 (T1/3) | 1920 | 60 | A | E |
| 3 | E5 (76) | 3840 (T2/1) | 3840 | 60 | A | E |
| 4 | B4 (71) | 7680 (T3/1) | 1920 | 60 | A | Em |
| 5 | G4 (67) | 9600 (T3/3) | 1920 | 60 | A | Em |
| 6 | G♭4 (66) | 11520 (T4/1) | 1920 | 60 | V | Em |
| 7 | G4 (67) | 13440 (T4/3) | 1920 | 60 | A | Em |
| 8 | A♭4 (68) | 15360 (T5/1) | 1920 | 60 | A | E |
| 9 | B4 (71) | 17280 (T5/3) | 1920 | 60 | A | E |
| 10 | E5 (76) | 19200 (T6/1) | 3840 | 60 | A | E |

### JG-M-022 · Unvollständiges Fragment (endet auf der Dominante) (HM)

- **Funktion:** Zwei Takte, endet auf B über E-Dur: musikalische Frage.
- **Gesamtdauer:** 7680 Ticks (2 Takte) · **Register:** A4–E5 · **Rollen:** HM, GS, TU
- **Referenzkontext:** Am (0–3840) → E7 (3840–7680) · **Tonvorrat:** A-harmonisch Moll
- **XYZ:** X 0.1–0.6 · Y 0.0–0.6 · Z 0.3–0.7
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A4 (69) | 0 (T1/1) | 960 | 62 | A | Am |
| 2 | C5 (72) | 960 (T1/2) | 960 | 62 | A | Am |
| 3 | E5 (76) | 1920 (T1/3) | 1920 | 62 | A | Am |
| 4 | D5 (74) | 3840 (T2/1) | 960 | 62 | A | E7 |
| 5 | B4 (71) | 4800 (T2/2) | 2880 | 62 | A | E7 |

### JG-M-023 · Antwort auf JG-M-022 (auflösend) (GS)

- **Funktion:** Leitton G♯ → A: Frage-Antwort-Logik; darf auch bewusst ausbleiben.
- **Gesamtdauer:** 7680 Ticks (2 Takte) · **Register:** G♯4–B4 · **Rollen:** GS
- **Referenzkontext:** E7 (0–3840) → Am (3840–7680) · **Tonvorrat:** A-harmonisch Moll
- **XYZ:** X 0.1–0.6 · Y 0.0–0.6 · Z 0.0–0.4
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A♭4 (68) | 0 (T1/1) | 1920 | 56 | A | E7 |
| 2 | B4 (71) | 1920 (T1/3) | 1920 | 54 | A | E7 |
| 3 | A4 (69) | 3840 (T2/1) | 3840 | 52 | A | Am |

### JG-M-024 · Einsamkeit: weite Sprünge, viel Pause (HM)

- **Funktion:** Hohes Register, Sprünge über eine None, lange Pausen; über leerer Quinte.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** A5–E6 · **Rollen:** HM, TU
- **Referenzkontext:** D5 (0–30720) · **Tonvorrat:** D-dorisch
- **Passende Harmonievorlage:** JG-H-057
- **XYZ:** X 0.3–0.7 · Y 0.0–0.3 · Z 0.0–0.3
- **Kombination:** Studien: JG-S-010
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A5 (81) | 960 (T1/2) | 2880 | 54 | A | D5 |
| 2 | E6 (88) | 8640 (T3/2) | 2880 | 50 | T | D5 |
| 3 | B5 (83) | 16320 (T5/2) | 1920 | 52 | V | D5 |
| 4 | A5 (81) | 18240 (T5/4) | 4800 | 48 | A | D5 |

### JG-M-025 · Hoher Liegeton als Gegenstimme (Typ 2) (GS)

- **Funktion:** GS hält F♯5 über die gesamte Folge von JG-H-028; die Harmonie deutet ihn um.
- **Gesamtdauer:** 38400 Ticks (10 Takte) · **Register:** F♯5 · **Rollen:** GS
- **Referenzkontext:** Bm (0–7680) → Gmaj7 (7680–15360) → Emadd9 (15360–23040) → Cmaj7♯11 (23040–30720) → D (30720–38400) · **Tonvorrat:** B-äolisch
- **Lokale Tonvorräte:** B-äolisch (0–23040); C-lydisch (23040–30720); B-äolisch (30720–38400)
- **Passende Harmonievorlage:** JG-H-028
- **XYZ:** X 0.5–0.9 · Y 0.0–0.5 · Z 0.0–0.5
- **Kombination:** —
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | G♭5 (78) | 0 (T1/1) | 38400 | 50 | A | Bm |

### JG-M-026 · Lange Melodie über asymmetrischem Puls (HM)

- **Funktion:** Ruhige, lange Töne über einer schnellen Ostinato-Schicht: Bewegung ohne melodische Hektik.
- **Gesamtdauer:** 30720 Ticks (8 Takte) · **Register:** B♭4–A♭5 · **Rollen:** HM
- **Referenzkontext:** D♭ (0–7680) → B♭m (7680–15360) → G (15360–23040) → Em (23040–30720) · **Tonvorrat:** OCT1
- **Passende Harmonievorlage:** JG-H-013
- **XYZ:** X 0.2–0.6 · Y 0.5–1.0 · Z 0.4–0.9
- **Kombination:** Schichtmodelle: JG-P-008; Studien: JG-S-008
- **Evidenz:** E · **Quelle:** Q-FAIR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | F5 (77) | 0 (T1/1) | 3840 | 64 | A | D♭ |
| 2 | A♭5 (80) | 3840 (T2/1) | 1920 | 64 | A | D♭ |
| 3 | F5 (77) | 5760 (T2/3) | 1920 | 64 | A | D♭ |
| 4 | F5 (77) | 7680 (T3/1) | 1920 | 64 | A | B♭m |
| 5 | D♭5 (73) | 9600 (T3/3) | 1920 | 64 | A | B♭m |
| 6 | B♭4 (70) | 11520 (T4/1) | 3840 | 64 | A | B♭m |
| 7 | B4 (71) | 15360 (T5/1) | 3840 | 64 | A | G |
| 8 | D5 (74) | 19200 (T6/1) | 1920 | 64 | A | G |
| 9 | G5 (79) | 21120 (T6/3) | 1920 | 64 | A | G |
| 10 | E5 (76) | 23040 (T7/1) | 3840 | 64 | A | Em |
| 11 | B4 (71) | 26880 (T8/1) | 3840 | 64 | A | Em |

### JG-M-027 · Rhythmisches Gegenmotiv 3+3+2 (GS)

- **Funktion:** Antwortfigur im Gruppierungsrhythmus 3+3+2 Sechzehntel×2; zweiter Takt mit Vorhalt.
- **Gesamtdauer:** 7680 Ticks (2 Takte) · **Register:** A4–F5 · **Rollen:** GS
- **Referenzkontext:** Dm (0–7680) · **Tonvorrat:** D-äolisch
- **XYZ:** X 0.0–0.6 · Y 0.3–0.9 · Z 0.4–0.9
- **Kombination:** —
- **Evidenz:** E · **Quelle:** —

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | D5 (74) | 0 (T1/1) | 1440 | 70 | A | Dm |
| 2 | C5 (72) | 1440 (T1/2.5) | 1440 | 62 | T | Dm |
| 3 | A4 (69) | 2880 (T1/4) | 960 | 66 | A | Dm |
| 4 | F5 (77) | 3840 (T2/1) | 1440 | 72 | A | Dm |
| 5 | E5 (76) | 5280 (T2/2.5) | 1440 | 62 | V | Dm |
| 6 | D5 (74) | 6720 (T2/4) | 960 | 64 | A | Dm |

### JG-M-028 · Mediant-Aufschluss mit gehaltener Spitze (HM)

- **Funktion:** Die Spitze E5 wird über den Wechsel C → E gehalten und erst danach weitergeführt.
- **Gesamtdauer:** 15360 Ticks (4 Takte) · **Register:** G4–B5 · **Rollen:** HM
- **Referenzkontext:** C (0–7680) → E (7680–15360) · **Tonvorrat:** hexatonisch {B C D♯ E G G♯}
- **Passende Harmonievorlage:** JG-H-020
- **XYZ:** X 0.6–1.0 · Y 0.2–0.9 · Z 0.0–0.4
- **Kombination:** Studien: JG-S-035, JG-S-036
- **Evidenz:** E · **Quelle:** Q-MURPHY-S

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | G4 (67) | 0 (T1/1) | 1920 | 64 | A | C |
| 2 | C5 (72) | 1920 (T1/3) | 1920 | 64 | A | C |
| 3 | E5 (76) | 3840 (T2/1) | 5760 | 64 | A | C |
| 4 | B5 (83) | 9600 (T3/3) | 1920 | 64 | A | E |
| 5 | A♭5 (80) | 11520 (T4/1) | 3840 | 64 | A | E |

### JG-M-029 · Triolen-Echolinie (GS)

- **Funktion:** Dreitonfigur in Triolen und ihre Oktavkopie zwei Viertel später, leiser.
- **Gesamtdauer:** 3840 Ticks (1 Takte) · **Register:** A3–E5 · **Rollen:** GS, TU
- **Referenzkontext:** Am (0–3840) · **Tonvorrat:** A-äolisch
- **XYZ:** X alle · Y 0.1–0.7 · Z 0.3–0.8
- **Kombination:** —
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | E5 (76) | 0 (T1/1) | 300 | 66 | A | Am |
| 2 | C5 (72) | 320 (T1/1.333) | 300 | 60 | A | Am |
| 3 | A4 (69) | 640 (T1/1.667) | 600 | 62 | A | Am |
| 4 | E4 (64) | 1440 (T1/2.5) | 300 | 50 | A | Am |
| 5 | C4 (60) | 1760 (T1/2.833) | 300 | 44 | A | Am |
| 6 | A3 (57) | 2080 (T1/3.167) | 600 | 42 | A | Am |

### JG-M-030 · Downstep-Melodie (HM)

- **Funktion:** Die Linie gleitet mit der Modulation einen Ganzton tiefer; E♭ markiert die Mollverfärbung.
- **Gesamtdauer:** 23040 Ticks (6 Takte) · **Register:** G4–E5 · **Rollen:** HM
- **Referenzkontext:** C (0–7680) → Cm7 (7680–11520) → F7 (11520–15360) → B♭ (15360–23040) · **Tonvorrat:** C-ionisch
- **Lokale Tonvorräte:** C-ionisch (0–7680); C-dorisch (7680–11520); B♭-ionisch (11520–23040)
- **Passende Harmonievorlage:** JG-H-053
- **XYZ:** X 0.5–0.8 · Y 0.2–0.7 · Z 0.0–0.4
- **Kombination:** Studien: JG-S-030
- **Evidenz:** E/H · **Quelle:** Q-SCHN

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | E5 (76) | 0 (T1/1) | 1920 | 64 | A | C |
| 2 | D5 (74) | 1920 (T1/3) | 960 | 64 | V | C |
| 3 | C5 (72) | 2880 (T1/4) | 960 | 64 | A | C |
| 4 | G4 (67) | 3840 (T2/1) | 3840 | 64 | A | C |
| 5 | E♭5 (75) | 7680 (T3/1) | 1920 | 64 | A | Cm7 |
| 6 | D5 (74) | 9600 (T3/3) | 960 | 64 | V | Cm7 |
| 7 | C5 (72) | 10560 (T3/4) | 960 | 64 | A | Cm7 |
| 8 | A4 (69) | 11520 (T4/1) | 1920 | 64 | A | F7 |
| 9 | C5 (72) | 13440 (T4/3) | 960 | 64 | A | F7 |
| 10 | E♭5 (75) | 14400 (T4/4) | 960 | 64 | A | F7 |
| 11 | D5 (74) | 15360 (T5/1) | 5760 | 64 | A | B♭ |
| 12 | B♭4 (70) | 21120 (T6/3) | 1920 | 64 | A | B♭ |

### JG-M-031 · Cello-artige Phrase, endet auf der übermäßigen Quinte (GS)

- **Funktion:** Linie unter dem Liegeton G♯4 (JG-H-032); Schlusston G♯3 = ♯5 über C.
- **Gesamtdauer:** 15360 Ticks (4 Takte) · **Register:** G♯3–E4 · **Rollen:** GS
- **Referenzkontext:** Am(maj7) (0–7680) → C+ (7680–15360) · **Tonvorrat:** A-harmonisch Moll
- **Passende Harmonievorlage:** JG-H-032
- **XYZ:** X 0.3–0.6 · Y 0.0–0.5 · Z 0.2–0.5
- **Kombination:** Schichtmodelle: JG-P-018; Studien: JG-S-031
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR (First Contact)

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | A3 (57) | 0 (T1/1) | 1920 | 62 | A | Am(maj7) |
| 2 | C4 (60) | 1920 (T1/3) | 1920 | 58 | A | Am(maj7) |
| 3 | E4 (64) | 3840 (T2/1) | 2880 | 64 | A | Am(maj7) |
| 4 | D4 (62) | 6720 (T2/4) | 960 | 56 | V | Am(maj7) |
| 5 | C4 (60) | 7680 (T3/1) | 1920 | 60 | A | C+ |
| 6 | E4 (64) | 9600 (T3/3) | 1920 | 58 | A | C+ |
| 7 | A♭3 (56) | 11520 (T4/1) | 3840 | 62 | A | C+ |

### JG-M-032 · Ritual-Zelle mit Quarttransposition und Öffnung (HM)

- **Funktion:** 2+3 Tonwiederholung auf D, dann eine Quarte höher auf G, dann komprimiert und melodisch geöffnet (A–B♭–A–G–F).
- **Gesamtdauer:** 11520 Ticks (3 Takte) · **Register:** D4–B♭4 · **Rollen:** HM, TU
- **Referenzkontext:** D5 (0–11520) · **Tonvorrat:** D-phrygisch
- **XYZ:** X 0.0–0.4 · Y 0.3–0.9 · Z 0.2–0.6
- **Kombination:** Studien: JG-S-004
- **Evidenz:** N (Transposition um Quarte, Kompression) / E · **Quelle:** Q-INDR

| # | Ton | Einsatz (Ticks) | Dauer | Velocity | Tonabsicht | Kontext |
|---|---|---|---|---|---|---|
| 1 | D4 (62) | 0 (T1/1) | 480 | 82 | A | D5 |
| 2 | D4 (62) | 480 (T1/1.5) | 480 | 70 | A | D5 |
| 3 | D4 (62) | 960 (T1/2) | 480 | 78 | A | D5 |
| 4 | D4 (62) | 1440 (T1/2.5) | 480 | 68 | A | D5 |
| 5 | D4 (62) | 1920 (T1/3) | 480 | 68 | A | D5 |
| 6 | G4 (67) | 3840 (T2/1) | 480 | 84 | T | D5 |
| 7 | G4 (67) | 4320 (T2/1.5) | 480 | 72 | T | D5 |
| 8 | G4 (67) | 4800 (T2/2) | 480 | 80 | T | D5 |
| 9 | G4 (67) | 5280 (T2/2.5) | 480 | 70 | T | D5 |
| 10 | G4 (67) | 5760 (T2/3) | 480 | 70 | V | D5 |
| 11 | A4 (69) | 7680 (T3/1) | 240 | 84 | A | D5 |
| 12 | B♭4 (70) | 7920 (T3/1.25) | 240 | 76 | V | D5 |
| 13 | A4 (69) | 8160 (T3/1.5) | 240 | 78 | A | D5 |
| 14 | G4 (67) | 8400 (T3/1.75) | 240 | 70 | T | D5 |
| 15 | F4 (65) | 8640 (T3/2) | 960 | 72 | T | D5 |

## 11. Koordinierte Schichtmodelle JG-P

### JG-P-001 · Patton-Kombinator (drei unabhängige Ideen)

Drei musikalisch eigenständige Ideen, die einzeln, paarweise oder gleichzeitig erklingen können, ohne einander anzupassen.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Idee A – Echo-Zelle | AR oder GS | JG-Q-001 / JG-Q-002 / JG-Q-012 | mittel–hoch (C4–C6) |
| Idee B – Choral | LF (+ LB) | JG-H-065 / JG-M-020 | mittel (D3–F4) |
| Idee C – Schreitende Bassfigur | KB | JG-B-009 / JG-B-021 | tief (C1–C3) |

- Jede Idee besitzt eigenen Tonvorrat-Bezug, eigene Rolle, eigene Periode.
- Gleichzeitigkeit ist zulässig, wenn die Register getrennt sind ODER eine Idee als autorisierte Fremdschicht (G8) deklariert wird.
- Idee A darf über Idee B einen Halbton versetzt erklingen (G8); Idee C folgt dem Bass von Idee B.
- Gewichtung rotiert über Velocity und Aktivität (JG-E-012), nicht über feste Quoten.
- Mindestens eine Idee darf jederzeit schweigen; alle drei gleichzeitig ist der seltenere Zustand.
- **XYZ:** X 0.1–0.7 · Y 0.3–1.0 · Z 0.2–0.8
- **Referenzstudien:** JG-S-015 · **Kernbedarf:** Erweiterung: Schichtrotation + Superpositionsregel
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN

### JG-P-002 · Halbton-Superposition

Konsonante Basisschicht plus autorisierte Fremdschicht im Halbtonabstand: Paranoia, kalte Bedrohung.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Basis | LF + LB | Dur- oder Mollklang, z. B. Basis von JG-H-034 | tief–mittel |
| Fremdschicht | KF oder AR | JG-Q-022 bzw. obere Schicht von JG-H-034/-037 | oberhalb der Basis |
| Antwort | TU | JG-TU-010 (Großterz-Echo) | hoch |

- Basis bleibt intern konsonant (geschützte Konsonanz).
- Fremdschicht hält festen Abstand (±1 Halbton oder Großterz) zur Basis und wird als U deklariert.
- Fremdschicht darf ein- und ausgeblendet werden (JG-E-015); die Basis bleibt.
- Keine weiteren Fremdtöne außerhalb der beiden Schichten.
- **XYZ:** X 0.0–0.4 · Y 0.2–0.9 · Z 0.4–0.9
- **Referenzstudien:** JG-S-017 · **Kernbedarf:** Erweiterung: Superpositionsregel im Harmoniekontext
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN

### JG-P-003 · Liegeton und Ereignisfeld

Ein einzelner Liegeton trägt; seltene Einzelereignisse in Registerextremen; keine Pulsschicht.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Liegeton | LF oder GS | JG-H-030 / JG-M-010 | Mittellage oder hoch |
| Ereignisse | TU | JG-TU-001 / -002 / -015 / -022 | Extreme |
| Akzent | ST | Note 36, sehr selten | — |

- Ereignisse nicht auf Zählzeiten; Abstände unregelmäßig.
- TU darf über viele Takte vollständig schweigen.
- ST nie periodisch.
- **XYZ:** X 0.0–0.5 · Y 0.0–0.4 · Z 0.2–0.7
- **Referenzstudien:** JG-S-001, JG-S-016 · **Kernbedarf:** vorhanden (Ereignisfeld, Pedal)
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR

### JG-P-004 · Pedal und Terzpaar-Pendel

Unabhängiger Orgelpunkt mit G1-Pendel darüber; Seufzer als optionale Gegenstimme.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Drone | LB | JG-B-001 | tief |
| Pendel | LF | JG-H-001 / -002 | mittel |
| Seufzer | GS | JG-M-004 | hoch |

- Pedallebensdauer unabhängig vom Pendelwechsel.
- Gemeinsamton A als physisch gehaltene Stimme.
- GS optional.
- **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.1–0.6
- **Referenzstudien:** JG-S-023 · **Kernbedarf:** vorhanden
- **Evidenz:** E · **Quelle:** Q-RICH, Q-LEHM-S

### JG-P-005 · Reihen-Ostinato unter Liegeklängen

Geordnete Reihe als Ostinato mit eigener Periode; darüber oder darunter wenige Liegeklänge; sehr langsame Transpositionswanderung.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Ostinato | AR | JG-Q-003 / -004 | C4–C6 |
| Liegeklänge | LF | JG-H-072 (Dyaden) oder Einzeltöne | mittel |
| Einwürfe | TU | JG-TU-012 / -021 | variabel |

- Reihenordnung ist Identität: nie permutieren, nur transponieren oder umkehren.
- Transposition nur nach Pause oder Ausdünnung (JG-E-003).
- Liegeklänge aus Segmenten derselben Reihe.
- **XYZ:** X 0.0–0.5 · Y 0.0–0.6 · Z 0.3–0.8
- **Referenzstudien:** JG-S-018 · **Kernbedarf:** neu: Reihenordnung + Langzeit-Transposition
- **Evidenz:** N (Verfahren) · **Quelle:** Q-MINN

### JG-P-006 · Wiegenlied-Kontamination

Konsonante Wiegenlied-Harmonik mit einem einzigen autorisierten Fremdelement (Liegeton, Fremdquinte oder Einzelton).

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Wiegenlied | LF + LB | JG-H-059 / -039 | mittel |
| Melodie | HM (optional) | JG-M-002 / -014 | F4–G5 |
| Fremdelement | GS / TU / KF | F♯-Liegeton, Fremdquinte nach JG-H-038, JG-TU-021 | hoch |

- Fremdelement immer genau eines zur Zeit.
- Das Wiegenlied selbst wird nicht verändert (geschützte Konsonanz).
- **XYZ:** X 0.4–0.9 · Y 0.0–0.5 · Z 0.1–0.6
- **Referenzstudien:** JG-S-005, JG-S-006 · **Kernbedarf:** vorhanden (geschützte Konsonanz) + Erweiterung (Fremdelement-Regel)
- **Evidenz:** I · **Quelle:** Rezensionen Poltergeist, Q-FAIR

### JG-P-007 · Echo-Kette zwischen Rollen

Eine Phrase wandert als ausgeschriebenes Echo durch mehrere Rollen: verzögert, leiser, oktaviert, diminuiert oder großterz-transponiert.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Ursprung | HM oder AR | JG-M-006 / JG-Q-001 | mittel |
| Echo 1 | GS | JG-M-007 / JG-M-016 | tiefer oder +4 |
| Echo 2 | TU | JG-TU-007 / -010 | hoch |

- Verzögerung variabel (Achtel bis zwei Takte).
- Harmonische Gültigkeit: Kopie wird auf gültige Töne projiziert oder als Großterz-Fremdtransposition (U) deklariert.
- Antwort darf fragmentiert sein oder ganz ausbleiben.
- Keine Echo-Akkumulation als Pflicht.
- **XYZ:** X alle · Y 0.1–0.8 · Z 0.3–0.8
- **Referenzstudien:** JG-S-022, JG-S-014 · **Kernbedarf:** Erweiterung: Echo mit Transformationswahl
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN

### JG-P-008 · Asymmetrische Action-Schichten

Mehrere Ostinati mit verschiedenen Periodenlängen über einer langsamen Kleinterzkette; lange Melodie optional.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Bass-Ostinato | KB | JG-B-011 (7 Achtel) / -013 (11 Achtel) | tief |
| Puls | AR | JG-Q-006 / JG-R-005 | mittel–hoch |
| Akzente | KF | JG-R-012 / -029 | mittel |
| Harmonie | LF | JG-H-013 / -015 | mittel |
| Melodie | HM (optional) | JG-M-026 | hoch |

- Perioden laufen ohne Neustart bei Akkordwechseln weiter.
- Ostinato-Töne folgen der jeweils gültigen Harmonie.
- Mindestens eine Schicht in einer anderen Periode als die übrigen.
- **XYZ:** X 0.2–0.7 · Y 0.6–1.0 · Z 0.6–1.0
- **Referenzstudien:** JG-S-008, JG-S-027 · **Kernbedarf:** vorhanden (unabhängige Perioden) + Erweiterung (Akzentmasken)
- **Evidenz:** I/E · **Quelle:** Q-OMNI-R, Q-ASK

### JG-P-009 · Ritual

Schwerer, langsamer Bass, modale Fläche, monodische Linie oder Tonwiederholungszelle; seltene Stiche.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Bass | LB | JG-B-003 / -018 | tief |
| Fläche | LF | JG-H-063 / -064 / -067 | mittel |
| Linie | HM oder TU | JG-M-009 / -032 / JG-TU-006 | D4–B♭4 |
| Stich | ST | Note 36 | — |

- Ritualtempo: Harmoniewechsel selten.
- Linie einstimmig; keine Chorimitation durch MIDI.
- **XYZ:** X 0.0–0.4 · Y 0.4–1.0 · Z 0.0–0.5
- **Referenzstudien:** JG-S-003, JG-S-004 · **Kernbedarf:** vorhanden
- **Evidenz:** N/E · **Quelle:** Q-INDR

### JG-P-010 · Lyrische Melancholie ohne Hauptmelodie

Pendelharmonik mit gehaltener Oberstimme, Bass, optional Seufzer: emotionale Musik nur aus Harmonik und Stimmführung.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Pendel | LF | JG-H-042 / -055 / -054 | mittel |
| Bass | LB | JG-B-007 / -024 | tief |
| Seufzer | GS (optional) | JG-M-004 / -013 | mittel–hoch |

- HM bleibt aus.
- Gehaltene Oberstimme als „Melodie im Stillstand“.
- **XYZ:** X 0.2–0.7 · Y 0.0–0.5 · Z 0.0–0.4
- **Referenzstudien:** JG-S-011, JG-S-029 · **Kernbedarf:** vorhanden (gehaltene Oberstimme)
- **Evidenz:** E · **Quelle:** Q-FAIR, Q-SCHN

### JG-P-011 · Kosmische Weite

Mediantische oder quintgeschichtete Flächen, weites Arpeggio, optional weite Melodie über Pedal.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Fläche | LF | JG-H-024 / -068 / -005 | mittel |
| Arpeggio | AR | JG-Q-019 | mittel |
| Pedal | LB | JG-B-001 | tief |
| Melodie | HM (optional) | JG-M-008 | hoch |

- AR-Periode (6 Achtel) gegen 4/4 für sanfte Hemiole.
- Kein Schlagwerkersatz.
- **XYZ:** X 0.6–1.0 · Y 0.2–1.0 · Z 0.0–0.5
- **Referenzstudien:** JG-S-013, JG-S-014 · **Kernbedarf:** vorhanden
- **Evidenz:** E · **Quelle:** Q-MURPHY-S

### JG-P-012 · Kontrastblock Puls ↔ pulslos

Pulsierender Block und pulsloser Seufzer- oder Clusterblock wechseln; kein Übergang nötig.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Pulsblock | AR + KB | JG-R-030 / JG-B-011 | — |
| Pulsloser Block | LF + TU | JG-H-046 / -047 + JG-TU-012 | — |

- Blocklänge frei (keine feste Periode).
- Rückkehr zu einem früheren Block ist eine Möglichkeit (JG-E-013).
- **XYZ:** X 0.1–0.7 · Y 0.3–0.9 · Z 0.4–0.9
- **Referenzstudien:** JG-S-034 · **Kernbedarf:** Erweiterung: Blockwechsel als Zustand
- **Evidenz:** N (Verfahren) · **Quelle:** Q-FAIR (First Contact)

### JG-P-013 · Leise mechanische Unruhe

Flüster- oder Tick-Tack-Puls über statischem Klang; Unruhe ohne Intensität.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Puls | AR | JG-Q-011 / -010 | mittel |
| Klang | LF | JG-H-012 / -057 | mittel |
| Einwürfe | TU (optional) | JG-TU-013 | hoch |

- Velocity niedrig; Akzentmaske trägt die Unruhe.
- **XYZ:** X 0.0–0.6 · Y 0.0–0.4 · Z 0.6–1.0
- **Referenzstudien:** JG-S-020 · **Kernbedarf:** vorhanden + Akzentmaske
- **Evidenz:** I · **Quelle:** Rezensionen Hollow Man / Total Recall

### JG-P-014 · Hybrid elektronisch-orchestral

Mechanische Pulsschicht mit eigener Akzentlogik gegen orchestral gedachte lyrische Harmonik.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Mechanik | AR + KB | JG-Q-010 / -021 / JG-B-022 | mittel/tief |
| Lyrik | LF + GS | JG-H-055 + JG-M-013 | mittel |

- Pulsschicht läuft unabhängig weiter; Lyrik wechselt langsam.
- Klangfarben extern; keine Sounddesign-Vorgaben im MIDI.
- **XYZ:** X 0.3–0.7 · Y 0.3–0.8 · Z 0.5–0.9
- **Referenzstudien:** JG-S-021 · **Kernbedarf:** vorhanden
- **Evidenz:** I · **Quelle:** Rezensionen Russia House, Basic Instinct, Hollow Man

### JG-P-015 · Psychologische Spannung minimal

Pedal mit wandernder Mittelstimme und ein unaufgelöster Einzelton – zwei Rollen genügen.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Pedal + Liegeton | LB + LF | JG-H-031 | tief/mittel |
| Einzelton | TU | JG-TU-021 | hoch |

- Nur wenige Ereignisse; Stille gleichwertig.
- **XYZ:** X 0.0–0.4 · Y 0.0–0.4 · Z 0.2–0.7
- **Referenzstudien:** JG-S-023 · **Kernbedarf:** vorhanden
- **Evidenz:** E · **Quelle:** Q-FAIR

### JG-P-016 · Kraft ohne Hektik

Tiefe Gewichtsschicht in langsamer Asymmetrie, Choral, tiefe Linie, langsame Polyrhythmik.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Gewicht | LB | JG-B-025 | tief |
| Choral | LF | JG-H-065 | mittel |
| Linie | HM | JG-M-017 | D3–D4 |
| Akzente | KF | JG-R-019 | mittel |

- Keine schnellen Unterteilungen.
- Intensität über Register und Klangfülle, nicht über Dichte.
- **XYZ:** X 0.0–0.5 · Y 0.7–1.0 · Z 0.0–0.3
- **Referenzstudien:** JG-S-009 · **Kernbedarf:** vorhanden
- **Evidenz:** E · **Quelle:** Q-STEIN

### JG-P-017 · Additive Cluster-Enthüllung

Ein Cluster wächst Ton für Ton über einem Orgelpunkt; seltene Einzelereignisse.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Cluster | LF | JG-H-046 / -048 | mittel/tief |
| Pedal | LB | JG-B-001 | tief |
| Einwürfe | TU, ST | JG-TU-012, Note 36 | — |

- Bereits erklungene Clustertöne bleiben physisch liegen.
- Keine Triller-Imitation.
- **XYZ:** X 0.0–0.4 · Y 0.2–0.8 · Z 0.4–0.9
- **Referenzstudien:** JG-S-019 · **Kernbedarf:** neu: additive Einsatzstaffelung
- **Evidenz:** N (Verfahren) · **Quelle:** Q-STEIN, Q-FAIR

### JG-P-018 · Liegeton Typ 4 mit lyrischer Linie

Ein Liegeton bleibt, eine Linie darunter endet auf ihm oder auf einer autorisierten Dissonanz dazu.

| Schicht | Rolle(n) | Material | Register |
|---|---|---|---|
| Liegeton | LF-Oberstimme | JG-H-032 | G♯4 |
| Linie | GS | JG-M-031 | G♯3–E4 |
| Antwort | TU (optional) | JG-TU-018 | hoch |

- Linie und Liegeton dürfen sich auf übermäßiger Quinte treffen.
- **XYZ:** X 0.3–0.6 · Y 0.0–0.5 · Z 0.2–0.5
- **Referenzstudien:** JG-S-031 · **Kernbedarf:** vorhanden
- **Evidenz:** N/E · **Quelle:** Q-FAIR

## 12. Entwicklungsoperationen JG-E

Die Operationen dienen der eigenständigen Entwicklung bei unveränderter XYZ-Position. Sie werden zufallsgesteuert und kontextabhängig gewählt, nie nach festen Zeitintervallen, und erzwingen keinen Spannungsanstieg. Stasis (JG-E-014) ist eine vollwertige Option.

| ID | Name | Funktion | Parameter | Voraussetzung | Wirkung | Zeitraum | Rollen | Kern | Evidenz / Quelle |
|---|---|---|---|---|---|---|---|---|---|
| JG-E-001 | Motivwiederkehr nach langer Pause | Ein gespeichertes Motiv (oder dessen Kopf) kehrt nach längerer Abwesenheit in anderer Rolle oder Lage zurück. | Abstand 16–64+ Takte (zufällig, nicht fest); Fragmentlänge 2 Töne bis vollständig; Zielrolle TU, GS oder HM | Motivgedächtnis enthält mindestens ein Motiv | Erinnerung statt Wiederholung | 16–128 Takte | TU, GS, HM | vorhanden (Motivgedächtnis) | N (Wiederkehr) / E / Q-STEIN |
| JG-E-002 | Umfärbung (gleiches Motiv, neuer harmonischer Kontext) | Intervallprofil und Rhythmus bleiben, der Kontext wechselt (anderer Grundton, Dur/Moll, Superposition). | Kontextwahl aus kompatiblen JG-H-Vorlagen; Motivtöne werden NICHT angepasst, wenn sie im neuen Kontext autorisiert sind, sonst auf nächsten gültigen Ton projiziert | Motiv bekannt; neuer Kontext autorisiert die Motivtöne | Wiedererkennung bei neuer Bedeutung | 8–32 Takte | HM, GS, TU, AR | vorhanden (Motivtransformation) + Erweiterung (Kontextprojektion) | N / Q-STEIN (Patton: wechselnde Grundtöne), Rezensionen Magic |
| JG-E-003 | Langzeit-Transpositionswanderung | Ein Reihen- oder Zellostinato kehrt nach Pause oder Ausdünnung um einen kleinen Schritt transponiert zurück (z. B. P0 → P1). | Schritt ±1 oder ±2 Halbtöne; Auslöser: vorherige Pause ≥ 4 Takte | Ostinato mit geordneter Tonfolge | kaum hörbare Verschiebung, „Drift“ | 32–128 Takte | AR, KB | neu (Langzeit-Transpositionsparameter) | N / Q-MINN |
| JG-E-004 | Halbtonhebung eines Liegetons | Ein Liegeton steigt nach langer Dauer um einen Halbton. | Dauer vorher ≥ 8 Schläge; maximal 1–3 Hebungen pro Zustand; danach Rückkehr oder Stasis | Liegeton aktiv; neuer Ton im Kontext autorisiert (F) | latente Steigerung | 8–32 Takte | LF, GS, LB | neu (seltenes, nicht periodisches Ereignis) | N / Q-FAIR (Alien) |
| JG-E-005 | Additive Enthüllung | Motiv wächst um je einen Ton, oder eine weitere Rolle tritt in Phrasenabständen hinzu. | Schrittabstand 2–8 Takte (phrasengebunden); Endzustand optional | mindestens eine aktive Rolle | organisches Wachsen ohne Tempo- oder Dichtesprung | 8–32 Takte | alle | vorhanden (additive Motiventhüllung) | N / Q-STEIN (alle vier Takte ein Instrument) |
| JG-E-006 | Kompression / Diminution | Ein Motiv erscheint rhythmisch verdichtet (Werte halbiert) und ggf. melodisch geöffnet. | Faktor 1/2 oder 2/3; Konturöffnung optional | Motiv bekannt | Verdichtung ohne Tempoänderung | 4–16 Takte | HM, GS, TU | vorhanden (Motivverkürzung) | N / Q-INDR, Q-STEIN, Q-FAIR |
| JG-E-007 | Kontraktion / Extension einer Ostinatoperiode | Die Periode eines Ostinatos wächst oder schrumpft um eine Einheit (z. B. 7 → 6 → 5 Achtel). | Einheit Achtel oder Sechzehntel; Auslöser zufällig, nicht in festen Intervallen | Ostinato aktiv | Unruhe ohne Dichteanstieg | 8–32 Takte | KB, AR | Erweiterung (variable Periodenlänge) | I (Prinzip) / Q-ASK |
| JG-E-008 | Reduktion und Wiederaufnahme | Eine oder mehrere Rollen pausieren; nach der Lücke kehren sie (ggf. verändert, vgl. JG-E-003) zurück. | Lückenlänge 2–16 Takte; während der Lücke dürfen sparsame Ereignisse (TU) erscheinen | — | Atem, Erwartung | 8–64 Takte | alle | vorhanden | N / Q-MINN (Log-Drum-Lücke) |
| JG-E-009 | Blockwechsel Puls ↔ pulslos | Wechsel zwischen einem pulsierenden und einem pulslosen Zustand ohne Überleitung. | Blocklängen frei; harter Schnitt an Taktgrenze oder mitten im Takt | zwei kompatible Zustände definiert | Kontrast bei konstantem XYZ | 8–64 Takte | AR, KB, LF, TU | Erweiterung (Zustandsblöcke) | N / Q-FAIR (First Contact) |
| JG-E-010 | Verschmelzung getrennter Ideen | Zwei zuvor getrennt erklungene Ideen erscheinen gleichzeitig oder zu einer erweiterten Gestalt verbunden. | Abstand der Erstauftritte ≥ 8 Takte | beide Ideen im Gedächtnis | Sinnstiftung über lange Zeit | 16–64 Takte | alle | Erweiterung (Modulkombination) | N / Q-FAIR (Leviathan), Q-STEIN |
| JG-E-011 | Echo-Antwort mit Transformationswahl | Auf eine Phrase folgt optional ein Echo in anderer Rolle; Transformation wird gewählt. | Verzögerung Achtel–2 Takte; Transformation: Oktave, Diminution, +4 Halbtöne, Fragment, ausbleibend; Velocity −15 bis −35 % | Quellphrase vorhanden | Raum, Gedächtnis, Dialog | innerhalb 1–4 Takte | GS, TU, AR | vorhanden (Echoantworten) + Erweiterung (Transformationen, Rollenwechsel) | N / Q-STEIN |
| JG-E-012 | Schichtrotation | Die Gewichtung kombinierbarer Ideen wechselt (welche spielt, welche pausiert, welche führt). | Wechsel an Phrasengrenzen; keine Quoten | mindestens zwei kombinierbare Ideen | Vielfalt bei gleichem Material | 16–128 Takte | alle | vorhanden (Schichtrotation) | N (Patton-Kombinierbarkeit) / Q-STEIN |
| JG-E-013 | Rückkehr zu früherem Zustand | Ein früherer Gesamtzustand (Rollen, Harmonie, Motiv) kehrt zurück – nicht notwendig identisch. | Zustandsgedächtnis; Wahrscheinlichkeit wächst mit Abstand | mindestens ein gespeicherter Zustand | Form ohne Szenenplan | 32–128 Takte | alle | Erweiterung (Zustandsgedächtnis) | E / — |
| JG-E-014 | Atmosphärische Stasis | Bewusst keine Veränderung außer minimaler Velocity- und Einsatzvariation. | Dauer frei; erlaubt Mikrovariation ±5 Velocity, Einsatzversatz ≤ 1 Sechzehntel | — | Ruhe unter Dialog | beliebig | alle | vorhanden (Freeze) | N (Liegeton-Stasis) / Q-FAIR |
| JG-E-015 | Fremdschicht ein- und ausblenden | Eine autorisierte Fremdschicht (G8, Fremdton, Fremdquinte) erscheint oder verschwindet über unveränderter Basis. | Ein/Aus an Phrasengrenzen oder pulslos; nie mehr als eine Fremdschicht gleichzeitig | Basis konsonant | Kontamination und Entspannung | 8–32 Takte | KF, AR, GS, TU | Erweiterung (Superpositionsregel) | N (Verfahren) / Q-STEIN |
| JG-E-016 | Phasendrift unabhängiger Perioden | Schichten mit Periodenlängen 5, 7, 11, 13 usw. laufen gegeneinander und treffen sich selten. | Periodenlängen teilerfremd; Rückkehr in Phase nach kgV zulässig, nicht erzwungen | zwei oder mehr periodische Schichten | lebendige Mechanik | 8–128 Takte | AR, KB, KF, GS | vorhanden (unabhängige Perioden) | I/E / Q-OMNI-R |

## 13. Musikalische Studien JG-S

Die Studien sind eigenständige mehrstimmige Konstruktionen zur Demonstration des Zusammenspiels der Vorlagen, keine einzuprogrammierenden Szenen und keine Filmmusik-Kopien. MIDI-Dateien in `JG_Studien_MIDI.zip`, alle Ereignisse in `JG_Studien_Ereignisse.csv`.

| ID | Titel | Takte | Tempo | XYZ | Rollen | Ereignisse | Datei |
|---|---|---|---|---|---|---|---|
| JG-S-001 | Kalte Isolation (Liegeton mit Halbtonhebung) | 32 | 58 | 0.10 / 0.10 / 0.40 | LF TU ST | 13 | `JG-S-001_Kalte_Isolation_Liegeton_mit_Halbtonhebung.mid` |
| JG-S-002 | Hoher Liegeton über wandernder Harmonie, leere Mitte | 32 | 60 | 0.60 / 0.15 / 0.30 | LF LB KB TU | 50 | `JG-S-002_Hoher_Liegeton_ueber_wandernder_Harmonie_leere_Mitte.mid` |
| JG-S-003 | Sakrale Ritualspannung | 32 | 64 | 0.10 / 0.70 / 0.20 | LF LB TU ST HM | 127 | `JG-S-003_Sakrale_Ritualspannung.mid` |
| JG-S-004 | Ritual-Zelle: Quarttransposition und Kompression | 24 | 70 | 0.05 / 0.60 / 0.50 | LF KF LB TU ST HM | 193 | `JG-S-004_Ritual_Zelle_Quarttransposition_und_Kompression.mid` |
| JG-S-005 | Fragiles Wiegenlied | 32 | 72 | 0.80 / 0.20 / 0.10 | LF LB TU HM | 112 | `JG-S-005_Fragiles_Wiegenlied.mid` |
| JG-S-006 | Wiegenlied-Kontamination | 32 | 72 | 0.60 / 0.30 / 0.50 | LF KF LB TU HM | 99 | `JG-S-006_Wiegenlied_Kontamination.mid` |
| JG-S-007 | Psychologisch ambivalente Lyrik | 24 | 66 | 0.50 / 0.30 / 0.40 | LF LB TU GS HM | 43 | `JG-S-007_Psychologisch_ambivalente_Lyrik.mid` |
| JG-S-008 | Asymmetrische Action-Ostinati | 32 | 116 | 0.40 / 0.90 / 0.90 | LF KF LB KB AR ST HM | 743 | `JG-S-008_Asymmetrische_Action_Ostinati.mid` |
| JG-S-009 | Kraft ohne Hektik: tiefe Orchesterbewegung | 24 | 68 | 0.20 / 0.90 / 0.20 | LF KF LB GS HM | 202 | `JG-S-009_Kraft_ohne_Hektik_tiefe_Orchesterbewegung.mid` |
| JG-S-010 | Einsame Melancholie über leerer Quinte | 32 | 54 | 0.50 / 0.05 / 0.10 | LF TU HM | 16 | `JG-S-010_Einsame_Melancholie_ueber_leerer_Quinte.mid` |
| JG-S-011 | Lyrisches Ganzton-Mollpendel ohne Hauptmelodie | 32 | 60 | 0.30 / 0.20 / 0.10 | LF LB GS | 72 | `JG-S-011_Lyrisches_Ganzton_Mollpendel_ohne_Hauptmelodie.mid` |
| JG-S-012 | Melancholischer Bogen mit Echo | 32 | 62 | 0.30 / 0.40 / 0.20 | LF LB GS HM | 107 | `JG-S-012_Melancholischer_Bogen_mit_Echo.mid` |
| JG-S-013 | Kosmische Weite | 32 | 60 | 0.90 / 0.70 / 0.20 | LF LB AR HM | 326 | `JG-S-013_Kosmische_Weite.mid` |
| JG-S-014 | Hexatonischer Zyklus mit Großterz-Echo | 36 | 58 | 0.70 / 0.40 / 0.40 | LF LB TU | 62 | `JG-S-014_Hexatonischer_Zyklus_mit_Grossterz_Echo.mid` |
| JG-S-015 | Patton-Kombinator: drei unabhängige Ideen | 48 | 92 | 0.30 / 0.60 / 0.50 | LF KB AR TU | 252 | `JG-S-015_Patton_Kombinator_drei_unabhaengige_Ideen.mid` |
| JG-S-016 | Minimaltextur bei XYZ 0/0/0 | 32 | 56 | 0.00 / 0.00 / 0.00 | LF LB TU | 12 | `JG-S-016_Minimaltextur_bei_XYZ_0_0_0.mid` |
| JG-S-017 | Halbton-Superposition: Paranoia | 32 | 84 | 0.10 / 0.50 / 0.70 | LF LB AR TU ST | 121 | `JG-S-017_Halbton_Superposition_Paranoia.mid` |
| JG-S-018 | Reihen-Ostinato mit Langzeit-Transpositionswanderung | 64 | 76 | 0.20 / 0.30 / 0.60 | LF LB AR TU | 861 | `JG-S-018_Reihen_Ostinato_mit_Langzeit_Transpositionswanderung.mid` |
| JG-S-019 | Additiver Cluster über Orgelpunkt | 24 | 60 | 0.10 / 0.40 / 0.70 | LF LB TU ST | 29 | `JG-S-019_Additiver_Cluster_ueber_Orgelpunkt.mid` |
| JG-S-020 | Leise mechanische Unruhe (Flüsterpuls) | 32 | 88 | 0.20 / 0.20 / 0.80 | LF LB AR TU | 477 | `JG-S-020_Leise_mechanische_Unruhe_Fluesterpuls.mid` |
| JG-S-021 | Hybrid: mechanischer Puls gegen nostalgische Harmonik | 32 | 96 | 0.50 / 0.50 / 0.70 | LF KB AR GS HM | 548 | `JG-S-021_Hybrid_mechanischer_Puls_gegen_nostalgische_Harmonik.mid` |
| JG-S-022 | Echo zwischen Rollen über Orgelpunkt | 32 | 72 | 0.20 / 0.40 / 0.50 | LF LB TU GS HM | 74 | `JG-S-022_Echo_zwischen_Rollen_ueber_Orgelpunkt.mid` |
| JG-S-023 | Langzeitstudie 128 Takte: dunkle psychologische Spannung | 128 | 66 | 0.20 / 0.30 / 0.40 | LF LB TU GS HM | 203 | `JG-S-023_Langzeitstudie_128_Takte_dunkle_psychologische_Spannung.mid` |
| JG-S-024 | Langzeitstudie 64 Takte: Heartstring-Lyrik | 64 | 64 | 0.60 / 0.20 / 0.20 | LF LB TU GS HM | 144 | `JG-S-024_Langzeitstudie_64_Takte_Heartstring_Lyrik.mid` |
| JG-S-025 | Langzeitstudie 128 Takte: mechanische Unruhe mit unabhängigen Perioden | 128 | 100 | 0.40 / 0.60 / 0.80 | LF KF LB KB AR TU | 1970 | `JG-S-025_Langzeitstudie_128_Takte_mechanische_Unruhe_mit_unabhaengige.mid` |
| JG-S-026 | Mystery-Topos i → ♭VI6 mit Tupfern | 24 | 62 | 0.40 / 0.20 / 0.30 | LF LB TU GS | 25 | `JG-S-026_Mystery_Topos_i_bVI6_mit_Tupfern.mid` |
| JG-S-027 | Kleinterzkette mit 11-Achtel-Bass (Hypothese Capricorn-Typ) | 32 | 108 | 0.20 / 0.80 / 0.90 | LF KF LB KB AR ST | 688 | `JG-S-027_Kleinterzkette_mit_11_Achtel_Bass_Hypothese_Capricorn_Typ.mid` |
| JG-S-028 | Tritonus-Oszillation mit Triolen-Echos | 24 | 80 | 0.30 / 0.60 / 0.80 | LF LB KB AR TU | 170 | `JG-S-028_Tritonus_Oszillation_mit_Triolen_Echos.mid` |
| JG-S-029 | Heartstring minimal: nur Fläche und Bass | 16 | 60 | 0.70 / 0.10 / 0.00 | LF LB | 25 | `JG-S-029_Heartstring_minimal_nur_Flaeche_und_Bass.mid` |
| JG-S-030 | Downstep-Lyrik | 24 | 66 | 0.60 / 0.40 / 0.20 | LF LB TU GS HM | 80 | `JG-S-030_Downstep_Lyrik.mid` |
| JG-S-031 | Liegeton Typ 4 mit Cello-artiger Linie | 24 | 60 | 0.40 / 0.20 / 0.40 | LF LB TU GS | 46 | `JG-S-031_Liegeton_Typ_4_mit_Cello_artiger_Linie.mid` |
| JG-S-032 | Dunkle Monumentalität | 32 | 60 | 0.00 / 1.00 / 0.20 | LF KF LB ST | 174 | `JG-S-032_Dunkle_Monumentalitaet.mid` |
| JG-S-033 | Eine einzige Rolle: Moll-Terzpaar-Pendel | 32 | 58 | 0.20 / 0.10 / 0.30 | LF | 49 | `JG-S-033_Eine_einzige_Rolle_Moll_Terzpaar_Pendel.mid` |
| JG-S-034 | Kontrastblöcke: Puls ↔ pulsloser Cluster | 48 | 100 | 0.30 / 0.60 / 0.60 | LF LB KB AR TU ST | 412 | `JG-S-034_Kontrastbloecke_Puls_pulsloser_Cluster.mid` |
| JG-S-035 | Helle, unruhige Bewegung (Mediant-Aufschluss mit Puls) | 24 | 112 | 0.90 / 0.90 / 0.80 | LF LB KB AR HM | 476 | `JG-S-035_Helle_unruhige_Bewegung_Mediant_Aufschluss_mit_Puls.mid` |
| JG-S-036 | Helle, unruhige Mystery (Ganztonschimmer mit Großterz-Echo) | 32 | 76 | 0.85 / 0.20 / 0.80 | LF LB AR TU GS | 251 | `JG-S-036_Helle_unruhige_Mystery_Ganztonschimmer_mit_Grossterz_Echo.mid` |

### JG-S-001 · Kalte Isolation (Liegeton mit Halbtonhebung)

- **Kategorie:** Reduzierte Science-Fiction-Bedrohung · **XYZ:** 0.10 / 0.10 / 0.40 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 58 BPM
- **Beschreibung:** Ein einzelner Mittellagen-Liegeton hebt sich in sehr großen Abständen; Einzelereignisse in Registerextremen; ein einziger Stich. Kein Bass, kein Puls, keine Melodie.
- **Aktive Rollen:** LF, TU, ST · **schweigende Rollen:** KF, LB, KB, AR, GS, HM
- **Verwendete Vorlagen:** JG-H-030, JG-TU-001, JG-TU-007, JG-TU-015, JG-TU-022
- T. 1–24: Liegeton A3 → B♭3 → B3 (je 8 Takte, JG-E-004 dreimal, dann Stopp).
- T. 25–32: Rückkehr auf A3 (JG-E-013).
- TU nur viermal in 32 Takten, ST einmal.

### JG-S-002 · Hoher Liegeton über wandernder Harmonie, leere Mitte

- **Kategorie:** Liegeton-Prolongation Typ 2 · **XYZ:** 0.60 / 0.15 / 0.30 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 60 BPM
- **Beschreibung:** F♯5 liegt über 30 Takte physisch durch, die Harmonie deutet ihn um; isolierte fallende Oktaven im Bass, große Lücken.
- **Aktive Rollen:** LF, LB, KB, TU · **schweigende Rollen:** KF, AR, ST, GS, HM
- **Verwendete Vorlagen:** JG-B-008, JG-H-028, JG-TU-001, JG-TU-002
- LF-Oberstimme F♯5 wird über alle Akkordwechsel gehalten (Note ohne Wiederanschlag).
- KB: JG-B-008 nur dreimal.

### JG-S-003 · Sakrale Ritualspannung

- **Kategorie:** Sakrale Ritualspannung · **XYZ:** 0.10 / 0.70 / 0.20 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 64 BPM
- **Beschreibung:** Phrygisches Pedalpendel, schwerer Ritualbass, monodische Linie; Tonwiederholungszellen und zwei Stiche.
- **Aktive Rollen:** LF, LB, TU, ST, HM · **schweigende Rollen:** KF, KB, AR, GS
- **Verwendete Vorlagen:** JG-B-003, JG-H-064, JG-M-009, JG-TU-006
- HM = JG-M-009 transponiert nach E-Phrygisch; zweiter Einsatz nur der Kopf (Fragment).

### JG-S-004 · Ritual-Zelle: Quarttransposition und Kompression

- **Kategorie:** Sakrale Ritualspannung · **XYZ:** 0.05 / 0.60 / 0.50 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 70 BPM
- **Beschreibung:** Bordun, Ritual-Stöße 2+3, Tonwiederholungszelle wandert eine Quarte höher und wird zuletzt komprimiert.
- **Aktive Rollen:** LF, KF, LB, TU, ST, HM · **schweigende Rollen:** KB, AR, GS
- **Verwendete Vorlagen:** JG-H-067, JG-M-032, JG-R-020, JG-TU-019
- JG-E-006 (Kompression) im letzten Einsatz: alle Werte halbiert.

### JG-S-005 · Fragiles Wiegenlied

- **Kategorie:** Fragile Wiegenlied-Harmonik · **XYZ:** 0.80 / 0.20 / 0.10 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 72 BPM
- **Beschreibung:** Schlichte konsonante Wiegenlied-Harmonik mit Melodie; am Ende nur Harmonie und ein Seufzer.
- **Aktive Rollen:** LF, LB, TU, HM · **schweigende Rollen:** KF, KB, AR, ST, GS
- **Verwendete Vorlagen:** JG-H-059, JG-M-002, JG-TU-004
- Geschützte Konsonanz: keine Fremdtöne.
- T. 25–32: HM schweigt (JG-E-008).

### JG-S-006 · Wiegenlied-Kontamination

- **Kategorie:** Fragile Wiegenlied-Harmonik · **XYZ:** 0.60 / 0.30 / 0.50 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 72 BPM
- **Beschreibung:** Wiegenlied und Fremdton-Wiegenlied wechseln; einmal erscheint eine Fremdquinte, zuletzt ein unaufgelöster Einzelton.
- **Aktive Rollen:** LF, KF, LB, TU, HM · **schweigende Rollen:** KB, AR, ST, GS
- **Verwendete Vorlagen:** JG-H-038, JG-H-039, JG-H-059, JG-M-002, JG-M-014, JG-TU-021
- Immer nur ein Fremdelement gleichzeitig (JG-P-006).
- T. 21–24: reduzierte Superposition (Fremdquinte G♭–D♭ über F, JG-H-038 transponiert).

### JG-S-007 · Psychologisch ambivalente Lyrik

- **Kategorie:** Psychologisch ambivalente lyrische Musik · **XYZ:** 0.50 / 0.30 / 0.40 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 66 BPM
- **Beschreibung:** Dur-Moll-Umfärbung mit liegender Quinte, ambivalente Melodie, Seufzer und eine offene Frage.
- **Aktive Rollen:** LF, LB, TU, GS, HM · **schweigende Rollen:** KF, KB, AR, ST
- **Verwendete Vorlagen:** JG-H-062, JG-M-004, JG-M-021, JG-TU-008

### JG-S-008 · Asymmetrische Action-Ostinati

- **Kategorie:** Asymmetrische Action-Ostinati · **XYZ:** 0.40 / 0.90 / 0.90 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 116 BPM
- **Beschreibung:** 7-Achtel-Bass, oktatonischer Sechzehntelpuls (Periode halber Takt), 3+3+2-Viertelakzente, Kleinterzkette; lange Melodie darüber.
- **Aktive Rollen:** LF, KF, LB, KB, AR, ST, HM · **schweigende Rollen:** TU, GS
- **Verwendete Vorlagen:** JG-B-011, JG-H-013, JG-M-026, JG-Q-006, JG-R-012
- KB-Periode 7 Achtel läuft ohne Neustart über alle Akkordwechsel.
- AR pausiert T. 29–30 (Rhythmusstopp, JG-E-009).

### JG-S-009 · Kraft ohne Hektik: tiefe Orchesterbewegung

- **Kategorie:** Kraftvolle tiefe Orchesterbewegung · **XYZ:** 0.20 / 0.90 / 0.20 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 68 BPM
- **Beschreibung:** Moll-Choral, tiefe Oktav-Gewichtsschicht in 3+3+2 Vierteln, tiefe Linie, langsame Ganztakt-Triolen.
- **Aktive Rollen:** LF, KF, LB, GS, HM · **schweigende Rollen:** KB, AR, TU, ST
- **Verwendete Vorlagen:** JG-B-025, JG-H-065, JG-M-017, JG-M-020, JG-R-019

### JG-S-010 · Einsame Melancholie über leerer Quinte

- **Kategorie:** Einsame, melancholische Musik · **XYZ:** 0.50 / 0.05 / 0.10 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 54 BPM
- **Beschreibung:** Extrem reduzierte Quinte mit kurzer None, weite Melodie mit langen Pausen, zwei späte Tupfer.
- **Aktive Rollen:** LF, TU, HM · **schweigende Rollen:** KF, LB, KB, AR, ST, GS
- **Verwendete Vorlagen:** JG-H-057, JG-M-024, JG-TU-001, JG-TU-017

### JG-S-011 · Lyrisches Ganzton-Mollpendel ohne Hauptmelodie

- **Kategorie:** Einsame, melancholische Musik · **XYZ:** 0.30 / 0.20 / 0.10 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 60 BPM
- **Beschreibung:** Fm(add9) ↔ E♭m(add9) mit gehaltener Oberstimme F, Bass, gelegentliche Seufzer; Bass zieht sich am Ende zurück.
- **Aktive Rollen:** LF, LB, GS · **schweigende Rollen:** KF, KB, AR, TU, ST, HM
- **Verwendete Vorlagen:** JG-H-042, JG-TU-004
- Keine HM; GS nur mit Seufzern (JG-TU-004 in Rolle GS).
- Oberstimme F5 liegt T. 1–24 ohne Wiederanschlag; ab T. 25 ohne Bass neu angeschlagen (Reduktion).

### JG-S-012 · Melancholischer Bogen mit Echo

- **Kategorie:** Einsame, melancholische Musik · **XYZ:** 0.30 / 0.40 / 0.20 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 62 BPM
- **Beschreibung:** Ganzton-Mollpendel mit Gegenbewegung, gesangliche Melodie zweimal, dazwischen ein Echo der Kopftöne in der Gegenstimme.
- **Aktive Rollen:** LF, LB, GS, HM · **schweigende Rollen:** KF, KB, AR, TU, ST
- **Verwendete Vorlagen:** JG-H-041, JG-M-001
- T. 13–14: GS antwortet mit den ersten fünf Tönen eine Oktave tiefer (JG-E-011).

### JG-S-013 · Kosmische Weite

- **Kategorie:** Weite, erhebende Science-Fiction-Harmonik · **XYZ:** 0.90 / 0.70 / 0.20 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 60 BPM
- **Beschreibung:** Großterzkreis der Durklänge, weites maj9-Arpeggio mit 6-Achtel-Periode (Hemiole), weite Melodie zweimal.
- **Aktive Rollen:** LF, LB, AR, HM · **schweigende Rollen:** KF, KB, TU, ST, GS
- **Verwendete Vorlagen:** JG-B-007, JG-H-024, JG-M-008, JG-Q-019
- Lokaler Tonvorrat: lydisch je Klang (Mediant-Planing), damit None und große Septime des Arpeggios autorisiert sind.

### JG-S-014 · Hexatonischer Zyklus mit Großterz-Echo

- **Kategorie:** Weite, erhebende Science-Fiction-Harmonik · **XYZ:** 0.70 / 0.40 / 0.40 (während der gesamten Studie unverändert) · **Länge:** 36 Takte bei 58 BPM
- **Beschreibung:** Sechsklang-PL-Zyklus (je ein Ton wandert), darüber vereinzelt das diminuierte Großterz-Echo.
- **Aktive Rollen:** LF, LB, TU · **schweigende Rollen:** KF, KB, AR, ST, GS, HM
- **Verwendete Vorlagen:** JG-H-005, JG-TU-010

### JG-S-015 · Patton-Kombinator: drei unabhängige Ideen

- **Kategorie:** Kontrastierende unabhängige Schichten · **XYZ:** 0.30 / 0.60 / 0.50 (während der gesamten Studie unverändert) · **Länge:** 48 Takte bei 92 BPM
- **Beschreibung:** Choral (B), Moll-Septakkord-Echozelle einen Halbton über der Choraltonart (A) und schreitende Bassfigur (C) erscheinen einzeln, paarweise und zusammen.
- **Aktive Rollen:** LF, KB, AR, TU · **schweigende Rollen:** KF, LB, ST, GS, HM
- **Verwendete Vorlagen:** JG-B-009, JG-H-065, JG-Q-001
- Rotation (JG-E-012): B | B+A | A | C | B+C | A+B | A+C | A+B+C, je 6 Takte.
- Idee A: Moll-Septakkord auf E♭ über D-Äolisch = autorisierte Halbton-Fremdschicht (U).
- Echo von Idee A in TU: Diminution, Oktave höher.

### JG-S-016 · Minimaltextur bei XYZ 0/0/0

- **Kategorie:** Extrem sparsame Tupfer und Einzelereignisse · **XYZ:** 0.00 / 0.00 / 0.00 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 56 BPM
- **Beschreibung:** Leise Quinte, leiser Orgelpunkt, ein einziges Ereignis in 32 Takten.
- **Aktive Rollen:** LF, LB, TU · **schweigende Rollen:** KF, KB, AR, ST, GS, HM
- **Verwendete Vorlagen:** JG-B-001, JG-H-057, JG-TU-002

### JG-S-017 · Halbton-Superposition: Paranoia

- **Kategorie:** Kontrastierende unabhängige Schichten · **XYZ:** 0.10 / 0.50 / 0.70 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 84 BPM
- **Beschreibung:** E♭-Dur-Basis bleibt konsonant; ein Em7-Arpeggio als Fremdschicht wird ein- und ausgeblendet; Echos auf dem Gemeinsamton.
- **Aktive Rollen:** LF, LB, AR, TU, ST · **schweigende Rollen:** KF, KB, GS, HM
- **Verwendete Vorlagen:** JG-H-034, JG-Q-022, JG-TU-003, JG-TU-007
- Fremdschicht ein (T. 9–24), aus (T. 25–28), wieder ein (T. 29–32) – JG-E-015.
- Echos auf G (gemeinsamer Ton beider Schichten).

### JG-S-018 · Reihen-Ostinato mit Langzeit-Transpositionswanderung

- **Kategorie:** Kontrastierende unabhängige Schichten · **XYZ:** 0.20 / 0.30 / 0.60 (während der gesamten Studie unverändert) · **Länge:** 64 Takte bei 76 BPM
- **Beschreibung:** Reihe A als Sechzehntel-Ostinato (Periode 3 Viertel) unter Liegeklängen aus Reihensegmenten; nach einer Lücke kehrt das Ostinato einen Halbton höher zurück.
- **Aktive Rollen:** LF, LB, AR, TU · **schweigende Rollen:** KF, KB, ST, GS, HM
- **Verwendete Vorlagen:** JG-B-024, JG-H-070, JG-H-071, JG-Q-003, JG-Q-004, JG-TU-001, JG-TU-015
- JG-E-003: P0 (T. 1–24) → Lücke (T. 25–32, nur zwei Tupfer) → P1 (T. 33–56) → P1 in Achteln mit Atempause (T. 57–64).
- Liegeklänge aus Reihe-A-Segmenten (JG-H-070/-071), im zweiten Teil ebenfalls um +1 transponiert.

### JG-S-019 · Additiver Cluster über Orgelpunkt

- **Kategorie:** Extrem sparsame Tupfer und Einzelereignisse · **XYZ:** 0.10 / 0.40 / 0.70 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 60 BPM
- **Beschreibung:** Ganztonpaare bauen einen Sekundcluster auf; er wird ausgedünnt und neu aufgebaut; zwei Stiche.
- **Aktive Rollen:** LF, LB, TU, ST · **schweigende Rollen:** KF, KB, AR, GS, HM
- **Verwendete Vorlagen:** JG-B-001, JG-H-046, JG-TU-012
- Bereits erklungene Clustertöne bleiben physisch liegen (JG-P-017).
- Keine Triller-Imitation.

### JG-S-020 · Leise mechanische Unruhe (Flüsterpuls)

- **Kategorie:** Mechanische Unruhe · **XYZ:** 0.20 / 0.20 / 0.80 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 88 BPM
- **Beschreibung:** Verminderter Septakkord mit wechselnder Bassdeutung, darüber ein leiser Tonwiederholungspuls mit 3+3+3+3+4-Akzent; vereinzelte Kleinterz-Tupfer.
- **Aktive Rollen:** LF, LB, AR, TU · **schweigende Rollen:** KF, KB, ST, GS, HM
- **Verwendete Vorlagen:** JG-H-012, JG-Q-011, JG-TU-013

### JG-S-021 · Hybrid: mechanischer Puls gegen nostalgische Harmonik

- **Kategorie:** Mechanische Unruhe · **XYZ:** 0.50 / 0.50 / 0.70 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 96 BPM
- **Beschreibung:** Tick-Tack-Puls (F/E) und Bass mit vertauschtem Backbeat laufen unabhängig unter einem m9/maj7♯11-Pendel; Gegenstimme und Melodie wechseln sich ab.
- **Aktive Rollen:** LF, KB, AR, GS, HM · **schweigende Rollen:** KF, LB, TU, ST
- **Verwendete Vorlagen:** JG-B-022, JG-H-055, JG-M-012, JG-M-013, JG-Q-010

### JG-S-022 · Echo zwischen Rollen über Orgelpunkt

- **Kategorie:** Kontrastierende unabhängige Schichten · **XYZ:** 0.20 / 0.40 / 0.50 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 72 BPM
- **Beschreibung:** Keimzelle mit additiver Enthüllung in HM, ausgeschriebene Echos in GS (Oktave tiefer) und TU (Großterz-Diminution).
- **Aktive Rollen:** LF, LB, TU, GS, HM · **schweigende Rollen:** KF, KB, AR, ST
- **Verwendete Vorlagen:** JG-H-026, JG-M-006, JG-TU-007
- Echo 1: Oktave tiefer, +3 Achtel; Echo 2: Diminution, +4 Halbtöne (+Oktave), +1 Takt (JG-P-007).

### JG-S-023 · Langzeitstudie 128 Takte: dunkle psychologische Spannung

- **Kategorie:** Langzeitentwicklung bei unveränderter XYZ-Position · **XYZ:** 0.20 / 0.30 / 0.40 (während der gesamten Studie unverändert) · **Länge:** 128 Takte bei 66 BPM
- **Beschreibung:** Unveränderte XYZ-Position über 128 Takte: Pedal-Pendel, Pendel mit Bassbewegung, Reduktion, Melodie, Umfärbung im Kleinterzfeld, Rückkehr, Stasis, Verschmelzung, Ausklang – ohne Steigerung.
- **Aktive Rollen:** LF, LB, TU, GS, HM · **schweigende Rollen:** KF, KB, AR, ST
- **Verwendete Vorlagen:** JG-B-001, JG-H-001, JG-H-002, JG-H-014, JG-H-031, JG-H-057, JG-M-015, JG-TU-002, JG-TU-007, JG-TU-016, JG-TU-020, JG-TU-021
- T. 1–16 Zustand Z1 (Pedal + G1-Pedallesart) | 17–32 G1 mit Bassbewegung, Seufzer | 33–40 Reduktion (JG-H-031) | 41–56 HM JG-M-015, danach Erinnerungsfragment
- 57–72 Umfärbung: Kleinterzfeld (JG-H-014 +2), Fragmente | 73–88 Rückkehr zu Z1 (JG-E-013) | 89–104 Stasis (JG-E-014) | 105–120 Verschmelzung Pendel + Motivkopf + Echo (JG-E-010)
- 121–128 Ausklang auf leerer Quinte. Keine Phase ist dichter oder lauter als die erste.

### JG-S-024 · Langzeitstudie 64 Takte: Heartstring-Lyrik

- **Kategorie:** Langzeitentwicklung bei unveränderter XYZ-Position · **XYZ:** 0.60 / 0.20 / 0.20 (während der gesamten Studie unverändert) · **Länge:** 64 Takte bei 64 BPM
- **Beschreibung:** Heartstring-Blöcke im Wechsel, Melodie zweimal, Seufzer, ♭6-Tupfer; die letzten 16 Takte mixolydische Ruhe mit Erinnerungsfragment.
- **Aktive Rollen:** LF, LB, TU, GS, HM · **schweigende Rollen:** KF, KB, AR, ST
- **Verwendete Vorlagen:** JG-H-043, JG-H-051, JG-H-052, JG-M-004, JG-M-011, JG-TU-018
- Blöcke H-051/H-052 viermal; H-043 (T. 49–64) als ruhige Stasis; Erinnerungsfragment der HM in T. 53.

### JG-S-025 · Langzeitstudie 128 Takte: mechanische Unruhe mit unabhängigen Perioden

- **Kategorie:** Langzeitentwicklung bei unveränderter XYZ-Position · **XYZ:** 0.40 / 0.60 / 0.80 (während der gesamten Studie unverändert) · **Länge:** 128 Takte bei 100 BPM
- **Beschreibung:** Kleinterz- und Dominantseptketten; Bass- und Pulsschichten mit Perioden 7, 5, 11 Achtel und 5 Sechzehntel laufen gegeneinander; Blockstopp, Reduktion, Rückkehr.
- **Aktive Rollen:** LF, KF, LB, KB, AR, TU · **schweigende Rollen:** ST, GS, HM
- **Verwendete Vorlagen:** JG-B-011, JG-B-012, JG-B-013, JG-H-012, JG-H-013, JG-H-015, JG-Q-006, JG-Q-007, JG-Q-011, JG-Q-014, JG-R-029, JG-TU-005
- 1–16 KB 7/8 | 17–32 + AR oktatonisch | 33–40 Blockstopp (nur LF, ein Tupfer) | 41–64 Dominantseptkette, KB 11/8, AR vermindert, KF-Antizipationen
- 65–80 KB 5/8 + AR 5/16 | 81–96 Reduktion: verminderter Klang + Flüsterpuls | 97–128 Rückkehr, KB endet T. 120, AR allein bis zum Schluss.

### JG-S-026 · Mystery-Topos i → ♭VI6 mit Tupfern

- **Kategorie:** Psychologisch ambivalente lyrische Musik · **XYZ:** 0.40 / 0.20 / 0.30 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 62 BPM
- **Beschreibung:** Mystery-Pedal über A, Glockenquarten, ein Seufzerpaar, ein hoher Einzelton.
- **Aktive Rollen:** LF, LB, TU, GS · **schweigende Rollen:** KF, KB, AR, ST, HM
- **Verwendete Vorlagen:** JG-H-050, JG-M-004, JG-TU-001, JG-TU-017

### JG-S-027 · Kleinterzkette mit 11-Achtel-Bass (Hypothese Capricorn-Typ)

- **Kategorie:** Asymmetrische Action-Ostinati · **XYZ:** 0.20 / 0.80 / 0.90 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 108 BPM
- **Beschreibung:** Steigende Mollkleinterzkette, stampfender 11-Achtel-Bass, Sechzehntelpuls 3+3+3+3+4, ab Takt 17 gruppierte Akkordstöße.
- **Aktive Rollen:** LF, KF, LB, KB, AR, ST · **schweigende Rollen:** TU, GS, HM
- **Verwendete Vorlagen:** JG-B-013, JG-H-014, JG-R-001, JG-R-005
- KB-Periode 11 Achtel ist Hypothese (H) auf Basis einer Fanrezension.

### JG-S-028 · Tritonus-Oszillation mit Triolen-Echos

- **Kategorie:** Asymmetrische Action-Ostinati · **XYZ:** 0.30 / 0.60 / 0.80 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 80 BPM
- **Beschreibung:** C7 ↔ F♯7 mit gehaltenen Gemeinsamtönen, dann C7 ↔ F♯ø7; Echo-Paare und Triolen-Echos auf den Gemeinsamtönen; synkopischer Bass.
- **Aktive Rollen:** LF, LB, KB, AR, TU · **schweigende Rollen:** KF, ST, GS, HM
- **Verwendete Vorlagen:** JG-B-020, JG-H-008, JG-H-010, JG-R-017, JG-TU-007
- Echo-Töne E bzw. C sind in beiden Klängen des jeweiligen Paares Gemeinsamtöne (G2a/G2c).

### JG-S-029 · Heartstring minimal: nur Fläche und Bass

- **Kategorie:** Psychologisch ambivalente lyrische Musik · **XYZ:** 0.70 / 0.10 / 0.00 (während der gesamten Studie unverändert) · **Länge:** 16 Takte bei 60 BPM
- **Beschreibung:** Zwei Rollen genügen: IV–iv–I und I–iv6–I mit liegender Oberstimme.
- **Aktive Rollen:** LF, LB · **schweigende Rollen:** KF, KB, AR, TU, ST, GS, HM
- **Verwendete Vorlagen:** JG-H-051, JG-H-052

### JG-S-030 · Downstep-Lyrik

- **Kategorie:** Psychologisch ambivalente lyrische Musik · **XYZ:** 0.60 / 0.40 / 0.20 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 66 BPM
- **Beschreibung:** Modulation einen Ganzton tiefer mit Melodie; danach mixolydische Ruhe in B♭ und ein Seufzer; Wiederholung.
- **Aktive Rollen:** LF, LB, TU, GS, HM · **schweigende Rollen:** KF, KB, AR, ST
- **Verwendete Vorlagen:** JG-H-043, JG-H-053, JG-M-030, JG-TU-004
- Zweiter Durchgang: Melodie eine Oktave tiefer in der Gegenstimme (Rollenwanderung).

### JG-S-031 · Liegeton Typ 4 mit Cello-artiger Linie

- **Kategorie:** Einsame, melancholische Musik · **XYZ:** 0.40 / 0.20 / 0.40 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 60 BPM
- **Beschreibung:** G♯4 liegt über Am(maj7) → C+ → E; eine tiefe Linie endet zweimal auf G♯3; vereinzelte Quarttupfer.
- **Aktive Rollen:** LF, LB, TU, GS · **schweigende Rollen:** KF, KB, AR, ST, HM
- **Verwendete Vorlagen:** JG-H-032, JG-M-031, JG-TU-017

### JG-S-032 · Dunkle Monumentalität

- **Kategorie:** Kraftvolle tiefe Orchesterbewegung · **XYZ:** 0.00 / 1.00 / 0.20 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 60 BPM
- **Beschreibung:** Moll-Mediante i–♭vi–i, tragische Kadenz mit neapolitanischem Klang, schwere 3+3+2-Viertelstöße, seltene Stiche.
- **Aktive Rollen:** LF, KF, LB, ST · **schweigende Rollen:** KB, AR, TU, GS, HM
- **Verwendete Vorlagen:** JG-H-061, JG-H-075, JG-R-012

### JG-S-033 · Eine einzige Rolle: Moll-Terzpaar-Pendel

- **Kategorie:** Extrem sparsame Tupfer und Einzelereignisse · **XYZ:** 0.20 / 0.10 / 0.30 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 58 BPM
- **Beschreibung:** Nur LF (inklusive Basston): Dm ↔ F♯m mit gehaltenem A. Funktioniert unter Dialog als vollständige Musik.
- **Aktive Rollen:** LF · **schweigende Rollen:** KF, LB, KB, AR, TU, ST, GS, HM
- **Verwendete Vorlagen:** JG-H-001

### JG-S-034 · Kontrastblöcke: Puls ↔ pulsloser Cluster

- **Kategorie:** Kontrastierende unabhängige Schichten · **XYZ:** 0.30 / 0.60 / 0.60 (während der gesamten Studie unverändert) · **Länge:** 48 Takte bei 100 BPM
- **Beschreibung:** Pulsblöcke (Dominantseptkette, 7-Achtel-Bass, verminderte Triolen) wechseln hart mit pulslosen Clusterblöcken; jeder Clusterblock anders.
- **Aktive Rollen:** LF, LB, KB, AR, TU, ST · **schweigende Rollen:** KF, GS, HM
- **Verwendete Vorlagen:** JG-B-011, JG-H-015, JG-H-046, JG-H-047, JG-H-048, JG-Q-014, JG-TU-001
- Blockwechsel JG-E-009 ohne Überleitung; drei verschiedene pulslose Blöcke (diatonisch, Ganztonpaare, tiefer Halbtoncluster).

### JG-S-035 · Helle, unruhige Bewegung (Mediant-Aufschluss mit Puls)

- **Kategorie:** Weite, erhebende Science-Fiction-Harmonik · **XYZ:** 0.90 / 0.90 / 0.80 (während der gesamten Studie unverändert) · **Länge:** 24 Takte bei 112 BPM
- **Beschreibung:** Großterz-Mediante C ↔ E mit gehaltener Spitze, Akkordton-Sechzehntel mit 3+3+3+3+4-Akzent, 2+3+3-Bass, aufsteigende Melodie.
- **Aktive Rollen:** LF, LB, KB, AR, HM · **schweigende Rollen:** KF, TU, ST, GS
- **Verwendete Vorlagen:** JG-B-010, JG-H-020, JG-M-028, JG-R-005
- Hell heißt hier „licht und weit“, nicht fröhlich; Unruhe entsteht aus der Akzentmaske, nicht aus Dissonanz.

### JG-S-036 · Helle, unruhige Mystery (Ganztonschimmer mit Großterz-Echo)

- **Kategorie:** Weite, erhebende Science-Fiction-Harmonik · **XYZ:** 0.85 / 0.20 / 0.80 (während der gesamten Studie unverändert) · **Länge:** 32 Takte bei 76 BPM
- **Beschreibung:** Übermäßige Dreiklänge über liegendem C, leiser Ganzton-Puls mit eigener Periode, später eine helle Großterzkette; Großterz-Echos in TU.
- **Aktive Rollen:** LF, LB, AR, TU, GS · **schweigende Rollen:** KF, KB, ST, HM
- **Verwendete Vorlagen:** JG-H-076, JG-H-077, JG-M-028, JG-Q-013, JG-TU-007
- T. 1–16 Ganztonschimmer (JG-H-077) mit leisem Ganzton-Puls (6-Achtel-Periode); T. 17–28 helle Großterzkette (JG-H-076, 6-Viertel-Periode gegen den Takt); T. 29–32 Rückkehr.
- TU-Echos auf G♯ (Akkordton von C+, Ganztonton über D+/C).

## 14. XYZ-Abdeckung

| Ecke | Goldsmith-Zustand | passende Harmonievorlagen | passende Rhythmus/Figur | nächstliegende Studien |
|---|---|---|---|---|
| dunkel · zurückhaltend · stabil | kalte Stasis, Liegeton, Minimaltextur | JG-H-001, JG-H-040, JG-H-041, JG-H-066, JG-H-067 | JG-R-023, JG-R-024 | JG-S-016 (0.00), JG-S-011 (0.37), JG-S-033 (0.37) |
| dunkel · zurückhaltend · unruhig | latente Paranoia, Flüsterpuls, Einzelereignisse | JG-H-009, JG-H-046 | JG-R-028, JG-R-034, JG-Q-003, JG-Q-011 | JG-S-020 (0.35), JG-S-019 (0.51), JG-S-018 (0.54) |
| dunkel · kraftvoll · stabil | Ritualmacht, dunkle Monumentalität | JG-H-061, JG-H-063, JG-H-064, JG-H-065, JG-H-075 | JG-R-012, JG-R-019, JG-R-020, JG-R-031, JG-R-036 | JG-S-032 (0.20), JG-S-009 (0.30), JG-S-003 (0.37) |
| dunkel · kraftvoll · unruhig | akute Bedrohung, asymmetrische Ostinati | JG-H-015, JG-H-034 | JG-R-002, JG-R-005, JG-R-006, JG-R-007, JG-R-008, JG-R-009, JG-R-014, JG-R-025 …(20) | JG-S-027 (0.30), JG-S-008 (0.42), JG-S-028 (0.54) |
| hell · zurückhaltend · stabil | Wiegenlied, lyrische Ruhe, Heartstring | JG-H-019, JG-H-021, JG-H-025, JG-H-028, JG-H-033, JG-H-043, JG-H-051, JG-H-052, JG-H-059, JG-H-068 | JG-R-023, JG-R-024, JG-Q-019 | JG-S-005 (0.30), JG-S-029 (0.32), JG-S-024 (0.49) |
| hell · zurückhaltend · unruhig | helle, unruhige Mystery, Mediant-Echo | JG-H-077 | JG-R-028, JG-R-034, JG-Q-011 | JG-S-036 (0.32), JG-S-006 (0.71), JG-S-021 (0.77) |
| hell · kraftvoll · stabil | kosmische Weite, Erhabenheit | JG-H-020, JG-H-024 | JG-R-012, JG-R-019, JG-R-031, JG-R-036 | JG-S-013 (0.37), JG-S-030 (0.75), JG-S-014 (0.78) |
| hell · kraftvoll · unruhig | helle Bewegung, Mediantik mit Puls | JG-H-018, JG-H-076 | JG-R-002, JG-R-005, JG-R-006, JG-R-007, JG-R-008, JG-R-014, JG-R-026, JG-R-027 …(13) | JG-S-035 (0.24), JG-S-008 (0.62), JG-S-025 (0.75) |

Abstand in Klammern = euklidischer Abstand der Studien-XYZ zur Ecke. Die Zuordnung bestimmt nur Eignung; Intensität wird nicht mit Notendichte und Unruhe nicht mit Dissonanz gleichgesetzt (z. B. JG-S-009: Y 0,9 bei Z 0,2 mit langsamer Asymmetrie; JG-S-020: Z 0,8 bei Y 0,2 mit leisem Akzentpuls).

**Leitsätze für Zwischenbereiche:** X wählt Tonvorrat und Gemeinsamtonverhalten (Reihe/Cluster → oktatonisch/hexatonisch → modal → mediantisch-diatonisch/Heartstring), nicht nur Dur/Moll oder Register. Y steuert Klangfülle, Registerbreite, Bassgewicht und Anzahl gleichzeitig kombinierter Ideen, nicht nur Velocity. Z steuert Unregelmäßigkeit: Akzentmasken, Periodenkonflikte, Ereignisse außerhalb des Rasters, Wahrscheinlichkeit von Fremdschichten – nicht Tempo oder Dichte.

## 15. Kennzeichnung neuer Engine-Anforderungen

Die Bibliothek setzt keine zweite Engine voraus. Benötigt werden Erweiterungen des gemeinsamen Kerns; die vollständige Einstufung steht in `JG_Qualitaetspruefung.md`, Abschnitt „Umsetzbarkeit“. Kurzfassung der neuen oder erweiterten Fähigkeiten:

- **ERW-1 Autorisierungsdeklaration:** Tonklassen-Autorisierungen (F/U) mit Grund und Zeitspanne als Teil des harmonischen Kontexts; von Drone, Liegeton, Fremdschicht und Cluster automatisch gesetzt.
- **ERW-2 Superpositionsregel:** Fremdschicht mit festem Abstand (±1 Halbton, große Terz) zur Basisschicht, als Ganzes ein-/ausblendbar.
- **ERW-3 Akzentmasken:** Rhythmusvorlagen mit Periodenlänge, Gruppierung und Velocity-Maske unabhängig von der Taktlänge (Erweiterung der vorhandenen unabhängigen Perioden).
- **ERW-4 Echo-Transformationen:** Echo in andere Rolle mit Verzögerung, Oktave, Diminution, Großterz-Transposition, Fragment oder Ausbleiben; harmonische Gültigkeitsprüfung der verzögerten Töne.
- **NEU-1 Reihenordnung:** Geordnete Tonfolge als Identität (keine Permutation) mit Langzeit-Transpositionsparameter, der nur nach Pause/Ausdünnung wirksam wird.
- **NEU-2 Additive Einsatzstaffelung:** Klang wird Ton für Ton aufgebaut; bereits erklungene Töne bleiben physisch liegen.
- **NEU-3 Seltene Liegetonhebung:** Einmaliges, nicht periodisches Halbton-Ereignis eines Liegetons (LF/GS/LB).
- **ERW-5 Zustandsgedächtnis:** Speicherung früherer Gesamtzustände für Rückkehr (JG-E-013) und Verschmelzung (JG-E-010).

## 16. Quellen-IDs

| ID | Quelle | Status | Inhalt für die Bibliothek |
|---|---|---|---|
| Q-STEIN | Michael Bryan Stein: Three Distinct Approaches to Scoring a War Film (Patton, Saving Private Ryan, 1917). Diss. UCLA 2021, eScholarship. | teilweise eingesehen (bis ca. S. 28) | Moll-Septakkord-Echomotiv über Dur-Choral im Halbtonabstand, Krebs, ausgeschriebenes Echo zwischen Gruppen mit Diminution und Großterz-Transposition, Ganzton-Trillercluster, 6/8→2/4, additive Instrumentation, Choral als Cantus firmus |
| Q-FAIR | Elizabeth Fairweather: Jerry Goldsmith and the Sonification of the Monstrous-Feminine in his Science Fiction Scores. Divergence Press 2014, DOI 10.5920/divp.2014.25. | weitgehend eingesehen (Text bricht im Alien-Teil ab) | Liegetöne (hoch, Mittellage mit Halbtonhebung), isolierte Oktaven, unregelmäßige Impulse, Moll-Ganztonpendel, Kleinterz-Dur/Moll-Folge (Total Recall), Halbtonrückung Moll→Dur, additive Cluster, Rhythmusstopp |
| Q-RICH | Mark Richards: Film Music Themes: Analysis and Corpus Study. Music Theory Online 22.1 (2016). | Ausschnitte | Under Fire: zwei Ideen über derselben tonikaprolongierenden Pedalprogression |
| Q-MINN | Jonathan Minnick: Distant Ecologies (Diss. UC Davis 2022), Goldsmith-Kapitel. | Suchausschnitte / Zusammenfassung | Planet of the Apes: P-0 als Klavier-Ostinato, Rückkehr auf P-1 nach Pause, Zellauswahl aus der Matrix |
| Q-GASSI | Vincent Paul Gassi: Doktorarbeit York University 2019 zu Planet of the Apes. | Abstract | Tonreihen und Permutationen durch die gesamte Partitur |
| Q-INDR | Indrawan/Julio/Van Ness: Analyse von „Ave Satani“, Resital (ISI Yogyakarta) 2024. | teilweise eingesehen; kleinere Fachzeitschrift, eigene Transkription | Zweiton- plus Dreitonfigur auf einer Tonhöhe, Quarttransposition, Kompression auf einen Takt, Tritonus- und Sekundreibungen |
| Q-SCHN | Schneller/Motazedian: Tugging at Heartstrings: Bittersweet Harmonies in the Classic Hollywood Love Theme. Journal of Film Music 10.2 (2022), S. 7–48. | Abstract, Literaturliste, Suchausschnitt | Heartstring-Schema (♭6-Färbung der Durtonika), Downstep-Modulation; Goldsmith-Beispiel (The Prize, Basic Instinct) |
| Q-SCHW | Daniel Schweiger: A Conversation with Jerry Goldsmith. Soundtrack Magazine 11/42 (1992). | vollständig eingesehen (Grundlagenrecherche) | Basic Instinct zu 90 % unter Dialog, „erotic and evil“, Elektronik nicht als Imitation |
| Q-LEHM-S | Frank Lehman: Hollywood Harmony (OUP 2018), Kernthesen zu Oktatonik, Dm↔F♯m, Kleinterzzyklen, Dorisch-Wechsel. | Sekundärzitat, rechtmäßig NICHT verifiziert | nur über nicht autorisierte Kopien auffindbar gewesen; daher kein N-Status |
| Q-LEHM-V | Frank Lehman: Hollywood Harmony, offizielle Verlagsvorschau (S. i–13) und Inhaltsverzeichnis. | vollständig eingesehen (nur Vorschau) | i→♭VI6-Mystery-Topos (allgemein), Rückgang der Septakkorde nach der Studioära, Lage der Goldsmith-Passagen |
| Q-HEINE | Erik Heine: Rezension zu Lehman, Journal of Film Music 7(2), 2019, S. 54–56, DOI 10.1558/jfm.38981. | Sekundärzitat | Escape from the Planet of the Apes: Oktatonik und Polyrhythmik ähnlich Strawinskys Sinfonie in drei Sätzen |
| Q-MURPHY-S | Scott Murphy (über Lehman referiert): Star Trek TMP-Liebesthema, chromatische Medianten. | Sekundärzitat | Mediantik als Staunen-Topos |
| Q-OMNI | Omni Music Publishing: Jerry Goldsmith – Total Recall, Full Orchestral Score (321 S., transkribiert von Tim Rodier), Produktseite. | Produktseite vollständig; Partitur nicht eingesehen | Partitur rechtmäßig erhältlich; Rezension nennt „pantriadic chromaticism“ |
| Q-OMNI-R | Verifizierte Käuferrezensionen auf der Omni-Produktseite (Total Recall). | eingesehen; Rezensionen | ungerade Taktarten tatsächlich notiert; mehrere unterschiedliche Ostinati unter langen Melodien |
| Q-CAIRNS | Cairns: Analyse des „switched backbeat“, Music Theory Online 28.1 (Hoosiers-Cues 2m1, 7m2). | Suchausschnitt | vertauschter Backbeat als dramaturgisches Zeichen |
| Q-JGO-C1 | Jerry Goldsmith Online: Rezension Capricorn One. | Fanrezension, Suchausschnitt | „11/8 oder 3/4 + 5/8“, stampfende Basslinie (nur Hypothese H) |
| Q-ASK | askwillonline: Analyse „The Hunt“ (Planet of the Apes). | Fananalyse, Suchausschnitt | Taktwechsel 3→4, Ostinato um zwei Töne erweitert, drei gegeneinander synkopierte Ostinati |
| Q-HOLLOW | Rezensionen Hollow Man (FSM, Renovatio, Movie Wave). | Rezensionen | wiederkehrender „flüsternder Synthesizer-Puls“, pulsierende Streicher |
| Q-RUNAWAY-R | Rezensionen und Credits Runaway (AllMusic, Filmtracks, Varèse-Deluxe-Credits); Keyboard-Interview Tom Darter 1985 nur bibliografisch. | Rezensionen; Primärinterview nicht eingesehen | rein elektronisch, orchestrales Denken im elektronischen Medium |
| Q-RH | Rezensionen und Produktionsangaben The Russia House. | Rezensionen | Jazz-Lyrik gegen elektronische Pulse |
| Q-CRICH | Michael Crichton, Coma-Liner-Notes (zitiert bei FilmFanatic.org, 2015). | Sekundärzitat | erste Filmstunde ohne Partiturmusik |
| Q-OCALL | John O'Callaghan: Simians and Serialism (2015, erweiterte 2. Aufl. 2020). | Abstract | Serialismus in Planet of the Apes |
| Q-MCG | McGinney: Dissertation University of North Texas 2009 (Logan's Run). | Ausschnitte | Synthesizerpassagen im Kontrast zu Orchesterpassagen |
| Q-LEHM-MTO | Frank Lehman: Hollywood Cadences. Music Theory Online 19.4 (2013). | Suchausschnitt | Mediant-Kadenzformel aus blues-inspiriertem Idiom (Love Field) |
| Q-REZ | Sammelposten Rezensionen (Filmtracks, MovieMusicUK, Movie Wave, mfiles u. a.) zu Poltergeist, Alien, Magic, The Other, Omen, Basic Instinct, Total Recall. | ergänzend, als Rezensionen gekennzeichnet | Höreindrücke Dritter, nie alleinige Grundlage einer N-Einstufung |

*Ende des Vokabulars.*
