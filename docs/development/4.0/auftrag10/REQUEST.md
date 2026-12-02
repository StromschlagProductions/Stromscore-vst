# STROMSCORE 4.0 – Auftrag 10
## Bidirektionale Anbindung an STROMSCHLAG LIVE

### Ausgangsstand

STROMSCORE: `4753281`, Branch `develop/stromscore-4.0`.

Partnerprojekt: `StromschlagProductions/Stromschlag-Live`, bestehender Prototyp 0.1 DEV.

Die vorhandene Architektur und Dokumentation beider Repositories berücksichtigen.

### 1. Ziel

STROMSCORE soll vollständig bidirektional mit dem lokalen Windows-Server von STROMSCHLAG LIVE kommunizieren können.

Die iPad-Oberfläche soll die tatsächlich in STROMSCORE vorhandenen musikalischen Zustände anzeigen und die dafür vorgesehenen Parameter fernsteuern können.

Keine simulierten musikalischen Rückmeldungen im realen Verbindungsbetrieb.

Keine Änderungen an der musikalischen Kompositionslogik.

### 2. Fernsteuerbare Funktionen

- X – Färbung.
- Y – Intensität.
- Z – Unruhe.
- DICHTE.
- HARMONIE HALTEN.
- ALTERNATIVE und ZURÜCK.
- Stilauswahl.
- Auswahl eines bereits vorhandenen Custom-Feldes.

Dieselben vorhandenen Parameter und Befehlswege wie bei der lokalen Bedienung verwenden.

Keine konkurrierenden Fernsteuerungsparameter einführen.

### 3. Tatsächliche Rückmeldungen

An STROMSCHLAG LIVE übertragen:

- Aktuelle XYZ-Werte.
- Dichte.
- Gewählter Stil.
- Tatsächlich verwendetes Custom-Feld.
- Namen und Positionen seiner Stimmungspunkte.
- Exakte Voronoi-Einflussbereiche.
- Aktuell angeforderte und tatsächlich musikalisch übernommene Spielart.
- Status ausstehender musikalischer Übergänge.
- Tonart.
- Aktueller harmonischer Zustand.
- Harmoniesperre.
- Aktivitätsinformationen der neun musikalischen Rollen.
- Status von ALTERNATIVE und ZURÜCK.
- Wiedergabe- und Verbindungszustand.

Die bereits vorhandene Funktion `customFieldDescription()` und das bestehende Schema `stromscore.custom-field.live/1` sinnvoll weiterverwenden.

Keine zweite Berechnung der Custom-Feldgeometrie in der iPad-Anwendung erforderlich machen.

### 4. Bidirektionale Bedienung

Änderungen an der lokalen STROMSCORE-Oberfläche, über den physischen MIDI-Controller oder durch DAW-Automation müssen auch auf dem iPad sichtbar werden.

Änderungen auf dem iPad müssen in STROMSCORE und dessen Oberfläche wirksam werden.

Keine Rückkopplungsschleifen, unkontrollierten Parameterwiederholungen oder konkurrierenden Zustände.

STROMSCORE bleibt die maßgebliche Quelle für den tatsächlichen musikalischen Zustand.

### 5. Technische Kommunikation

Eine schlanke lokale Kommunikationsschnittstelle zwischen dem Plugin und dem Windows-Server entwickeln.

Bevorzugt eine ausschließlich an Loopback gebundene Verbindung zwischen beiden Windows-Komponenten. STROMSCHLAG LIVE übernimmt die vorhandene WLAN-Kommunikation mit dem iPad.

Ein versioniertes, verständliches Nachrichtenprotokoll definieren und dokumentieren.

Die konkrete Transporttechnik anhand der vorhandenen JUCE- und Node.js-Architektur wählen.

Verbindungsaufbau, Wiederverbindung, eindeutige Instanzzuordnung und grundlegende lokale Zugriffskontrolle berücksichtigen.

Bei mehreren Plugin-Instanzen niemals versehentlich sämtliche Instanzen gleichzeitig steuern.

### 6. Echtzeitsicherheit

Keine Netzwerkoperationen im Audiothread.

Keine blockierenden Operationen, dynamischen Speicherallokationen oder JSON-Verarbeitung im Audiothread.

Die bereits vorhandenen konsistenten Zustandskopien und Mailbox-Mechanismen verwenden.

Häufige XYZ-Bewegungen sinnvoll zusammenfassen, ohne die Bedienung spürbar zu verzögern.

Bei Verbindungsabbruch läuft STROMSCORE unverändert weiter. Lokale Bedienung und physischer MIDI-Controller bleiben funktionsfähig.

Keine nachträgliche Ausführung veralteter Remote-Befehle nach Wiederverbindung.

Die Schnittstelle muss vollständig deaktivierbar sein und darf im normalen Studiobetrieb keine Verbindung voraussetzen.

### 7. Zuständigkeiten

STROMSCORE bleibt ausschließlich musikalischer Generator.

Die folgenden Funktionen gehören nicht in das Plugin:

- Storyboard-Wiedergabe.
- Präsentations- und Szenenverwaltung.
- Hörspiel-Audiowiedergabe.
- Mixer-Lautstärkesteuerung von Studio One.
- Eigenständige Audioengine.

Diese Aufgaben bleiben bei STROMSCHLAG LIVE beziehungsweise Studio One.

### 8. Übergabe an das Partnerprojekt

Ein vollständiges deutschsprachiges Schnittstellendokument erstellen.

Darin enthalten:

- Verbindungsaufbau.
- Nachrichtenformate.
- Steuerbefehle.
- Zustandsmeldungen.
- Instanzidentifikation.
- Wertebereiche.
- Custom-Feldbeschreibung.
- Fehler- und Wiederverbindungsverhalten.
- Konkrete Nachrichtenbeispiele.

Zusätzlich einen kleinen funktionsfähigen Testclient bereitstellen, der die tatsächliche Kommunikation mit STROMSCORE demonstriert.

Das Partnerrepository STROMSCHLAG LIVE noch nicht selbst verändern. Dessen Integration erfolgt durch den dort zuständigen Codex anhand dieses Schnittstellenvertrags.

### 9. Gezielte Abnahme

Fernsteuerung und Rückmeldung einschließlich Custom-Feld, Dichte, Unruhe und Harmoniesperre prüfen.

Verbindungsunterbrechung, Wiederverbindung, mehrere Instanzen und schnelle Parameterbewegungen berücksichtigen.

Unveränderte musikalische Ausgabe ohne Remote-Eingriffe nachweisen.

### 10. Entwicklungsrhythmus

Direkte Implementierung mit gezielten lokalen Funktions- und Regressionstests.

Keine allgemeine Architekturuntersuchung.

Keine vollständigen CI-/Windows-/Sanitizer-Zyklen.

Kein separates Installationspaket.

Commit, Push, Schnittstellendokument und kompakter Abschlussbericht.

Version weiterhin 4.0 DEV. Kein Release und kein Tag.