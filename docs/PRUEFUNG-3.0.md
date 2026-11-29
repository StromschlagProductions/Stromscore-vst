# STROMSCORE 3.0 – Abschlussprüfung

## Umfang

Ausgangspunkt: `ce7ffeb` auf `develop/composition-core-prototype`. Der musikalische Umfang ist durch den Auftraggeber abgenommen. Keine neuen musikalischen Regeln oder Funktionen. Abschlussänderungen: Menü-/Hostbeschriftung Stil, Version 3.0, Release-Dokumentation, aktuelle echte GUI-Screenshots und technische Regressionen. Die interne Parameter-ID `komponist` und Plugin-IDs bleiben erhalten.

## Vorgesehene Freigabeprüfungen

- Windows x64 Release: vollständiger Build und CTest, pluginval Strictness 8 mit abgewartetem Prozess und explizitem SUCCESS-Nachweis.
- Linux: vollständige Engine-Suite mit ASan/UBSan; vollständiger JUCE-Prozessor-/Engine-Build mit CTest und vorhandenen C-/C++-Heap-Wächtern unter Xvfb.
- Zusätzliche Produktionsmatrix: 64 Fälle (16 Kanäle × Drums ein/aus × CC ein/aus), jeweils 80 simulierte Takte mit wiederholtem Wechsel Dark Synth → Neutral → Barry → Herrmann → Goldsmith. Bass solo, alle Rollen auf demselben Zielkanal, keine doppelten/offenen Noten nach Stopp; alle sieben Range-Schalter und Grenzen während der Wechsel und nach State-Roundtrip, unabhängige Instanz.
- Vorhandene Drum-Tests decken gemeinsame Note-Ownership, Mute/Solo, Abhörsteuerung, Kanalüberschneidungen und Live-/Exportgleichheit ab. Vorhandene CC-Tests prüfen Abschaltreset und Instanztrennung.
- Sieben Python-Tests des Paketprüfers; anschließend konkrete Release-ZIP mit CRC, sicheren Pfaden, AMD64-Binärformat, VST3-Version und SHA-256.
- Screenshots aus dem echten Editor mit Version 3.0; Hersteller Stromschlag Audio.

Die konkreten Ergebnisse stehen in den zugehörigen GitHub-Actions-Läufen. Der Release-Workflow blockiert die Veröffentlichung technisch, bis Windows-Prüfungen und die Linux-Abnahme desselben Commits erfolgreich abgeschlossen sind. Ein gestarteter Lauf ist kein bestandener Test.

Beim Abschlusscheck wurde das frühere 15-Minuten-Limit des Sanitizer-Jobs während des Builds erreicht (82 %). Dieser Abbruch ist kein bestandener Speichertest. Die Zeitlimits der gewachsenen Linux-Suite sind deshalb auf 60 Minuten erhöht; kein Test wird entfernt oder abgeschwächt.

## Dokumentationsprüfung und Grenzen

`OPEN_TECHNICAL_CASES_e6e9ca3.md` verlangt eine gezielte Untersuchung vor dem Produktionsstand. Die neue Matrix erweitert die vorhandenen Prozessorprüfungen um die berichteten Kanal-/Range-Symptome. Sie prüft den aktuellen Stand; die statische Gegenprüfung von 79149df/f57c62a/e6e9ca3/ce7ffeb ergab identische Parameterdefinitionen und Zuweisungen für Kanal-/Range-Status. Sie ist kein dynamischer historischer Ursachenvergleich und kein Studio-One-Langzeittest mit externen Libraries. Ein fehlender Host-Stacktrace lässt die frühere Pluginfehlermeldung ungeklärt. Die korrigierte negative Arpeggio-Indizierung wird nicht als bewiesene Hostfehlerursache ausgegeben.

Die dokumentierten Range-Vorgaben sind für die ersten sechs Bereiche ausgeschaltet und für Melodie eingeschaltet; das ist kein nachträglicher Zustandsverlust. Explizit aktivierte Grenzen müssen den neuen Test bestehen. Eine versehentlich veränderte Bassoktave kann hörbare Stille erklären, ist aber kein Beweis für alle früheren Beobachtungen.

Historische Forschungspläne und P1/P2/P3-Erweiterungslisten bleiben als Entwicklungsgeschichte erhalten und sind kein Auftrag für zusätzliche Funktionen. Die musikalische Abnahme gilt durch den aktuellen Abschlussauftrag. Die vorhandenen Performance-Messungen (`development/REALTIME_PERFORMANCE.md`, Goldsmith P1) bleiben mit ihren Grenzen gültig: keine garantierte maximale Callback-Dauer, insbesondere keine allgemeine Freigabe für 64/128 Samples. Keine spekulative Stabilitätsrefaktorierung.

## Vorprüfung

Windows-Vorprüfung 46287998116: 67/68 Tests bestanden, darunter die neue Produktionsmatrix mit 64 Kanal-/Zustandsfällen. Ein vorhandener GUI-Test erwartete noch die alte Beschriftung KOMPONIST; seine Erwartung ist auf STIL korrigiert. Die eigentliche Geometrie-, Profil-ID- und Skalierungsprüfung bleibt bestehen. Die finale Abnahme führt die gesamte Suite erneut aus.

## Historischer Windows-Nachweis vor Übernahme der Rettungskorrekturen

Geprüfter Quellstand: `24a9eb48c4420be9fb0c35babf3dab9865860a37`.

[Windows-Release-Lauf 46289802989](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46289802989): Regressionstests, Herstelleridentität, Screenshot-Version, VST3-/Windows-Versionsmetadaten, pluginval Strictness 8, sieben Paketprüfer-Tests und konkrete Installations-ZIP-Prüfung erfolgreich. Das heruntergeladene pluginval-Protokoll enthält `Strictness level: 8` und `SUCCESS`.

Das Windows-Testbuild-Artefakt wurde zusätzlich lokal nachkontrolliert: SHA-256 stimmt; ZIP-Struktur, CRC, Windows-AMD64-Identität und Version 3.0 sind gültig. Beide Oberflächenvarianten wurden visuell auf STIL und v3.0 geprüft.

SHA-256 von `Stromscore-v3.0-Windows-VST3.zip`:

```text
51daeb12e363aabfc765cac86c917bcb50bd691e327ce0eedabd1b842391dc17
```

## Fortgesetzter technischer Abschluss

Die folgenden Nachweise ersetzen für den konsolidierten Produktquellstand a854833 die frühere Windows-Datei. Die zwei geretteten Produktkorrekturen betreffen gemeinsame MIDI-Notenansprüche und die Lebensdauer geöffneter Einstellungsfenster. Vollständige Methodik, Ergebnisse, historische Fehler und verbleibende Grenzen: [TECHNICAL_REVIEW](production/3.0/TECHNICAL_REVIEW.md) und [PERFORMANCE](production/3.0/PERFORMANCE.md).

Windows 46296888577: 74/74 Tests, pluginval Strictness 8 und Paketprüfungen bestanden. Linux 46296885901: tatsächlicher Prozessor Release 22/22 und ASan/UBSan 22/22 bestanden; Kern zunächst 70/72. Die zwei historischen Vergleiche bestehen nach nachgewiesener O1/O2-Prüfkonfigurationskorrektur vollständig in Lauf 46300999613. Damit 72/72 eindeutige instrumentierte Kernprüfungen bestanden, ohne ausgelassene Fälle. Zusammenführung, genaue Produktquellen und verbleibende Grenzen: [QUALIFICATION.json](production/3.0/QUALIFICATION.json).

Vor der Veröffentlichung geprüftes Windows-Paket SHA-256: `a5e14d96d95784cd328b5d483843c1fc613cdd92106f2e804d5499fcc236c64f`.

## Öffentliche Veröffentlichung 3.0

Releasequellstand und unveränderter Tag `v3.0`: `fd8df906618eaa4c7cf012ec0ef54eb842917160`. [Windows-Release-Lauf 46304668774](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46304668774): 74/74 Tests, pluginval Strictness 8 und Paketprüfung erfolgreich. [Linux-Bestätigung auf demselben main-Commit](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46304665552): beide vollständigen historischen Vergleiche bestanden. Die übrigen 70 Kern- und 22/22 Prozessor-/Sanitizerprüfungen bleiben für den identischen Produktquellbaum gültig. Keine Prüfung wurde ausgelassen.

Das tatsächlich öffentliche ZIP wurde heruntergeladen und geprüft; sein SHA-256 stimmt mit dem hochgeladenen GitHub-Asset und der veröffentlichten SHA-Datei überein:

```text
2e40b308f19fabc18cf05fe935aa88bcc88b47b9ba430ac310074b87295fb368  Stromscore-v3.0-Windows-VST3.zip
```

Die oben dokumentierten früheren Paketprüfsummen gehören zu Vorprüfungen. Maßgeblich für das veröffentlichte Installationspaket ist diese Prüfsumme. [Download](https://github.com/StromschlagProductions/Stromscore-vst/releases/download/v3.0/Stromscore-v3.0-Windows-VST3.zip) · [Release](https://github.com/StromschlagProductions/Stromscore-vst/releases/tag/v3.0). Vollständiger Veröffentlichungsnachweis: `production/3.0/PUBLICATION.json`. Website-Repository unverändert; Stromscore bleibt ausdrücklich von Homepage und Gesamtbundle ausgeschlossen.
