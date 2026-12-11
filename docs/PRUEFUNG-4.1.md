# STROMSCORE 4.1 – Prüfgrundlage

Runtime: a331219d. Der Release übernimmt die bereits geprüften Testkorrekturen aus 73aaafab. Die reguläre Abnahme deckte zusätzlich eine veraltete Pedal-Fixture und eine unvollständige virtuelle GUI-Sitzung auf; ihre reine Test-/CI-Pflege ist unter [Release-Prüfpflege](releases/4.1-validation/RELEASE_TEST_MAINTENANCE.md) mit lokalen Nachweisen dokumentiert. Keine Runtime-Anpassung zur Erfüllung von Testerwartungen.

Entwicklungsabnahme: 1.869 geordnete MIDI-/CC- und Zustandsvergleiche, 36 vorhandene MIDI-Exportdateien bytegleich; 144 direkte Wiederanlauffälle. Windows: 86/86 gezielte Tests, neun LIVE-Gruppen und pluginval Strictness 8 bestanden. Einzelheiten und verbleibende Echtzeitgrenzen stehen im [Performancebericht](development/4.1/startup-performance/STARTUP_PERFORMANCE.md).

Die offizielle Veröffentlichung durchläuft zusätzlich den vollständigen Windows-Release-Workflow sowie die Linux-/ASan-/UBSan-Abnahme für denselben main-Commit. Ein fehlgeschlagener oder abgebrochener Lauf darf keine Veröffentlichungsfreigabe ergeben.
