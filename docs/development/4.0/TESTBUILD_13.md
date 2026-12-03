# STROMSCORE 4.0 DEV – CUSTOM JAM testen

Basis f7ab04f, Runtime `0f2e78d`, qualifizierter Produkt-/Teststand `e068db0`. Auftrag 12 ist vom Anwender positiv abgenommen; keine weitere
Ausdrucksoptimierung. **[Windows-x64-VST3-DEV-Testbuild herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47192820231/artifacts/15768303237)**

Buildcommit **f52f55f**, qualifizierter Produkt-/Teststand **e068db0**.
GitHub-Anmeldung erforderlich; Artefakt verfügbar bis **2. Januar 2027**.
Enthalten: `Stromscore-v4.0-DEV-f52f55f-Windows-VST3.zip` und Prüfsummendatei.

Windows vollständig bestanden: **32/32 gezielte CTests** (251,93s), **9/9 echte LIVE-Gruppen**,
**pluginval Strictness 8 SUCCESS**, **7/7 Paketprüfer-Tests**, ZIP-Struktur/CRC/x64/Version.
Der neue native CUSTOM-JAM-Test bestand mit laufender Prozessorwiedergabe in 15,15s,
der bestehende GUI-/Dropdown-/Dragtest in 94,13s, jeweils beide Themes/Skalierungen.

SHA-256 des **inneren Installations-ZIP**:

```text
b594ce6296a429a481b7954159f6cd9682e3cf785ea4c5fdf8443afe4b1f7243
```

[CI-Lauf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47192820231) · [Originaltests und GUI-Bilder](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47192820231/artifacts/15769431248) · [pluginval-Protokolle](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47192820231/artifacts/15769001975).
Dauerhaft: [Ergebnis](auftrag13/validation/WINDOWS_RESULT.json), [vollständiges CI-Protokoll](auftrag13/validation/WINDOWS_LOG.txt), Run-/Job-/Artefaktmetadaten.

Das ZIP wurde im Windows-Runner vor dem Upload geprüft und der tatsächliche Upload anschließend
über die GitHub-API bestätigt. Der zusätzliche Rückdownload in diese Cloud wurde vom signierten
Artefaktspeicher mit „Forbidden“ abgelehnt; keine zweite lokale Paketprüfung wird behauptet.
Für den Anwender gilt der reguläre GitHub-Downloadlink oben.

## Installation

Studio One schließen. Das GitHub-Artefakt und das darin enthaltene Windows-VST3-ZIP
entpacken. Den vollständigen Ordner `Stromscore.vst3` nach
`C:\Program Files\Common Files\VST3\` kopieren und den bisherigen DEV-Ordner ersetzen.
Studio One starten, gegebenenfalls Plugins neu durchsuchen. Projekte zuvor sichern.

## Kurzer praktischer Test

1. CUSTOM-FELD öffnen und ein gefülltes Feld wählen. In EDIT wie bisher bearbeiten.
2. JAM anklicken: CUSTOM wird musikalisch aktiv. Der Hosttransport bleibt unverändert.
   Läuft Studio One bereits, laufen bestehende Figuren bis zum musikalischen Übergang weiter.
3. Im großen Feld klicken/ziehen. Der orange Spielpunkt bewegt sich, gespeicherte Punkte
   bleiben stehen. Orange Markierung/Region = Ziel, heller Ring = übernommenes Material;
   die vorhandene Statuszeile zeigt die ausstehende/spielende Auswahl.
4. UNRUHE zunächst AUS, dann langsam bis MAX: zusätzliche Spannung innerhalb derselben
   Spielart, gegebenenfalls kurze Streicherstöße auf KF und kurze Reibungsakzente auf TU.
   Diese beiden Ausgänge müssen passende Instrumente und erlaubte Register besitzen.
   Geschützte oder bereits belegte Spielweisen dürfen zurückhaltend bleiben.
5. Dasselbe mit dem Mausrad über dem JAM-Feld prüfen. Regler und Punktfarbe folgen.
   Feldwahl bleibt möglich; das Bearbeiten/Verschieben von Material ist gesperrt.
6. ZURÜCK zur Hauptansicht: XY und Custom-Unruhe bleiben konsistent. Ein normaler Stil
   verwendet wieder seinen unveränderten bisherigen Z-Wert. Wieder zum Builder und EDIT:
   Punktbearbeitung ist verfügbar, das Feld wurde nicht umorganisiert.
7. Projekt mit eigener Custom-Unruhe speichern/laden und beide Themes prüfen.
   ZURÜCK ist jetzt gleich hoch wie LADEN/SPEICHERN, orange beschriftet und neutral hinterlegt.

Der neue Parameter ist `customUnruhe`; die additive LIVE-Steuerung heißt `customUnrest`.
Bestehende LIVE-Z-Befehle bleiben unverändert. [LIVE-Schnittstelle](LIVE_INTERFACE.md).

[Bericht](IMPLEMENTATION_13.md) mit Nachweisen und Grenzen. Version 4.0 DEV,
kein Release/Tag. Nach dem Build Entwicklungsstopp zur praktischen Hörabnahme.
