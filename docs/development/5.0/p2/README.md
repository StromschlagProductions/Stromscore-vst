# STROMSCORE 5.0 DEV P2 – Automatic Articulations

Runtime **97f5f0f** auf P1 `852703c`, Branch `develop/orchestral-colours-p2`. Technisch geprüft; akustische Studio-One-Abnahme ausstehend.

- [Geprüfter Windows-x64-VST3-Download, Installation und Prüfnachweise](WINDOWS.md).
- [Kurze Studio-One-Hörtestanleitung](HOERTEST.md), einschließlich C-2-bis-F♯-2-Belegung und offener Patch-Eigenschaften.
- [Implementierungsbericht](RUNTIME.md): technische Identität, Besitz, Vorlauf, sieben editierbare Funktionen, drei Foundations-Vorlagen.
- [Performance und exakte P1-Regressionsnachweise](PERFORMANCE.md).
- [MIDI-A/B als ZIP](P2_MIDI_AB.zip) und [Erläuterung](listening/README.md).
- [Tatsächlich gerenderte Oberfläche dunkel](screenshots/articulations-dark.png) / [hell](screenshots/articulations-light.png).

Auto ist standardmäßig AUS. Die mitgeteilten Foundations-Tasten sind bestätigt; Sample-Umschaltverhalten und erforderlicher Vorlauf werden weiterhin als Arbeitshypothesen behandelt. Das offizielle Release und die unabhängige 4.x-Linie wurden nicht verändert.

## Archivierte Vorbereitung

Die folgenden Abschnitte und die damaligen Planungsdokumente beziehen sich auf den früheren Vorbereitungsauftrag. Seine damalige Implementierungssperre wurde durch den nachfolgenden Anwenderauftrag aufgehoben; der aktuelle Stand wird oben und in RUNTIME.md beschrieben. Das alte Patchprüfpaket bleibt unverändert als manuell konfigurierbares Werkzeug erhalten.

9. Dezember 2026. Runtime-Referenz **852703cc13b28e931b0f272ee837365a407ba6b4**, Dokumentationsstand P1 **252226f**. Die praktische P1-Orchester-Hörabnahme wird hier nicht als abgeschlossen vorausgesetzt.

Dieser Schritt bereitet die Patchprüfung und den konkreten Implementierungsplan vor. **Keine Runtime-/GUI-Änderung, keine geänderte Instrumentenzuweisung und kein Windows-Build.** Die unabhängige 4.x-Linie bleibt unverändert. Auch das Offline-Prüfwerkzeug ist kein Bestandteil der Plugin-Oberfläche.

## Direkt verwendbar

- [Prüfpaket als ZIP](P2_PATCHPRUEFUNG.zip): entpacken, Anleitung lesen, `patchtest/PATCHTEST_KONFIGURIEREN.html` lokal im Browser öffnen. Keine Installation oder Internetverbindung erforderlich. Die beiden tatsächlichen Patch-Keyswitches eintragen und die MIDI-Datei speichern. Keine Taste ist vorausgefüllt.
- [Praktische Studio-One-Anleitung](PATCHTEST_ANLEITUNG.md): Abbey Road One – Orchestral Foundations Horns als erste Referenz; dieselbe Prüfung ist später für BBC Symphony Orchestra Professional wiederholbar.
- [Musikreferenz ohne jeden Keyswitch](patchtest/00_HORNS_MUSIK_OHNE_KEYSWITCH.mid): direkt in Studio One importierbar. Dient bereits vor bekannter Zuordnung zur Register-/Routing-/Manuellprüfung; beweist allein keine Umschaltung.
- [Leere Ergebnistabelle](patchtest/ERGEBNISSE_LEER.csv) und [leere eigene Zuordnung](patchtest/patchprofil_LEER.json). Kein als getestet ausgegebenes Herstellerprofil.

## Konkreter P2-Plan

- [Architektur und aufeinander aufbauende Umsetzung](IMPLEMENTIERUNGSPLAN.md): abstrakte Absicht, technische Ziele, Notenbesitz, Vorlauf, Transport, Export und gezielte Abnahme.
- [Kompakte instrumentenspezifische GUI](GUI_KONZEPT.md): ARTIKULATIONEN im vorhandenen Kasten; die identischen Außenkanten bleiben erhalten.
- [Geprüfte mitgelieferte und eigene Instrumentenprofile](INSTRUMENTENPROFILE.md): verbindliche Priorität der sechs ARO-Patches, individuelle Bearbeitung und Speichern, tatsächliche Artikulationsverfügbarkeit und geprüfte Umschalteigenschaften. Anwenderzuordnungen stehen noch aus; keine geratenen Defaults.
- [Tatsächliche P1-Codeverträge](CODE_ABGLEICH.md): feste Runtime-Referenzen statt überholter Neuner-Layout-Annahmen der ursprünglichen Studie.
- [Technische Prüfung der gelieferten Dateien](VALIDIERUNG.md): reproduzierbare Checks und Grenzen. Akustische Ergebnisse bleiben ausdrücklich offen.

Die Musikreferenz umfasst 32 Takte bei 100 BPM, 4/4, 960 PPQ (76,8 Sekunden). Der Konfigurator erstellt daraus einen einzelnen geordneten SMF-Typ-0-Strom mit Musik- und technischen Noten auf dem ausdrücklich gewählten Zielkanal. Er erzeugt keine CC-, Program- oder Bankwechsel. Unterschiedliche gleichzeitig gewünschte Artikulationen sind bewusst ein Prüfgegenstand, keine behauptete Fähigkeit eines einzelnen Patches.

**Nächster Schritt:** Anwenderprüfung des tatsächlichen Horns-Patches und Rückmeldung der ausgefüllten Zuordnung/Ergebnistabelle. Erst danach die begrenzte automatische Steuerung der drei neuen Blechgruppen implementieren. Nicht automatisch auf Streicher, Piano, Bass oder andere Rollen ausweiten.
