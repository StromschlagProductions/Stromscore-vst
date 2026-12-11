# STROMSCORE 4.1 – abgeschlossene Release-Abnahme

Runtime: a331219d mit der ausdrücklich freigegebenen lokalen Follow-Bounds-Korrektur in CustomIdentityAdapter.h. Der Release übernimmt die bereits geprüften Testkorrekturen aus 73aaafab. Die reguläre Abnahme deckte zusätzlich eine veraltete Pedal-Fixture und eine unvollständige virtuelle GUI-Sitzung auf; ihre reine Test-/CI-Pflege ist unter [Release-Prüfpflege](releases/4.1-validation/RELEASE_TEST_MAINTENANCE.md) mit lokalen Nachweisen dokumentiert. Keine weitere Runtime-Anpassung zur Erfüllung von Testerwartungen. Der konkrete CUSTOM-Reproduktionsfall ist dauerhaft im MaterialHandovers-Test enthalten.

Entwicklungsabnahme: 1.869 geordnete MIDI-/CC- und Zustandsvergleiche, 36 vorhandene MIDI-Exportdateien bytegleich; 144 direkte Wiederanlauffälle. Windows: 86/86 gezielte Tests, neun LIVE-Gruppen und pluginval Strictness 8 bestanden. Einzelheiten und verbleibende Echtzeitgrenzen stehen im [Performancebericht](development/4.1/startup-performance/STARTUP_PERFORMANCE.md).

Die offizielle Veröffentlichung durchläuft zusätzlich den vollständigen Windows-Release-Workflow sowie die Linux-/ASan-/UBSan-Abnahme für denselben main-Commit. Ein fehlgeschlagener oder abgebrochener Lauf darf keine Veröffentlichungsfreigabe ergeben.

Die zusätzliche direkte Vergleichsmatrix enthält 1.012/1.012 bytegleiche geordnete MIDI-/CC-Verläufe gegen a331219d über elf Stile. Veraltete historische Vergleichsverträge werden an ihren jeweiligen ursprünglichen Feature-Grenzen vollständig ausgeführt. Zusätzlich werden dieselben Probe-Eingaben mit dem eingefrorenen a331219d und der aktuellen Runtime geprüft: vollständige geordnete Ausgabe, Diagnosezustände und geschriebene MIDI-/CSV-Dateien müssen exakt übereinstimmen. Keine historischen Assertions, Fallmatrizen oder Referenzwerte werden dafür gelockert oder entfernt. Details: [Historische Prüfverträge](releases/4.1-validation/HISTORICAL_CONTRACTS.md).

## Vollständiger Abschluss am 11. Dezember 2026

Release-Commit und Tag: **e7748438c309e0aacc75784eeb25a28d46cb9f56 / v4.1**.

- Windows: **151/151** reguläre CTest-Prüfungen; **pluginval Strictness 8: SUCCESS**; Versions-, Hersteller-, Screenshot- und Installationspaketprüfung bestanden.
- Linux-Kern: **125/125 ASan-/UBSan-Prüfungen** in acht vollständigen disjunkten Shards, keine ausgelassenen Fälle.
- Tatsächlicher Plugin-Prozessor: **48/48 Release** und **48/48 ASan/UBSan**.
- Alle 18 historischen Verträge vollständig bestanden, ergänzt um **15.125 exakt geordnete aktuelle MIDI-/CC-/Dateivergleiche** gegen a331219d. Keine tolerierten musikalischen Differenzen, keine entfernten Assertions oder neu erzeugten alten Erwartungswerte.
- Der veröffentlichte Windows-x64-Download wurde tatsächlich abgerufen und erneut mit dem vorhandenen Paketprüfer geprüft. ZIP-CRC, Architektur und Version sind korrekt. Die Bytes stimmen mit dem validierten CI-Paket, der veröffentlichten SHA-256-Datei und dem GitHub-Asset-Digest überein.

SHA-256 des tatsächlichen Installations-ZIP:

```text
1838596c76e3642e4a6f822ec3e1f5070a5a655d7de5ee9bd154d216df2ba384
```

[Windows-Abnahme](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48753064222) · [Linux-/Sanitizer-Abnahme](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48752882097) · [Dauerhaft archivierte Originalprotokolle und Testinventare](https://github.com/StromschlagProductions/Stromscore-vst/tree/main/docs/releases/4.1-validation/ci-e774) · [Tatsächlicher Veröffentlichungsnachweis](https://github.com/StromschlagProductions/Stromscore-vst/releases/download/v4.1/PUBLICATION.json).

Die bekannten Echtzeitgrenzen des Startup-Performanceberichts bleiben ausdrücklich bestehen; aus der Release-Abnahme wird keine universelle Garantie für jeden 64-Sample-Kontext abgeleitet. Homepage und Gesamtbundle wurden nicht geändert. Keine weiteren Entwicklungsarbeiten begonnen.
