# STROMSCORE 4.0 DEV – Auftrag 04: musikalische Identität und Realisierung

Referenz: `4c63314`, Produktquellstand aus Auftrag 03 `2492ea7`. Branch `develop/stromscore-4.0`. [Vollständiger Auftrag](auftrag04/REQUEST.md).

## Zwischenstand und Abgrenzung

Gemeinsame, lesende Zustandsbeschreibung in `MusicalState.h`, `MusicalStateSnapshot.h` und `MusicalStateAdapter.h`; keine neue Kompositionsentscheidung. `Generator::musicalState()` liefert einen begrenzten Wert auf dem Engine-Thread, ohne Planer aufzurufen. Er ist kein nebenläufiger GUI-Lesezugang und kein vollständiges Wiederherstellungs-/Favoritenformat.

Beschlossene musikalische Referenzen/Definitionen, laufende Entwicklung, vorhandene MIDI-Claims und tatsächlich ausgeführte Beiträge sind getrennt. Stabile Quellen-IDs und tatsächliche Motivmaterialien bleiben erhalten. Identitätsvergleiche benutzen musikalischen Inhalt; Velocity, Quellalias, Transposition, Phasenfortschritt und Variantenordinal sind kein pauschaler Identitätswechsel.

Die Instrumentierung und vorhandene Notenverwaltung werden nicht ersetzt. Aufgenommen werden nur zusätzliche Metadaten: tatsächliche Note-on-Ausgabe, fortgeführter/geteilter Claim, nicht zugelassener Versuch und Ausgabepufferüberlauf. Ein gültiger Plan ohne Beitrag bleibt ausdrücklich ein Plan. Der Snapshot beschreibt MIDI-Erzeugung, nicht den unbekannten Klang eines externen Patches.

## Prüfung läuft

Die gezielten Prüfungen und Vorvergleiche sind bestanden: acht Stile, Stimmenunabhängigkeit, unerklungene/ersetzte Pläne, gehaltene Noten ohne Neuanschlag, Getter ohne musikalische Nebenwirkung; strikter 736-Fall-Vergleich gegen Auftrag 03 sowie 24 vollständige 128-Takt-Produktionsverläufe unverändert. Vollständige aktuelle Build-/Regressions- und Sanitizer-Abnahme wird noch durchgeführt. Kein neuer Windows-Hörtestbuild erforderlich.

Der endgültige Bericht ergänzt nach der Qualifikation konkrete Ereignisfolgen, technische Ergebnisse, Grenzen und die Empfehlung für Auftrag 05. Alternative, Zurück, Harmony Lock, Präsenz, Merken, Custom und Remote sind nicht implementiert. Keine GUI-/Katalog-/Gewichtsänderung; Version ausschließlich 4.0 DEV. Kein Release, kein Tag.
