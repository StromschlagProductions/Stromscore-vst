# STROMSCORE 4.0 DEV – gemeinsamer Hörtest nach Auftrag 11

Quell-/Teststand **0f1f580** (Produkt-Source identisch mit `be024c1`), Branch `develop/stromscore-4.0`. Auftrag 01–10 bleibt enthalten; neu:
überarbeitete CC-Ausdrucksgestaltung, korrigierte CC-Kanalauswahl und Custom-Bedienung.
Version **4.0 DEV**. Kein Release, kein Tag.

## Ergebnis und Download

[Windows-x64-VST3-DEV-ZIP herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46964661771/artifacts/15654671372)

GitHub-Anmeldung erforderlich; Artefakt verfügbar bis **1. Januar 2027**.
Enthalten: `Stromscore-v4.0-DEV-f981bfa-Windows-VST3.zip` und Prüfsummendatei.
Buildcommit **f981bfa**, Produkt-Source identisch mit **be024c1**,
gezielt qualifizierter Tests-/Source-Stand **0f1f580**.

**Windows vollständig grün:** 29/29 gezielte CTest-Prüfungen (306,28 Sekunden),
9/9 echte LIVE-Gruppen, pluginval Strictness 8, 7/7 Paketprüfer-Tests sowie
ZIP-Struktur, CRC, Windows-x64-Identität und Version. Der echte Maus-/Dropdown-/
Dragtest bestand unter Windows in95,77 Sekunden für beide Themes/Skalierungen.

SHA-256 des **inneren Installations-ZIP**:

```text
66750c23f39e5735afcbddbe5b98485c9cc0e356abef8d767abc2bc58031f698
```

[CI-Lauf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46964661771),
[gezielte Originalprüfungen einschließlich GUI-Bilder](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46964661771/artifacts/15651997832),
[pluginval-Protokolle](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46964661771/artifacts/15654372201).
Dauerhaft archiviert: [Prüfergebnis](auftrag11/validation/WINDOWS_RESULT.json),
[vollständiges CI-Protokoll](auftrag11/validation/WINDOWS_LOG.txt), Job-/Artefaktmetadaten.


## Installation

Studio One schließen. Das innere Windows-VST3-ZIP entpacken und den vollständigen
Ordner `Stromscore.vst3` nach `C:\Program Files\Common Files\VST3\` kopieren;
vorhandenen DEV-Ordner ersetzen. Studio One starten und gegebenenfalls Plugins
neu durchsuchen lassen. Bestehende eigene Projekte vorher separat sichern.

## Kurzer praktischer Test

1. MIDI / CC → „Ausgang: CC-Bereiche …“. Das Kanalmenü öffnen und verschiedene
   der 16 Kanäle auswählen; das Bereichsfenster bleibt offen. Werte je Kanal
   einstellen, Projekt speichern und erneut laden.
2. Für lange Streicher zunächst Dynamik CC1 und Ausdruck CC11 wählen, Bereiche
   beispielsweise 60–127, „CC-Ausgabe für alle Kanäle“ aktivieren. Externe Library
   muss diese Zuordnung tatsächlich unterstützen. Ruhiges XYZ mit kräftigem XYZ
   vergleichen; jeweils mindestens 16–32 Takte laufen lassen. DICHTE unverändert
   lassen. Langfläche, Bass und anschließend Melodie/Gegenstimme getrennt anhören.
3. Gebundene Harmoniewechsel prüfen: kein künstlich neuer Fade-in bei jedem
   Akkord. Lange Basspedale bleiben stabiler. Kurze Artikulationen werden weiterhin
   überwiegend mit ihrer unveränderten Anschlagsdynamik gestaltet.
4. CC-Ausgabe abschalten: die eigenen gesteuerten Controller erhalten einmal127,
   dann endet die automatische Ausgabe. Die gespeicherten Bereiche bleiben erhalten.
5. CUSTOM-FELD: direkt sichtbare, scrollbare Merkliste; neueste Spielarten oben.
   Eintrag auswählen, weitere Spielart merken: Auswahl bleibt derselben Identität
   zugeordnet. HINZUFÜGEN/VERGESSEN beziehen sich auf diesen Eintrag.
6. Einen Feldpunkt mehrere Sekunden ziehen und an einer neuen Position loslassen.
   Der Punkt bleibt während des Ziehens stabil, die gewählte Position wird übernommen.
   Vollständigen Namen/Herkunft im rechten Bereich und Tooltip prüfen; ZURÜCK oben rechts.
   Dunkles/helles Theme und übliche Fenstergröße testen.

[A/B-MIDI-Hörbeispiele](auftrag11/validation/EXPRESSION11_MIDI_AB.zip) und
[vollständige zeitliche CC-Kurven](auftrag11/validation/EXPRESSION11_FULL_CURVES.pdf)
zeigen dieselben Noten vor/nach der CC-Überarbeitung. Jeweils nur eine Fassung abspielen.
Kanäle1–9: LF, KF, LB, KB, AR, TU, ST, GS, HM. Keine fremden Original-MIDIs enthalten.

## Prüfumfang und Grenzen

Gezielte lokale Funktions-/GUI-Tests und gemeinsamer Windows-x64-Build mit29
gezielten CTest-Gruppen, echtem LIVE-Ende-zu-Ende-Test, pluginval Strictness8,
sieben Paketprüfer-Tests, Paketvalidierung und SHA-256 sind bestanden.
Keine komplette erneute Linux-/Sanitizer-Abnahme. LIVE-Schnittstelle und Custom-
Dateiformat bleiben unverändert; [LIVE-Aktivierung](LIVE_INTERFACE.md) wie bisher.

Noten, Velocity, Dauern, Harmonie, Vokabular und Dichte sind unverändert.
Klangliche Qualität und passende CC-Bereiche hängen vom externen Patch ab;
Daten-/GUI-Tests ersetzen die praktische musikalische Hörabnahme nicht.

Das Paket wurde im Windows-Runner vor dem Upload geprüft und der tatsächliche
Upload anschließend über die GitHub-API bestätigt. Der zusätzliche Rückdownload
in diese Cloud scheitert an „Forbidden“ vom signierten Artefaktspeicher; deshalb
wird kein zweiter lokaler Readback behauptet. Der obige reguläre GitHub-Link ist
für die Anwender-Hörabnahme vorgesehen.
