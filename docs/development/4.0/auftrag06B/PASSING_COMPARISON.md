# 06B – Harmonie-Durchgänge statt globalem Schalter

## Bisheriger Produktionspfad

DURCHGÄNGE EIN war mehr als ein Akzent: Ab Intensität 0,6 ersetzte `locate()` den letzten metrischen Teil eines Akkordslots durch die Dominante des nächsten Grundtons. Die Stimmführung plante entsprechende Zwischenslots. Dies galt auch für flexible Farbakkordfolgen, ohne einen vorher belegten funktionalen Zusammenhang. Geschützte Vorlagen waren bereits ausgenommen. Bassannäherungen berücksichtigten die Zwischendominante.

Gleichzeitig unterband der globale Schalter melodische Pop-Bassphrasen, Bass/Arp-Verzahnung und offene/reduzierte Pop-Flächen auch dann, wenn im konkreten Zeitfenster kein Durchgang erklang. AUS erhielt diese Verfahren, verzichtete aber vollständig auf harmonische Durchgänge. Keiner der beiden Zustände ist pauschal musikalisch überlegen.

## Kontextuelle Entscheidung

`Generator::allowsPassingHarmony()` und `passingInSpan()` verwenden die vorhandene Harmonieplanung:

- Keine zusätzlichen Akkorde bei Harmony Lock oder geschützter Färbung.
- Fläche und Bass müssen den Akkorden folgen. Explizite Slash-Bässe werden nicht überschrieben.
- Ausgangsakkord mindestens zwei Takte; Ziel einfacher Dur-/Molldreiklang.
- Ausgang ii-Moll, IV-Dur oder V-Dur relativ zum Ziel. Die passende Dominante muss bereits im Material der Folge vorkommen. Eine schon auskomponierte Septdominante wird nicht erneut angereichert.
- Bisherige Intensitätsschwelle, Zeitlage und vorhandene Dominantauflösung bleiben. Kein zusätzlicher Zufallsentscheid.
- Bassphrasen werden nur abgelehnt, wenn in ihrem geplanten Zeitraum tatsächlich ein Durchgang liegt. Besetzungs-/Verzahnungsverfahren beachten die aktuelle Harmonik statt eines globalen Schalters.

Das ist eine begrenzte konservative Regel, keine vollständige Funktionsanalyse und kein universeller Ausschluss sämtlicher modal deutbarer Folgen. Sie ersetzt nicht die separate Policy für geprüfte **melodische** Durchgangstöne.

## Tatsächlich erzeugtes MIDI

42 Produktionsläufe: acht Stile mit automatischem Katalog plus Neutral/80s Pop-Rock mit je drei expliziten Benutzerfolgen; jeweils 16 Takte, D, 100 BPM, 4/4, XYZ (0,45/0,75/0,65). Alte 06A-Version AUS/EIN gegen neue 06B-Automatik. `tools/transition06B_probe.cpp` nutzt den regulären Generator, **keine erzwungenen Katalogindizes**. Jede physische Note wurde bilanziert.

[Rohdaten](validation/passing/PASSING_RAW.zip), [Messdaten mit Akkord-/Notenfolgen](validation/passing/SUMMARY.json), [MIDI-Vergleiche](validation/passing/PASSING_AB_MIDI.zip).

| Benutzerfolge, je acht Takte | Alte AUS / alte EIN / neue Automatik: harmonische Phasen über 16 Takte | Neue Entscheidung |
|---|---:|---|
| D–G–A–D, je zwei Takte | 8 / 16 / 12 | D→G mit D7, A→D mit A7; kein E7 vor A allein aufgrund des nächsten Grundtons |
| D–C–G–D, je zwei Takte | 8 / 16 / 10 | C→G mit der bereits in der Folge angelegten Dominante D7; keine zusätzlichen G7/A7 an den übrigen Grenzen |
| Dm(add9)–Fadd9, je vier Takte | 4 / 8 / 4 | Farbakkordfolge ohne zusätzliche Dominanten erhalten |

Die neue Regel läuft bei Neutral und Pop/Rock im selben Kern. Andere geschützte Stile bleiben frei von eingefügten Dominanten. Die komplette 06B-Ausgabe darf sich gegenüber 06A auch durch die Ablösung der alten Variationsentscheidungen unterscheiden: **Nicht alle A/B-Notenunterschiede sind allein dem Durchgangsverfahren zuzurechnen.** Der alte EIN/AUS-Vergleich isoliert hingegen exakt diesen Schalter im selben Referenzcode.

Konkreter Farbakkordfall: Alte EIN ersetzt am Ende von Dm(add9) durch C7 und am Ende von Fadd9 durch A7. Neu bleiben die tatsächlich vorgegebenen Farben Dm(add9)/Fadd9. Funktionaler Fall: Der D7-Akzent vor G bleibt möglich; ein E7 vor A ohne vorherige funktionale Verankerung entfällt.

Die Harmonietrace wird einmal pro 512-Sample-Block erfasst; dadurch sind deren Zeitangaben bis 10,67 ms quantisiert. Die beigefügten MIDI-Ereignisse selbst besitzen exakte Samplezeiten und einen Export mit 960 PPQ.

Die begrenzten Beispiele ersetzen keine Hörabnahme aller harmonischen Kontexte. Eine unpassende Durchgangsharmonie wird nicht durch künstliche Notenhäufigkeit gerechtfertigt.
