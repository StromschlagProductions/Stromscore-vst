# STROMSCORE – Untersuchung der musikalischen Feldverteilung und unteren Intensitätsbereiche

## 1. Ergebnis der Hörabnahme

Der aktuelle DEV-Testbuild `9c4022c` wurde praktisch getestet.

Die bisherigen harmonischen Korrekturen und insbesondere die Korrekturen der Instrumentenaussetzer haben zu einer hörbaren Verbesserung geführt.

Auch bei schnellen Bewegungen über das XY-Feld sind dem Anwender keine unerwarteten Instrumentenaussetzer mehr aufgefallen.

Diese Verbesserungen sind ausdrücklich zu erhalten.

Ein weiteres musikalisches Problem ist jedoch deutlich wahrnehmbar geworden.

## 2. Konkrete Beobachtung

Der Anwender beginnt beim freien Scoring typischerweise unten links im XY-Feld und bewegt sich von dort langsam in andere musikalische Bereiche.

Insbesondere bei John Barry und John Williams ergibt sich dabei folgendes Verhalten:

- Innerhalb der ersten ungefähr 20 Prozent beider Achsen finden kaum wahrnehmbare musikalische Veränderungen statt.
- Teilweise entwickelt sich die Melodie etwas weiter, während die Harmonie weitgehend unverändert bleibt.
- Auch Bewegungen innerhalb des unteren Drittels des Feldes ergeben subjektiv zu wenig unterschiedliche musikalische Situationen.
- In höheren Feldbereichen finden dagegen deutlich häufiger wahrnehmbare Wechsel statt.
- Die musikalische Verteilung über das gesamte Feld wirkt unausgewogen.

Bei Jerry Goldsmith scheint die musikalische Veränderung bereits früher einzusetzen.

Diese Beobachtungen sollen reproduziert und hinsichtlich ihrer tatsächlichen Ursachen untersucht werden.

## 3. Musikalische Zielsetzung

Auch niedrige Intensitätsbereiche müssen ein differenziertes musikalisches Spektrum bieten.

Geringe Intensität darf nicht automatisch bedeuten:

- Stationäre Harmonik.
- Immer gleiche Akkorde.
- Fehlende musikalische Entwicklung.
- Geringe Auswahl an musikalischem Material.
- Kaum wahrnehmbare Reaktion auf Benutzereingaben.

Gerade für Hörspiel-Underscoring sind ruhige, subtile und differenzierte musikalische Situationen besonders wichtig.

Das Ziel ist keine gleichmäßige mathematische Verteilung von Akkordwechseln über das Feld, sondern eine musikalisch sinnvolle und stilistisch eigenständige Nutzbarkeit sämtlicher Feldbereiche.

## 4. Tatsächliche Feldbelegung untersuchen

Erstelle eine systematische Kartierung der musikalischen Materialverteilung aller acht Stilprofile.

John Barry, John Williams und Jerry Goldsmith sind zunächst besonders detailliert miteinander zu vergleichen.

Untersuche:

- Positionen und Verteilung der vorhandenen Materialanker.
- Anzahl der tatsächlich erreichbaren harmonischen Wendungen.
- Verteilung der Auswahlwahrscheinlichkeiten.
- Auswahlradien und Gewichtungsverfahren.
- Überlappungen und Lücken zwischen Materialbereichen.
- Dominanz einzelner Wendungen.
- Stationäre und mehrakkordige Vorlagen.
- Stilabhängige Unterschiede in der Feldbelegung.
- Möglicherweise vorhandenes, praktisch jedoch kaum erreichbares Material.

Prüfe insbesondere, ob bei Barry und Williams im unteren Feldbereich tatsächlich zu wenig geeignetes Material vorhanden ist oder vorhandenes Material durch die Auswahlmechanismen nicht ausreichend erreicht wird.

## 5. Vollständiges XY-Feld kartieren

Untersuche das gesamte Feld mit einem ausreichend feinen Positionsraster.

Den Bereich zwischen 0 und 35 Prozent beider Achsen besonders fein auflösen.

Erstelle aussagekräftige Visualisierungen beziehungsweise Heatmaps für:

- Effektive Materialauswahl.
- Erreichbare Wendungs-IDs.
- Dominierende Wendungen.
- Tatsächliche Akkordvielfalt.
- Harmonische Beweglichkeit.
- Musikalische Reaktion auf Positionsänderungen.
- Verweildauer in eröffnenden Akkordfeldern.
- Anteil stationärer Harmonik.
- Aktivität der musikalischen Rollen.

Unterscheide zwischen der theoretischen Materialverteilung, der tatsächlichen Auswahl und dem letztlich ausgegebenen MIDI-Material.

Eine große Anzahl theoretisch vorhandener Wendungen bedeutet nicht automatisch, dass der Anwender diese beim Spielen erreichen kann.

## 6. Typische Spielweise des Anwenders reproduzieren

Die bisherigen schnellen X-Fahrten bei Y = 80 Prozent bilden das aktuelle Problem nicht ausreichend ab.

Ergänze ausdrücklich folgende Szenarien:

- Start bei X = 0, Y = 0.
- Langsame Bewegung nach rechts bis X = 20 Prozent.
- Langsame Bewegung nach oben bis Y = 20 Prozent.
- Diagonale Bewegung von 0/0 nach 20/20.
- Bewegungen innerhalb des unteren Drittels.
- Langsames Durchfahren der gesamten X-Achse bei niedrigen Y-Werten.
- Langsames Durchfahren der Y-Achse bei niedrigen X-Werten.
- Kleine Rechteckfahrten im unteren linken Feldbereich.
- Vergleichbare Bewegungen in mittleren und hohen Feldbereichen.

Mehrere Seeds, unterschiedliche Verweildauern und relevante Wechselraster berücksichtigen.

Auch statische Positionen mit ausreichend langer autonomer Entwicklung untersuchen, um zwischen mangelnder Feldreaktion und mangelnder eigenständiger harmonischer Entwicklung unterscheiden zu können.

## 7. Auswahl und musikalische Ausführung getrennt analysieren

Ermittle, auf welcher Ebene die beobachtete Gleichförmigkeit entsteht:

- Unzureichende Materialbelegung.
- Zu stark konzentrierte Auswahlgewichte.
- Zu große wirksame Auswahlbereiche einzelner Wendungen.
- Zu geringe Sensitivität gegenüber Positionsänderungen.
- Wiederholte Auswahl identischer Wendungen.
- Unterschiedliche Wendungen mit ähnlichen Anfangsakkorden.
- Übermäßig lange eröffnende harmonische Felder.
- Auswirkungen der harmonischen Eintrittsentscheidung.
- Übermäßige Material-, Motiv- oder Tonerhaltung.

Berücksichtige ausdrücklich die Erkenntnisse der vorherigen Untersuchungen zur übermäßigen Verweildauer im ersten Akkordslot.

Es ist möglich, dass mehrere Ursachen gleichzeitig vorliegen.

## 8. Stilistische Qualität erhalten

John Barry und John Williams dürfen nicht durch pauschale Erhöhung der harmonischen Wechselhäufigkeit musikalisch verfälscht werden.

Untersuche vielmehr, ob das bereits erforschte stilistische Vokabular für ruhige musikalische Situationen ausreichend vorhanden, sinnvoll positioniert und praktisch erreichbar ist.

Auch innerhalb einer niedrigen Intensitätsstufe muss eine differenzierte musikalische Steuerung möglich sein.

Falls sich eine tatsächliche Lücke im harmonischen Vokabular herausstellt, diese konkret benennen und musikalisch begründen.

Nicht vorschnell neues Material hinzufügen, wenn das vorhandene Material lediglich unzureichend verteilt oder erreichbar ist.

## 9. Ergebnis und weiteres Vorgehen

Liefere einen nachvollziehbaren Untersuchungsbericht mit:

- Musikalischer Kartierung des XY-Feldes.
- Detailliertem Vergleich von Barry, Williams und Goldsmith.
- Nachgewiesenen Ursachen der schwachen Reaktionsfähigkeit im unteren Feldbereich.
- Konkreten Quellcodestellen und betroffenen Materialdefinitionen.
- Reproduzierbaren MIDI-Hörvergleichen.
- Priorisierten und möglichst einfachen Korrekturvorschlägen.

Beantworte insbesondere die Frage, ob das Problem durch eine unausgewogene Materialverteilung, die Auswahlentscheidung, die harmonische Verarbeitung oder eine Kombination dieser Faktoren entsteht.

Zunächst keine pauschalen Änderungen an der Engine, keine neuen Bedienelemente und keine weiteren Stabilisierungsschichten implementieren.

Die erfolgreich korrigierten Instrumentenübergänge und harmonischen Neustartfehler erhalten.

Das bestehende Release 4.0 bleibt unverändert.

Ziel ist ein über seine gesamte Fläche musikalisch lebendiges, differenziertes und intuitiv spielbares XY-Feld, insbesondere auch in den für Hörspiel-Underscoring wichtigen ruhigen Bereichen.