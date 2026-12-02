# STROMSCORE 4.0 – Entwicklungsauftrag 09
## Automatische musikalische Ausdrucksgestaltung

### 1. Ziel

Die bisherige automatische CC-Dynamik durch eine wesentlich natürlichere, musikalisch begründete Ausdrucksgestaltung ersetzen.

Keine zusätzliche konkurrierende CC-Automatik und keine zusätzlichen kreativen Regler.

Die vorhandene CC-Ausgabefunktion wird weiterentwickelt.

### 2. Musikalische Phrasierung

Individuelle Ausdrucksverläufe entsprechend der tatsächlichen musikalischen Funktion der Instrumentenrollen erzeugen.

Insbesondere berücksichtigen:

- Natürliche dynamische Bögen innerhalb gehaltener Töne und Akkorde.
- Musikalisches Anschwellen und Zurücknehmen.
- Phrasierung melodischer Gedanken.
- Legato-Verbindungen.
- Harmonische Spannungs- und Entspannungsverläufe.
- Musikalisch sinnvolle Akzentuierung.
- Unterschiedliche Ausdrucksverläufe gleichzeitig erklingender Rollen.
- Stiltypische Zurückhaltung und bewusst statische Klangflächen.

Keine gleichförmigen periodischen Lautstärkeschwankungen, keine künstlichen Zufallskurven und kein Pumpen.

Bei kurzen Artikulationen insbesondere die vorhandene Anschlagsdynamik berücksichtigen. Keine unnötigen schnellen CC-Schwankungen.

### 3. Intensität und Dichte

Die Y-Achse bleibt für die dramaturgische Intensität zuständig.

Sie darf die musikalische Ausdrucksgestaltung sinnvoll beeinflussen, soll jedoch nicht mehr als primäre globale CC-Lautstärkesteuerung sämtlicher Instrumentenrollen dienen.

DICHTE bleibt für den Umfang der musikalischen Ausgestaltung zuständig.

Keine Vermischung von Dichte, dramaturgischer Intensität, musikalischem Ausdruck und tatsächlicher Lautstärke.

### 4. Bestehende MIDI/CC-Konfiguration erhalten

Die vorhandene MIDI/CC-Oberfläche und deren Zuordnungsmöglichkeiten weiterverwenden.

Erhalten bleiben:

- Frei zuweisbare Controller für Dynamik und Ausdruck.
- Standardzuordnung CC1 und CC11.
- Individuelle Minimal- und Maximalwerte je MIDI-Kanal.
- Möglichkeit, einzelne Controller-Ausgaben zu deaktivieren.
- Bestehende MIDI-Eingangszuordnungen.
- Projektzustand und unabhängige Plugin-Instanzen.

CC1 und CC11 entsprechend ihren unterschiedlichen musikalischen Funktionen behandeln. Keine zwangsläufig identischen Kurven erzeugen.

Bei gemeinsam benutzten MIDI-Kanälen einen konsistenten musikalischen Verlauf gewährleisten. Keine konkurrierenden CC-Ausgaben verschiedener Rollen auf demselben Kanal.

### 5. Ein- und Abschaltung

Den vorhandenen CC-Ausgabeschalter weiterverwenden.

Die neue Ausdrucksautomatik vollständig ein- und abschaltbar gestalten.

Bei Abschaltung sämtliche zuvor durch die Ausdrucksautomatik gesteuerten Controller auf den betreffenden MIDI-Kanälen einmalig auf 127 zurücksetzen.

Dies gilt auch bei zuvor eingeschränkten CC-Wertebereichen.

Anschließend keine weiteren automatischen Ausdrucks-CCs senden.

Keine Rücksetzung fremder Controller und kein globales CC121.

Beim erneuten Einschalten die musikalisch sinnvolle Ausdrucksgestaltung wieder aufnehmen.

Die vorhandene optische Kennzeichnung des aktiven MIDI/CC-Ausgangs erhalten.

### 6. Organische musikalische Übergänge

Die neue Ausdrucksgestaltung mit den bereits vorhandenen harmonischen Bindungen, Figurenübergängen, Motivverläufen und Rollenentscheidungen koordinieren.

Beim Bewegen im XYZ-Feld oder Ändern der Dichte keine unnötigen abrupten CC-Sprünge erzeugen.

Auch Custom-Spielarten und gehaltene Harmonien berücksichtigen.

Bestehende Ein- und Ausblendungen bei Aufbau und Szenenende erhalten.

Keine umfangreiche neue Übergangsarchitektur entwickeln.

### 7. Schutz der musikalischen Substanz

Alle acht regulären Stilprofile und CUSTOM berücksichtigen.

Keine Veränderung der vorhandenen harmonischen Bibliotheken, musikalischen Identitäten oder stiltypischen Figuren allein zugunsten der Ausdrucksgestaltung.

Bei abgeschalteter CC-Automatik soll das bisherige musikalische Verhalten erhalten bleiben.

### 8. Offener technischer Befund

Den dokumentierten Live-/Export-Unterschied aus TESTBUILD_08.md bei Dark Synth, Swing und Tupfer-Ausgabe gezielt untersuchen und möglichst beheben.

Keine Abschwächung des bestehenden Vergleichstests.

Keine spekulativen Änderungen an anderen musikalischen Mechanismen.

### 9. Gezielte Abnahme

Insbesondere prüfen:

- Unterschiedliche musikalische Ausdrucksverläufe gleichzeitig aktiver Rollen.
- Gehaltene Töne und melodische Phrasen.
- Kurze und lange Artikulationen.
- Eingestellte CC-Wertebereiche.
- Gemeinsam verwendete MIDI-Kanäle.
- Einmalige vollständige Rücksetzung der gesteuerten Controller auf 127 beim Abschalten.
- Keine weiteren automatischen CC-Ausgaben im ausgeschalteten Zustand.
- Erneutes Einschalten.
- XYZ-Bewegungen, Dichte, Harmony Lock und CUSTOM.
- MIDI-Export und Projektwiederherstellung.
- Echtzeitgeeignete Verarbeitung ohne blockierende Operationen.

### 10. Entwicklungsrhythmus

Direkte Implementierung auf dem aktuellen Entwicklungsstand von develop/stromscore-4.0.

Ausschließlich gezielte lokale Funktions- und Regressionstests.

Keine allgemeine Architekturuntersuchung.

Keine vollständigen Windows-/Linux-/Sanitizer-Zyklen.

Kein separates Installationspaket.

Commit, Push und kompakter Umsetzungsbericht.

Version weiterhin 4.0 DEV. Kein Release und kein Tag.

Anschließend bereit für Auftrag 10 – bidirektionale Anbindung an STROMSCHLAG LIVE.