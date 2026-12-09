# Begrenzter musikalischer Folgeauftrag – vorhandene Sätze verfeinern

## Ziel und verbindliche Grenze

Dieser Text ist ein vorbereiteter Forschungsauftrag für eine spätere ausdrückliche Beauftragung. Er wurde nicht an einen externen Dienst gesendet. Ausgang: unveränderte STROMSCORE5.0-P2-Runtime97f5f0f, kanonische P1-Daten und dieser Quality Audit.

**Keine neue Harmonie-/Rhythmus-/Motivsammlung erfinden.** Keine Filmmusikthemen transkribieren. Keine neuen Instrumentengruppen, Tremoli, Glissandi, automatischen Sample-Swells oder große Enginefunktionen planen. Keine neuen XY-Sperren, Wartezeiten oder Pflichtaktivitätsquoten. Nur konkrete Satz-/Phrasierungsinformationen der bestehenden Quellen prüfen und ergänzen.

Die belegten RISS-Ausführungsfehler A01/A02 sind Programmfehler. Sie sind nicht durch veränderte Vorlagen, leisere Akzente oder vorgeschriebene Pausen zu kompensieren.

## Bereitzustellende Arbeitsgrundlage

- `QUALITY_AUDIT.md`, `FINDINGS.json`, `PROFILE_REVIEW.md`, `FOCUSED_NOTE_EVIDENCE.json` und die sechs Beleg-MIDI.
- `docs/research/orchestral-colours/p1/canonical/02_Piano_Module.md`, `03_Blechsaetze.md`, `04_Stilregeln.md`, `05_Aufgabenuebernahmen_und_Uebergaenge.md`, `06_Konsistenzbericht.md` samt deren `daten/` und `midi/`.
- Die referenzierten **bereits vorhandenen** Barry-, Herrmann-, Williams-, Goldsmith-, Shore-, Morricone-, X-MAS- und Americana-Quellen. Ihre IDs und Tonabsichten bleiben erhalten. Die ursprünglichen Forschungskonstruktionen von belegten Stilmerkmalen unterscheiden.
- `measurements/runtime-tables.json`, `INVENTORY.json`, aktuelle P2-Artikulationsdokumentation. Nicht von einem alten technischen Inventar auf heute fehlende Fähigkeiten schließen.

## Aufgabe Q1 – Piano-Handinformation statt globaler Registerprüfung

**Quelle:** OC-P08 im normalen Neutral-Pfad, aktuelles gemeinsames Voicing von Harmonie1024/„Fremde Orte“ bei D7♭9. Tatsächlicher Satz D1/D2/D3/A3/E♭4/F♯4/C5 gleichzeitig, Velocity100 im tiefsten Bass,96 sonst. OC-P03 bei AM-H06 besitzt bereits dokumentierte17-/18-Halbton-Hinweise in den kanonischen Modellstudien.

Prüfe für diese bestehenden Sätze:

- Welche Töne gehören funktional zur LH/RH? Welche Oktavverdopplungen sind bewusstes Gewicht, welche Farbe muss im Gesamtsatz erhalten bleiben?
- Welche reine Handumverteilung ist ohne Ton-/Zeitänderung möglich? Wo bleibt das Ziel16 Halbtöne pro Hand unerfüllbar?
- Ist der verbleibende weite Griff eine bewusst virtuelle orchestrale Klanggeste oder ein Satz, der einen anderen vorhandenen Träger behalten sollte? Beide Entscheidungen begründen, keine heimliche Tonlöschung.
- Keine neue allgemeine Arpeggierung und keine Verschiebung der Ereigniszeit als stille „Reparatur“.

Ergebnis: Ton-für-Ton-Handzuordnung, Funktion, zulässige eindeutige Alternative und ausdrücklich ungelöste Fälle. In C notieren und nach D gegen den tatsächlichen Beleg transponieren; bestehende95 Akkorddefinitionen verwenden, keine ähnlich benannten Ersatzakkorde.

## Aufgabe Q2 – Atem und gebundene Tonfunktion vorhandener Blechgedanken

**Quellen:** generischer OC-B01/510017 bei Neutral; konkrete OC-B01-Ergänzungen JB-H03/JB-H04 und HS-H41; OC-B05/JW-H56; OC-B06/HE-H51. Keine neuen Harmonieverläufe komponieren.

Prüfe:

- Ist die konkrete Zeile ein Einzelpart, ein homophoner Satz oder ein Ensemble mit versetzter Atmung?
- Wo liegen bereits geeignete Teilphrasen-/Schlusspunkte? Welche Stimme kann dort atmen, während eine andere die harmonische Pflicht trägt?
- Wie bleibt die charakteristische Terz/Septime/None oder die getrennte Polychordkomponente im Gesamtsatz erhalten?
- Wie wird ein identischer gehaltener Ton mit geänderter harmonischer Funktion behandelt? Kein unnötiger Neuanschlag nur wegen eines neuen Akkords.

Ausgangsbeleg: NeutralC3/60 bei q368/400/432 je24 Viertel ohne physische Lücke. Die ursprüngliche Vier-Takt-Atemvorgabe nicht als neue globale Runtime-Sperre übersetzen. Wenn die bewusste Ensemblebindung musikalisch angemessener ist, das ausdrücklich mit Grenzen der MIDI-Abbildung dokumentieren.

## Aufgabe Q3 – vorhandene Ausdrucksabsicht konkretisieren

**Quellen:** dieselben langen Blechgedanken und OC-B02/AM-H60/H61 als Kontrast zwischen kurzem Ruf und längerem Zielton. Verfügbare Absichten: Long, Staccatissimo, Marcato, Tenuto. Swell-Samples bleiben ungenutzt; ihre sieben bestätigten Foundations-Tasten sind keine neue musikalische Erlaubnis.

Für jeden Gedanken Grunddynamik, Phrasenrichtung, Ziel-/Ruhepunkt und artikulatorischen Akzent getrennt beschreiben. Kein Zielwert für CC ohne tatsächliche Quellenmessung als „gemessen“ ausgeben. Die Runtime besitzt bereits gemessene CC-Referenzmodelle; gesucht wird der musikalisch sinnvolle Einsatz vorhandener Modelle, keine neue Zahlenkurve und keine obligatorische Sinuswelle. Hand-/Atemstellen nicht durch pauschale Velocitysenkung kompensieren.

## Aufgabe Q4 – seltene bestehende Besetzung gegenüber fehlender Besetzung unterscheiden

Nur die aktuellen Fälle bewerten:

| Kontext | aktuelle Lage | präzise Frage |
|---|---|---|
| JG-H-065 / OC-B08, Lead JG-M-017/95017 | volle Form beobachtet, ausgedünnte nicht in der Stichprobe | Welche Stimmen sind bei genau diesem Lead entbehrlich, welche bleiben funktional nötig? Bestehende Variante prüfen, keine neue schreiben. |
| XM-H49 / OC-B03 und OC-B07 | B03 beobachtet, B07 nicht in der Stichprobe | Unterschiedliche Satzabsicht erklären; keine Pflichtverdichtung und keine behauptete technische Unerreichbarkeit. |
| Shore/Goldsmith Piano | keine Runtime-Route | Gibt es in den bereits vorhandenen Quellen eine konkrete für eine vorhandene Pianozelle passende Aufgabe? Falls keine eindeutig belegbare: Lücke offen lassen, keine neue Zufallsfigur. |
| Americana OC-P06 | vorhandene Zelle ausdrücklich zurückgestellt | Welche konkreten Tonabsichten und Antwortbezüge sind bereits notiert? Keine parallele neue Antwort, solange der bestehende Motivplan nicht wiederverwendbar ist. |

## Datenformat des Ergebnisses

Bestehende IDs unverändert lassen. Ergänzende Forschungsdaten als JSON und lesbare Tabelle, **noch kein Runtime-Import**. Jeder Datensatz:

```json
{
  "review_id": "Q-<bestehende-ID>-<Teilfrage>",
  "source_ids": ["OC-B01", "JB-H03"],
  "source_version": "97f5f0f / kanonische P1-Quelle",
  "status": "bestaetigt | Alternative | ungeklaert",
  "passage": {"at_tick": 0, "duration_ticks": 960},
  "existing_roles": ["HORNS"],
  "harmonic_obligation": "konkrete relative Töne/Funktion",
  "hand_or_voice_assignment": [],
  "articulation_intent": "Long",
  "phrase_intent": "konkrete Funktion, keine beliebige Welle",
  "handover": "Ein-/Austritt, Bindung und verbleibender Träger",
  "rationale": "musikalische Begründung und Beleggrenze",
  "requires_runtime_change": false
}
```

Alle musikalischen Zeiten in960PPQ. Tatsächliche Tonhöhen, Beginn, Ende, Velocity, Stimme/Hand und harmonische Funktion zusätzlich als CSV ausgeben. Ein neues Feld ist zunächst Forschungsinformation, kein Vorwand für eine allgemeine neue Zustandsarchitektur. MIDI-Alternativen nur für diese bestehenden Passagen; als konstruiertes Hörpaar kennzeichnen und gegen das unveränderte Original stellen. Keine ungeprüften Herstellerdefaults, keine neue Instrumentierungspflicht.

## Abnahme

Jede Empfehlung muss einen benannten vorhandenen Satz verbessern oder eine konkrete Unklarheit lösen. Keine bloßen Adjektive, keine Aktivitätsstatistik als Qualitätsbeweis. Quellenbezug, Tonabsichten, vollständige Rhythmik, Phrasenende, musikalische Übergabe und mögliches Risiko jeweils nennen. Akustische Annahmen ausdrücklich offen lassen. Die bereits akzeptierte stilistische Freiheit, Musical Morphing und unmittelbare XY-Reaktion bleiben verbindlich.
