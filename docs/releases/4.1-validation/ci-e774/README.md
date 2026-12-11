# Abgeschlossene Release-Abnahme STROMSCORE 4.1

Release-Commit: **e7748438c309e0aacc75784eeb25a28d46cb9f56**, Tag **v4.1**.

- Windows: **151/151** reguläre CTest-Prüfungen; pluginval **Strictness 8: SUCCESS**; Versions-, Hersteller- und Paketprüfung bestanden.
- Linux-Kern: **125/125** Prüfungen mit ASan/UBSan, acht disjunkte Shards, keine ausgelassenen Fälle.
- Tatsächlicher Plugin-Prozessor: **48/48 Release** und **48/48 ASan/UBSan**.
- Historische Verträge vollständig erhalten; zusätzlich **15.125** exakt geordnete aktuelle MIDI-/CC-/Dateivergleiche gegen a331219d in 18 Verträgen bestanden. Ergänzend bleiben die zuvor gesicherten 1.012 direkten neutralen Verläufe und die vorhandenen 1.869 Entwicklungsreferenzen gültig.
- Öffentlicher Release-Download tatsächlich abgerufen und geprüft: CRC, Windows-x64-Identität, Version 4.1 und SHA-256; exakt identisch mit dem validierten CI-Paket.

[Windows-Lauf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48753064222) · [Linux-Lauf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48752882097) · [Release](https://github.com/StromschlagProductions/Stromscore-vst/releases/tag/v4.1)

FINAL.json enthält die vollständige Freigabe und eindeutige Testinventare; PUBLICATION.json dokumentiert den tatsächlichen öffentlichen Download. Die numerisch benannten ZIP-Dateien sind unveränderte, gegen die GitHub-API-Digests geprüfte Original-Prüfartefakte. ARTIFACTS.json weist ihre Herkunft aus. windows-pluginval.zip enthält die tatsächlichen Windows-Protokolle. PROGRESS.json bleibt ausdrücklich als früherer unvollständiger Zwischenstand erhalten und ist keine heutige Freigabeaussage.

Der einzige Runtime-Unterschied zu a331219d ist die ausdrücklich freigegebene lokale Follow-Bounds-Korrektur in CustomIdentityAdapter.h. Keine weiteren Produkt-, Musik-, GUI- oder Datenänderungen. Die Dokumentation der tatsächlich undefinierten alten CUSTOM-Sequencer-Übergabe bleibt in BLOCKER_CARE_PROGRESS.md erhalten. Homepage und Gesamtbundle wurden nicht geändert. Die bekannten Echtzeitgrenzen, insbesondere einzelne Shore-Startkontexte bei 64 Samples und seltene Linux-Ausreißer, bleiben im bestehenden Startup-Performancebericht dokumentiert; die Veröffentlichung behauptet keine universelle Echtzeitgarantie.
