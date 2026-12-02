# Auftrag 12 – gesicherter Umsetzungsstand

Basis49cb06e/f981bfa auf develop/stromscore-4.0. Vollständiger AuftragREQUEST.md.
Negative musikalische Abnahme von Auftrag11 ausdrücklich berücksichtigt;
technische Noten-/Transporttests allein waren kein ausreichender Ausdrucksnachweis.

Bisher umgesetzt:
- Kein Y-/Energieeingang und keine Velocity-zu-CC-Grundwertabbildung mehr.
- Zwölf quellbelegte, zeitnormalisierte Violin-/Viola-/Cello-CC-Bewegungen aus der
  bereits vorhandenen Auftrag11-Analyse. Keine erneute Recherche, keine fremden Noten.
- Validierte Daten unterdata/expression/gestures.json, daraus statischer Header;
  keine Datei-/Validierungs-/Allokationsarbeit im Audiothread.
- Bekannte musikalische Phrasenfenster statt vorläufigem Akkordende als LF-Gedanke;
  Note und Phrase separat, reale lange Neuansätze und optionale Rücknahme;
  gebundene Fortsetzung ohne.35-Amplitudenverlust je Verlängerung.
- Flächenanker nicht als Ausdruckssperre behandeln. Explizite Pedale stabil,
  kurze Artikulationen überwiegend unveränderte Velocity.
- Quellbezogenes CC11 beachten: der zitierte langsame CC1-Lauf enthält beiCC11 eine
  Pause/Neuansatz. Diese wird nicht auf einen kontinuierlichen Klang kopiert;
  stattdessen gemessener CC11-Ansatz aus tatsächlichem Note-on-Kontext.
- Direkt anschließende LF-Noten und weiterklingende Akkordmitglieder erhalten keine
  globale Neueinblendung. Letzte tatsächliche Rollenfreigabe über vorhandene
  Dispatch-Identität merken; kein neuer Scheduler/Parallelzeitgeber.
- Unerreichbare bereits ausgeschöpfte Crescendoziele werden nicht als Humpen zum
  Ausgangswert nachgebildet; passendes gemessenes Ziel beziehungsweise Rücknahme.
- Custom-ZURÜCK: rechts in Zeile44,140x34, oben bündig zu Speichern/Laden,
  orange Schrift und neutraler Hintergrund. Sonst keine Builderänderung.

Vorherbefunde: BASELINE_DIAGNOSIS.json und ANCHOR_DIAGNOSIS.json.
Stationäre32-Takt-Vergleiche inklusive Kernmessungen/Notengates untervalidation/.
Bisher32/32 exakte Notenregressionen und acht Stile in Kerntests bestanden;
abschließende Fassung nach letzten Detailkorrekturen noch erneut gezielt prüfen.
Vorläufige Plots werden durch die finalen Renderings ersetzt, nicht als endgültige
Hörabnahme interpretieren. Erst nach funktionalem Kurvennachweis Windows-Build.

Offen: finale Kerntests/Kurvenprüfung, echter Prozessor/GUI/Live-Export,
Dokumentation, Windows-DEV-Workflow30gezielteGruppen/pluginval8/Paket,
Commit/Push/Download. Keine vollständige Linux-/Sanitizer-Abnahme.
Version4.0DEV, kein Release/Tag. Keine weiteren Funktionen beginnen.
