# Gültigkeit der lokalen Startkürzungen

Basis `11425be`, getrennte Runtimecommits `bde48053` (S1) und `dc1f8894` (S1+S2). Diese Kürzungen ersetzen weder Auswahlregeln noch musikalische Prüfungen.

## S1 – bereits abgelehnte Motivquellen

`authoredMotifUncached()` betrachtet die Quellen weiterhin in derselben Reihenfolge mit denselben Gewichten, Schwellen, Zufallsindizes und Instrumentenverträgen. Sobald eine Note innerhalb eines Kandidaten harmonisch unzulässig ist, wird `valid=false`. Keine spätere Note und keine Auflösungsprüfung kann dieses Flag wieder auf `true` setzen. Der gesamte Kandidat wird anschließend ohnehin verworfen.

Der neue Schleifenwächter spart ausschließlich die weiteren Noten und Auflösungsprüfungen dieses bereits verworfenen Kandidaten. Bei jedem zulässigen Kandidaten werden unverändert alle Noten, Notendauern, Harmonieabschnitte, Tonabsichten, Auflösungen und Registermöglichkeiten geprüft. Kandidatenreihenfolge und Auswahlentscheidung bleiben identisch. `locate()` und der hier benutzte harmonische Kontext verändern keine musikalische Aufführung. Der vorhandene Passing-Scratch bleibt auf seinen bisherigen Aufrufbereich begrenzt; eine kürzere Befüllung darf keine andere Antwort erzeugen.

Keine Übernahme des früher verworfenen A1-Gruppenkandidaten und kein neuer Motivnoten-Cache.

## S2 – tatsächliche Chase-Vergangenheit begrenzen

Chase rekonstruiert ausschließlich Einsätze, deren Aufführungszeit strikt vor `ppq-1e-9` liegt. Der vorhandene Anfang `begin` ist der frühestmögliche Zeitpunkt im begrenzten Rekonstruktionsfenster. `execution::quarters(..., groove, swing)` ist im gesamten zugelassenen Swingbereich monoton steigend. Liegt schon dieser Anfang an oder hinter der Zielzeit, kann kein späterer Einsatz eine alte klingende Note liefern. Der normale Dispatcher bearbeitet die Zielzeit weiterhin unverändert.

Ein Start genau am Aufführungsanfang berechnete bisher dennoch eine vollständige `nextOnset(begin)`-Prognose und häufig eine zweite Folgeprognose. Beide konnten in diesem Fall keine Chase-Note erzeugen. Diese Arbeit entfällt. Ein Start knapp **nach** einem Tick darf dagegen den Einsatz auf diesem Tick rekonstruieren; deshalb erfolgt die Abgrenzung anhand der tatsächlichen Aufführungszeit und nicht allein durch `begin < source`.

Innerhalb eines tatsächlich benötigten Lookbacks bleiben alle Einsätze bis einschließlich `source` in derselben Reihenfolge. Nach Verarbeitung des letzten möglichen Ticks wird keine weitere, garantiert außerhalb liegende Prognose mehr angefordert. `chasingPatterns`, `nowTime`, Bass-/Motiv-Chase und die anschließende CC-Rekonstruktion behalten ihre bisherigen Zustandsübergänge. Die vorherigen Transportkorrekturen werden nicht zurückgenommen.

`nextOnset()` veröffentlicht keine neue musikalische Aufführung. Es kann vorhandenen Abfrage-Scratch und den bestehenden Barry-Rhythmuscache befüllen. Letzterer berechnet seinen Wert aus Wendungs-/Szeneneintritt, Harmonie, Takt, Stabilität, XYZ sowie dem bestehenden Morphing-Stock; diese Eingaben und sein Gültigkeitstest werden nicht geändert. Die später tatsächlich benötigte Abfrage verwendet dieselben Ableitungen. Der geordnete Ereignis- und Zustandsvergleich sichert auch diese mögliche Änderung der Cache-Aufwärmung ab.

## Echtzeit und musikalischer Bestand

S1/S2 bestehen aus zwei Schleifenwächtern und der engeren vorhandenen Chase-Schleife. Der zusätzlich geprüfte S3-Kandidat ist unten gesondert erläutert. Keine zusätzlichen Allokationen, Locks, Dateioperationen, Threads, Vorlaufzeit, späteren Anfangsnoten oder abfrageübergreifenden Caches. Keine Änderung an Harmonik, Profilen, Motivtransformation, Tonbindungen, UNRUHE, Morphing, Transportsemantik oder CC-Regeln. N01/N02 und Goldsmith U01 werden nicht bearbeitet.

Abnahmeergebnisse stehen in den getrennten `validation/*/SUMMARY.json`, im direkten fokussierten Prozessorvergleich und im abschließenden Bericht. Dieser Gültigkeitsnachweis allein ersetzt nicht die Mess- und Vergleichsergebnisse.

## S3 – bestehende Ranguntergrenze, keine neue Auswahlregel

Kandidat `a331219d`: Die bisherige Rangformel wird unverändert durch eine lokale `rankFor(score)`-Funktion berechnet. Dieselben XYZ-Abstände, Registerkosten, IDs, Seed-/Phrasen-/Rollenwerte, deterministischen Hash-Ziehungen, Exponentialgewichte und Vergleiche bleiben erhalten.

`placeAuthoredMotif()` liefert bei einer gültigen Platzierung ausschließlich nichtnegative Kosten: `abs(base-preferred)`. Der endgültige Score ist unverändert `distance + .0001f * cost`. Seine Untergrenze ist daher `distance`. Bei der linearen Auswahl und bei der vorhandenen positiven exponentiellen Rangfunktion kann ein zusätzlicher nichtnegativer Registeranteil den Rang nicht verbessern. Ist bereits der Rang bei hypothetisch kostenfreier Platzierung **strikt schlechter** als der vorhandene Sieger, kann die Quelle unabhängig von ihrer Harmonieverträglichkeit nicht gewinnen. Ausschließlich dann entfallen ihre teuren verbleibenden Prüfungen.

Ohne bestehenden Sieger erfolgt keine solche Abkürzung. Gleichstände bleiben unverändert in ihrer ursprünglichen Quellreihenfolge. Jede Quelle, die den Sieger noch erreichen oder verbessern könnte, durchläuft weiterhin sämtliche Harmonie-, Auflösungs-, Dauer- und Registerprüfungen. Nicht passende Quellen werden nicht spielbar gemacht.

`MaterialExperience::draw()` und `randomKey()` sind reine, unveränderte Hashfunktionen; der frühere Berechnungszeitpunkt verbraucht keinen Zufallsstrom und verändert weder musikalische Erfahrung noch IDs oder Zustände. Die Harmonieabfragen in dieser konstanteinstellungengebundenen Funktion verändern die Rangabhängigkeiten nicht. Auswirkungen auf die vorhandene Scratch-Befüllung werden wie bei S1/S2 mit den vollständigen geordneten Referenzen abgesichert.

Der Pilot enthält 324 uninstrumentierte reale Prozessorläufe (108 Dreiergruppen: `11425be`, S1+S2, S1+S2+S3), alle elf Profile und CUSTOM, ruhiger/mittlerer/dramatischer Punkt, drei Wiederholungen und identische MIDI-/CC-Hashes. Das ist noch keine vollständige S3-Abnahme; maßgeblich sind dessen getrennte 1.869-Fälle-Prüfung, direkter Wiederanlaufvergleich, Bestätigungsmessungen und nativer Windowslauf.
