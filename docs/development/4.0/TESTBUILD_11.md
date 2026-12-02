# STROMSCORE 4.0 DEV – gemeinsamer Hörtest nach Auftrag 11

Quell-/Teststand **0f1f580** (Produkt-Source identisch mit `be024c1`), Branch `develop/stromscore-4.0`. Auftrag 01–10 bleibt enthalten; neu:
überarbeitete CC-Ausdrucksgestaltung, korrigierte CC-Kanalauswahl und Custom-Bedienung.
Version **4.0 DEV**. Kein Release, kein Tag. Windows-Prüfung/Download wird nach
abgeschlossenem Workflow ergänzt; ein erzeugtes Artefakt allein ist keine Abnahme.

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
sieben Paketprüfer-Tests, Paketvalidierung und SHA-256 sind vorgesehen.
Keine komplette erneute Linux-/Sanitizer-Abnahme. LIVE-Schnittstelle und Custom-
Dateiformat bleiben unverändert; [LIVE-Aktivierung](LIVE_INTERFACE.md) wie bisher.

Noten, Velocity, Dauern, Harmonie, Vokabular und Dichte sind unverändert.
Klangliche Qualität und passende CC-Bereiche hängen vom externen Patch ab;
Daten-/GUI-Tests ersetzen die praktische musikalische Hörabnahme nicht.
