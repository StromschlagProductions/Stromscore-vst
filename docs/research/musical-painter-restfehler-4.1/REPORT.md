# Musikalische Restfehleranalyse – STROMSCORE 4.1

## Ergebnis

Die 271 verbliebenen Null-Gates sind vollständig zugeordnet. Es gibt in dieser Messmenge **zwei konkrete Ablaufkonflikte**: 248 Gegenstimmen-Ersatzanschläge werden unmittelbar durch die bestehende Dialog-/Melodievorrangentscheidung beendet;23 weitere Ersatzanschläge (12 GS,11 HM) treffen auf die gerade abschaltende Rollenaktivierung.

Alle 271 Anschläge entstehen in `reconcileMorphForeground`, nicht als271 neue Motive oder regulär neu eingeführte melodische Figuren. Der harmonische Revoicer erzeugt den Ersatz noch vor der endgültigen Entscheidung über die Fortsetzung der Stimme am selben Zeitpunkt. Beide späteren Beendigungen sind im vorhandenen musikalischen Ablauf ausdrücklich vorgesehen. Fehlerhaft ist die widersprüchliche vorherige Ersatzartikulation.

**Eine sichere, musikalisch neutrale Ein-Zeilen-Reparatur für alle271 ist damit nicht bewiesen.** Kleine lokale Zulassungsprüfungen sind technisch plausibel; ihre Nebenwirkungen auf musikalischen Zustand und Folgeentscheidungen müssen bei einer später autorisierten Korrektur streng geprüft werden. Keine solche Änderung wurde hier implementiert.

## Belastbarkeit und unveränderte Referenzen

- Unveränderter Laufzeitstand **a2358685**, musikalische Goldreferenz **600748dc9e5523583a2e1b0a39c8902a7665eb14**. Research-Branch beginnt bei dessen bereits gesichertem Dokumentationsnachfolger e23ce2fb; dessen Source/Data/Version entsprechen a2358685.
- Wiederverwendet: sämtliche271 Ereignisse aus202 vorhandenen tatsächlichen Prozessoraufnahmen, ursprüngliche Cases, Roh-MIDI, Harmonie-/Rollen-Snapshots und die vorherigen U01-Diagnosen. Keine neue Gesamtgrundlagenuntersuchung.
- Private eingefrorene Headerkopien wurden ausschließlich mit Ausgaben für Notenansprüche, endgültige MIDI-Ereignisse und Aufrufpfade instrumentiert. **202/202 vollständige geordnete Notenströme** entsprechen den vorhandenen tatsächlichen Prozessoraufnahmen, nicht nur deren Notenzahl oder Multimenge. Die zwei44,1-kHz-Fälle wurden ausdrücklich mit ihrer ursprünglichen Sample-Rate ausgeführt. Der bestehende Drum-Kanal10 ist außerhalb des untersuchten Generator-Kerns und wurde bei der Paritätsprüfung ausdrücklich ausgeschlossen; keine GS-/HM-Note wird dadurch ausgeschlossen.
- Die logische Rolle wurde aus dem tatsächlichen erzeugenden Ausgang verifiziert, auch beim gemeinsamen MIDI-Routing: **260 GS und11 HM** sind bestätigt. Es handelt sich nicht um eine bloße Ableitung aus Kanal8/9.
- Es wurde **kein Plugin neu gebaut**. Nur eigenständige Offline-Diagnoseprogramme. Source, GUI, Daten, bestehende Tests, Versionsnummer, VST3-Identität und die beiden Produktreferenzen sind unverändert.

[Alle 271 Befunde als Tabelle](FINDINGS.csv), [vollständige Einzelbefunde mit Stacks und musikalischem Kontext](FINDINGS.json), [Zusammenfassung](SUMMARY.json), [202 Paritätsnachweise](evidence/REPRODUCTION.json), [Werkzeuge und Ablauf](REPRODUCE.md).

271 bezeichnet Ereignisvorkommen in einer endlichen Vergleichsmatrix. Einige sind Varianten oder Transpositionen desselben Ablaufs. Es sind weder271 voneinander unabhängige Programmfehler noch eine globale Fehlerquote über beliebige Anwenderprojekte.

## N01 – Ersatzanschlag vor bestehender Dialogentscheidung: 248GS

Ablauf am identischen musikalischen Zeitpunkt:

1. `prepareAt` übernimmt die harmonische Morphing-Änderung.
2. `reconcileMorphForeground` findet einen noch gehaltenen, im neuen Kontext nicht mehr passenden GS-Ton. Der bisherige Ton wird entfernt; eine nahe harmonisch zulässige Ersatztonhöhe wird ermittelt.
3. Der Revoicer setzt `forceOn=true` und gibt die neue Note aus; dabei werden auch die normalen musikalischen Ausführungszustände aktualisiert.
4. Beim rhythmischen Rendern entscheidet der bestehende Pfad über `dialogueMayLead` gegen die Fortsetzung der GS. Der vorhandene Melodievorrang, ein melodisches/Antwortfenster oder dessen Abgrenzung bleibt maßgeblich. `cut(kGegenstimme, time, time, ...)` beendet den gerade erzeugten Ersatz sofort.

Gemessener physischer Pfad: `noteOn → reconcileMorphForeground → updateMusicalMorph → prepareAt`, danach `removeActive → cut → render → renderRhythmAt → process`. Alle 248 Vorkommen besitzen genau diesen Zusammenhang. Eine weitere Aufteilung nach allen internen Gründen von `dialogueMayLead` wurde nicht als neue Fehlerursache behauptet: Die gemeinsam relevante Ursache ist die fehlende Abstimmung der Ersatzartikulation mit dieser bereits vorhandenen abschließenden Entscheidung.

Betroffen: Neutral26, Barry8, Williams9, Morricone5, Herrmann32, Shore73, X-MAS38, Americana57.190 der202 Aufnahmen enthalten N01.

**Beispiel:** `reference-s0-p8-z0.5-seed23-b64-j0`, Sample691200, q24,100BPM/48kHz. Tatsächliche neue Harmonie: „Geheimnis“, D+, Slot0. GS-F3 (MIDI65) wird ausgeschaltet, Fis3 (MIDI66), Velocity83, angeschlagen und am selben Sample wieder beendet. Das ursprünglich übernommene Ende liegt bei Tick23280, aktueller ZeitpunktTick23040: ein positiv geplanter Rest von240Ticks. Der nächste tatsächliche GS-Kanalanschlag liegt bei Sample1036800, also7,2 Sekunden später. Diese Pause wird nicht allein durch den Null-Gate erzeugt; die bestehende Rollen-/Phrasenentscheidung gilt weiter.

**Kleinster Lösungsvorschlag S01:** ausschließlich die Ersatzartikulation im Revoicer an die **vorhandene** endgültige GS-Fortsetzungsentscheidung binden. Keine Änderung von `dialogueMayLead`, Motiven, Antwortfenstern, Wahrscheinlichkeiten oder Prioritäten. Ein am selben Zeitpunkt ohnehin beendeter Ausgang soll keinen zusätzlichen Ersatzanschlag erhalten. Das notwendige Beenden eines unzulässigen alten Tons bleibt erhalten.

Der bloße frühe Aufruf von `dialogueMayLead` ist noch kein nachgewiesener sicherer Fix: Er liegt vor `updateScene` und vor der Zielvorbereitung; mehrere darin verwendete Motiv-/Antwortabfragen aktualisieren vorhandene Planungszustände. Ein früherer Aufruf darf daher weder als harmloser Wahrheitswert noch als Ersatz für den späteren Zustand angenommen werden. Alternativ denkbar ist eine eng begrenzte Trennung zwischen früher Tonbereinigung und Zulassung der bestehenden Ersatzabsicht am selben Termin; nur innerhalb des vorhandenen Planungsaufrufs, ohne dauerhaften neuen Zustand und ohne nächsten Rastertermin abzuwarten. Auch das ist **nur ein Konzept**, kein freigegebener neutraler Patch.

Nutzen: überflüssige physische Anschläge, mögliche kurze Sample-Attacken und falsche Ausführungszählung vermeiden. Keine automatische Erhöhung der melodischen Aktivität zu erwarten. Musikalisches Risiko: **mittel bis hoch**, solange Planvorbereitung, Konturanker, CC- und „gehört“-Zustand nicht nachweislich unverändert bleiben. Die vorhandene GS-Pause darf nicht durch eine künstliche Fortsetzung ersetzt werden.

## N02 – Ersatzanschlag vor abschaltender Rolle: 23

12 GS und11 HM entstehen ebenfalls als harmonischer Ersatz. Hier beendet jedoch bereits `updateScene` im selben strukturellen Planungsaufruf die Rolle. Der Revoicer sah noch `on=true`; die bestehende Aktivitäts-/Hystereseregel des neuen Zeitpunkts setzt `on=false` und ruft `cut` auf. Die Ersatzartikulation verwendet `forceOn` und wird deshalb trotz der unmittelbar folgenden Abmeldung ausgegeben.

Gemessener Freigabepfad: `removeActive → cut → updateScene → prepareAt → process`.13 Aufnahmen; Barry7, Shore8, X-MAS5, Americana3. Mindestens eine Aufnahme enthält auch N01, daher addieren sich die Fallzahlen nicht zu203 voneinander unabhängigen Aufnahmen.

**Beispiel Hauptmelodie:** `reference-s1-p8-z0-seed23-b64-j0`, Sample806400 / q28. Barry JB-H01, Dm(maj7), Slot0. Aus dem alten HM-Kontext wird A3 (MIDI69), Velocity57, mit vorgesehenem EndeTick30720 erzeugt; beiTick26880 schaltet die Aktivitätsentscheidung HM ab. Die neue Note endet sofort. Der geplante Rest wäre3840Ticks gewesen. Der nächste HM-Anschlag kommt bei Sample1152000 / q40. Das Abschalten im nun ruhigen Feld und der spätere Wiedereinstieg sind vorhandene musikalische Entscheidungen.

**Beispiel Gegenstimme ohne Hauptmelodie:** `manual-s9-m1`, Sample3110400 / q108. X-MAS XM-H06 „Einsame Laterne“, Dadd9. GS-A3 (MIDI69), Velocity57, wird noch als Ersatz erzeugt; die Rollenaktivierung endet unmittelbar. HM war dabei bereits ausgeschaltet. N02 ist folglich kein ausschließlich durch Hauptmelodievorrang bedingter Fehler.

**Kleinster Lösungsvorschlag S02:** die unveränderte Aktivitätsentscheidung für denselben strukturellen Zeitpunkt vor der physischen Ersatzartikulation berücksichtigen. Vorzugsweise denselben vorhandenen Entscheidungspfad lesend wiederverwenden; nicht eine zweite abweichende Hysterese implementieren. Alternativ die Ersatz-Zulassung unmittelbar nach der bestehenden Aktivitätsaktualisierung treffen, ohne die restliche Ausführungsreihenfolge zu verschieben. Alten unzulässigen Ton weiterhin korrekt freigeben, keinen neuen erzeugen, wenn die Rolle gerade endet.

Nutzen:23 konkrete unnötige Attacken vermeiden; keine Änderung von Einsatzschwellen oder absichtlicher Ausdünnung. Risiko: **mittel**, enger abgrenzbar als N01, aber nicht pauschal gering. Ein einfacher Test des alten `on[]` reicht gerade nicht aus. Eine Auslagerung der gesamten `updateScene`-Funktion wäre für dieses Ziel unverhältnismäßig und könnte Aufbau, Ende oder andere Rollen verändern. Nicht global `forceOn` abschaffen; dessen übrige musikalische Aufgaben bleiben bestehen.

## Musikalische Auswirkungen und Grenzen

Alle 271 Ersatznoten besitzen im Moment ihrer Erzeugung einen positiven geplanten Rest, mindestens240Ticks. N01 reicht bis11760Ticks, N02 bis6000Ticks. Es handelt sich **nicht** um absichtlich mit Nulldauer notierte Töne, einen Rundungseffekt des Exports oder Noten unterhalb einer neu zu definierenden Mindestlänge. Die sofortige Freigabe stammt aus dem nachfolgenden Rollenablauf.

Physisch werden Note-on und Note-off am selben Sample ausgegeben. Ein Zielinstrument kann den Ton ignorieren oder trotzdem einen Attack-/Release-Anteil starten. Welche dieser Reaktionen hörbar ist, hängt vom VSTi ab und wurde nicht als akustische Messung ausgegeben. Keine hängenden Noten oder fehlenden Note-offs werden dadurch nachgewiesen.

Die Zeit bis zum nächsten Anschlag desselben MIDI-Kanals beträgt in beiden Gruppen im Median2,4 Sekunden; Maximum N01=38,4s, N02=9,6s. Für18 Ereignisse kommt im verbleibenden Aufnahmefenster kein weiterer Anschlag. Das ist eine rechts abgeschnittene Beobachtung, **kein Nachweis endloser Stille**. Gemeinsames Routing ist außerdem kein eindeutiger Rollenindikator für diesen zeitlichen Kanalabstand. Diese Zahlen sind keine Aktivitätsziele und beweisen nicht, dass die gesamte Pause fehlerhaft ist.

Ein Null-Gate ist auch intern nicht wirkungslos: `noteOn` kann Ausdrucksgesten beginnen, den Konturanker `voice(...).note` ändern und über `AdmissionReceipt` einen physischen Angriff als gehört registrieren. Die vorhandene Materialerfahrung kann solche Ereignisse deduplizieren, deshalb wird nicht behauptet, jeder der271 Fälle habe tatsächlich eine neue Auswahl ausgelöst. Es besteht aber eine konkrete Nebenwirkungsfläche. Ein nachträgliches Herausfiltern des MIDI-Paars würde diese Zustände nicht zurücknehmen und wäre keine saubere Korrektur.

## U01 bleibt verbindliche Ausschlussgrenze

Die frühere private faktorielle Vierer-Untersuchung ist wiederverwendbar: [U01-Versuche](../../development/4.1/musical-painter/validation/a03-experiment/RESULTS.json), [Parität der tatsächlichen Goldsmith-Referenz](../../development/4.1/musical-painter/validation/a03-experiment/GOLDSMITH_BASELINE_PARITY.json), [bewusste Abgrenzung](../../development/4.1/musical-painter/A03_SCOPE.md).

Das breite Nachziehen der Vordergrundrealisierung erzeugte dort auch ohne Orchestral Colours die ausgeschlossene Goldsmith-LF-Artikulation bei q76: MIDI38/57/62 zunächstVelocity81, nach256 SamplesVelocity88. Deshalb ist die globale Umordnung keine Lösung für N01/N02. Der Nachweis wird weder ignoriert noch über eine Goldsmith-ID-Sonderbehandlung umgangen. Die vollständige U01-Ausgabe im gelieferten4.1-Stand bleibt bytegleich zur Goldreferenz; in dieser Untersuchung gibt es gar keine neue Produkt-Runtime, die sie verändern könnte.

Eine spätere lokale Korrektur müsste mindestens beweisen: keine neue LF-Artikulation oder veränderte LF-Velocity in U01; ursprüngliche Tonbereinigung weiterhin an ihrem Termin; exakte unveränderte Harmonie, Bass-/Flächen-/Arp-/Akzentströme außerhalb nachgewiesener Notwendigkeiten; keine neue Pause oder verzögerter gültiger Ersatz; keine versteckte Änderung nachfolgender positiver GS-/HM-Noten, Motive, Kontur oder CC durch verschobene Plan-/Erfahrungszustände. Dafür sind die vorhandenen271/202 Fälle plus die1.649-Fälle-Bestandssicherung und die U01-Kontrolle zu verwenden. Eine kleinere Null-Gate-Zahl allein ist kein Abnahmekriterium.

## Ausgeschlossene Scheinlösungen

- Globale Mindestnotendauer oder Verlängerung alter Stimmen: würde vorhandene Pausen und Rollenwechsel verletzen.
- Pauschale Unterdrückung kurzer Noten oder nachträglicher MIDI-Paarfilter: träfe gültige kurze Figuren bzw. ließe interne Phantomzustände zurück.
- Lockern des Melodievorrangs, Aktivitätsschwellen oder neue Auswahlregeln: löst das Zulassungsproblem durch neue musikalische Ergebnisse.
- Breite Neuordnung der Vorbereitung: U01 ist bereits konkret nachgewiesen.
- Stil-/Wendungs-ID-Sonderfälle oder künstliche Latenz: keine ursächliche allgemeine Reparatur dieser beiden lokalen Pfade.

## Veraltete Tests

Die ursprünglichen vollständigen Tests bleiben unverändert. Die getrennten Diagnoseabschnitte belegen fünf überholte Annahmen zum Verhältnis von kalter neuer Aufführung und bekanntem Seek. Bei gleichem bekannten Ursprung stimmen **272/272** ergänzende Seek-Kontrollen je Referenz exakt mit der linearen Aufführung überein. [Einzelbegründung, Zahlen und kleine Vorschläge zur Testpflege](TEST_EXPECTATIONS.md), [maschinenlesbar](TEST_ORACLES.json).

Diese Testbefunde sind von N01/N02 klar getrennt: Die 271 widersprüchlichen Ersatzartikulationen sind wirkliche Laufzeitereignisse. Die untersuchten alten Oracle-Fehler sind dagegen kein Beleg für neue Produktfehler. Aus dem Gleichheitsnachweis für diese Fälle wird keine allgemeine fehlerfreie Transportarchitektur abgeleitet.

## Empfehlung

Zunächst nur die veralteten Testaufbauten fachlich bereinigen, falls später beauftragt: echter bekannter Seek und kalte neue Idee separat, weiterhin exakt statt mit großzügigen Toleranzen prüfen. Für eine eventuelle Runtime-Korrektur ist N02 der engere erste Kandidat; N01 benötigt zusätzlich die Absicherung des tatsächlich gültigen Ziel-Dialogkontexts und der genannten Nebenwirkungen. Beide sind **Vorschläge**, keine ausgeführten oder bereits musikalisch neutral bewiesenen Korrekturen.

Die **271 vollständig nachgewiesenen Ereignisse** sind keine Rechtfertigung für einen riskanten Umbau. Maßgeblich bleiben die bewährte musikalische Persönlichkeit und die exakten Referenzströme. Es wurden keine Änderungen an Runtime, GUI oder bestehenden Tests vorgenommen und kein neuer Plugin-Build erstellt.
