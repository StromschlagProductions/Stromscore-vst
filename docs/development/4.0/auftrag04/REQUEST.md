# STROMSCORE 4.0 – Entwicklungsauftrag 04
## Musikalische Identität und tatsächlicher Realisierungszustand

### 1. Ausgangsstand

Branch: `develop/stromscore-4.0`

Referenzcommit: `4c63314`

Produktquellstand: `2492ea7`

Auftrag 03 ist technisch abgeschlossen. Die praktische Hörabnahme steht noch aus.

Grundlagen sind MASTERPLAN.md, INVESTIGATION_02.md und IMPLEMENTATION_03.md.

### 2. Ziel

Eine gemeinsame technische Beschreibung der tatsächlich gespielten musikalischen Idee entwickeln.

Diese bildet die Grundlage für:

- ALTERNATIVE und ZURÜCK.
- Intelligente musikalische Weiterentwicklung.
- Harmony Lock.
- Global Musical Presence.
- Retrospektives Merken.
- Custom Style Builder.
- Spätere bidirektionale Remote-Schnittstelle.

Die bestehende Engine soll nicht durch eine neue Kompositionsengine ersetzt werden.

### 3. Musikalische Identität

Die musikalische Identität muss wesentlich aussagekräftiger sein als die bisherige Kombination aus Stil, XYZ, Variation und Abwechslung.

Soweit tatsächlich relevant und verfügbar, berücksichtigen:

- Stilidentität und interne Kompositionsstrategie.
- Tatsächlich beschlossene harmonische Wendung.
- Akkordfarben und harmonische Bindungen.
- Charakteristische Bassabsichten.
- Rhythmische und melodische Quellen.
- Arpeggio- und Sequenzfiguren.
- Rollenbeziehungen und zusammengehörige Schichten.
- Tatsächlich etabliertes Motivmaterial.
- Charaktertragende Eigenschaften und zulässige Entwicklungsräume.

Vorhandene musikalische Pläne und stabile Material-IDs wiederverwenden.

Die Identität darf nicht allein durch eine neue Zufallsnummer, Velocity-Abweichung oder einen wechselnden internen Planungsindex definiert werden.

### 4. Identität und Entwicklung voneinander trennen

Eine musikalische Idee kann sich weiterentwickeln, ohne ihre Identität zu verlieren.

Deshalb getrennt behandeln:

A – Beschlossene musikalische Identität.

B – Laufender Entwicklungszustand mit Phrasen, Phasen, Wiederkehr und Motivgeschichte.

C – Tatsächlicher Ausführungszustand mit MIDI-Notenbesitz und Transport.

D – Tatsächlich realisierter musikalischer Zustand.

Ein neues Motivfragment oder eine andere Akkordlage darf nicht automatisch als vollständig neue Spielart gelten.

Unabhängige Stimmenzustände und bestehende musikalische Gedächtnisse erhalten.

### 5. Tatsächlich geplantes und tatsächlich gehörtes Material unterscheiden

Eine ausgewählte musikalische Quelle ist nicht zwangsläufig hörbar geworden.

Dies wurde insbesondere bei den Bassuntersuchungen deutlich.

Das neue Modell muss deshalb unterscheiden können:

- Welche musikalischen Entscheidungen getroffen wurden.
- Welche Bestandteile tatsächlich zur Ausführung gelangten.
- Welche Bestandteile lediglich geplant, verworfen oder durch andere Entscheidungen ersetzt wurden.

Eine spätere MERKEN-Funktion muss auf tatsächlich gehörte musikalische Eigenschaften zugreifen können.

Keine vorzeitige Implementierung eines vollständigen Favoritensystems.

### 6. Alle acht Stilprofile berücksichtigen

Das Modell muss die vorhandenen individuellen musikalischen Fähigkeiten erhalten:

- Neutral.
- John Williams.
- John Barry.
- Jerry Goldsmith.
- Bernard Herrmann.
- Ennio Morricone.
- Dark Synth.
- 80s Pop-Rock.

Insbesondere unabhängige Pedale, harmonische Schichten, Polychorde, gebundene Töne, eigenständige Sequenzzyklen, Motivgedächtnisse und stiltypische rhythmische Beziehungen berücksichtigen.

Keine Reduktion aller musikalischen Ideen auf ein vereinfachtes Schema aus Akkordfolge und Standardbegleitung.

### 7. Vorbereitung der späteren Alternativen

Die nummerierte VARIATION-Auswahl soll zukünftig aus der Benutzeroberfläche verschwinden.

Verbindliches Bedienungsziel:

Der Anwender soll beim normalen Herumfahren im XYZ-Feld möglichst viel vom gesamten vorhandenen musikalischen Vokabular entdecken können, ohne zusätzliche technische Auswahlregler bedienen zu müssen.

ALTERNATIVE ist später eine freiwillige, bewusste Anforderung einer anderen musikalisch passenden Interpretation derselben Zielstimmung.

Das Identitätsmodell soll ermöglichen, echte musikalische Unterschiede von bedeutungslosen Änderungen interner Auswahlschlüssel zu unterscheiden.

Noch keine neue Kandidatenauswahl implementieren.

### 8. Technische Anforderungen

- Begrenzte, echtzeitgeeignete Datenstrukturen.
- Keine dynamischen Allokationen oder blockierenden Synchronisierungen im Audiothread.
- Keine zweite Notenverwaltung.
- Keine zweite Zeitbasis.
- Keine unnötige Duplizierung vorhandener musikalischer Pläne.
- Keine dauerhaft gespeicherten temporären Quellzeiger.
- Konsistente Zustandsbeschreibung bei musikalischen Übergaben.
- Unabhängige Plugin-Instanzen.
- Deterministisches Verhalten bei identischen vollständigen Eingabe- und Transportverläufen.

Die in Auftrag 03 eingeführte Übergabsicht berücksichtigen, aber noch nicht auf weitere Instrumentenrollen ausweiten.

Nur diejenigen gemeinsamen Strukturen einführen, für die bereits konkrete musikalische Verbraucher oder überprüfbare Diagnoseanforderungen bestehen.

### 9. Musikalische Regression

Dieser Auftrag darf das bisherige musikalische Verhalten nicht verändern.

Vorher/Nachher-Vergleiche mit dem tatsächlichen Produktstand aus Auftrag 03 durchführen.

Statische und dynamische XYZ-Verläufe sämtlicher Stilprofile berücksichtigen.

Vollständige MIDI-Ereignisströme einschließlich Controllerdaten sollen unverändert bleiben.

Die neu eingeführten Dark-Synth-Bassübergänge ausdrücklich als aktuellen Referenzstand schützen.

Zusätzlich anhand konkreter musikalischer Verläufe nachweisen:

- Welche Identität beschrieben wird.
- Welche Entwicklung innerhalb derselben Identität stattfindet.
- Wann eine tatsächlich andere musikalische Idee entsteht.
- Welche geplanten Bestandteile hörbar realisiert wurden.
- Ob unabhängige Stimmen und Motive korrekt beschrieben werden.

### 10. Grenzen des Auftrags

Noch keine Änderungen an der Benutzeroberfläche.

VARIATION und ABWECHSLUNG bleiben vorerst unverändert.

Keine Implementierung von ALTERNATIVE, Harmony Lock, Präsenz, Favoriten, Custom-Feld oder Remote.

Kein neues musikalisches Auswahlverhalten.

Keine vorsorgliche universelle Kompositionsplattform entwickeln.

### 11. Abschluss

Implementierung, geeignete Tests und deutschsprachige Dokumentation auf dem Entwicklungsbranch sichern und zu GitHub pushen.

Im Abschlussbericht anhand konkreter Beispiele darstellen, wie eine musikalische Identität jetzt beschrieben wird und welche Informationen für die Folgefunktionen noch fehlen.

Empfehlung für Auftrag 05 – ALTERNATIVE und ZURÜCK – erarbeiten.

Da keine hörbare Produktänderung beabsichtigt ist, ist kein gesonderter Windows-Testbuild für den Anwender erforderlich. Notwendige technische Build- und Regressionstests trotzdem durchführen.

Keine Veröffentlichung, kein Tag. Version bleibt 4.0 DEV.