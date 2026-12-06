# Separater Fehler: MERKEN nach Lang-/Kurz-Rückkehr

Reproduziert im tatsächlichen Generator mit einer vom Benutzer definierten achttaktigen Mollfolge, D/100BPM/4/4, ohne erzwungenen Katalogindex. Bass AUTO: Y20→95→20; Fläche ausdrücklich gehalten→Puls→gehalten. Originale Note-ons zeigen zuletzt LF beiq16,375, KF beiq16, LB beiq17 und KB beiq16.

Vorher speichert `captureCustomIdentity` trotzdem PadPulse3/BassEighth4. Die Schleife über neun Ausgänge verarbeitet die älteren Kurzrollen nach den neueren Langrollen; Arrayreihenfolge wird fälschlich als musikalische Aktualität behandelt. [Negativer Regressionstest](before.log).

Die gemeinsame Erfassung ermittelt jetzt die zeitlich jüngste tatsächlich physisch gespielte Spielweise des jeweiligen Lang-/Kurz-Paares. Profil, Aufführungsepoche und harmonischer Bezug müssen weiterhin stimmen. Neue nicht-stockgebundene Quellen werden nicht zu alten Stockmustern umgedeutet. Gleichzeitige Anschläge behalten die bestehende deterministische Kurzrollen-Priorität. Es werden weder Noten erzeugt noch Gate-, Besitz-, Auswahl- oder Timingregeln verändert.

Nachher: PadHeld1/BassHeld1 stimmen mit den tatsächlichen jüngsten MIDI-Anschlägen überein; Materialhash gültig. [Positiver Regressionstest](after.log). Der öffentliche Regressionstest ist CustomCaptureRecency. Zusätzlich prüft M6 später das Merken der tatsächlich gehörten Zwischen-Spielweise und ihrer gehaltenen Rückkehr.

Dieser Datenerfassungsfehler ist unabhängig von den74 in der Übergabeprüfung eingeordneten Rest-Gate-/Ganzzellensituationen. Keine zusätzlichen Aussetzer wurden daraus abgeleitet. Bereits gespeicherte Identitäten werden nicht stillschweigend umgeschrieben.
