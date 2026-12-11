# STROMSCORE 4.1 – Prüfgrundlage

Runtime: a331219d. Der Release übernimmt ausschließlich die bereits geprüften Testkorrekturen aus 73aaafab; keine Runtime-Anpassung zur Erfüllung von Testerwartungen.

Entwicklungsabnahme: 1.869 geordnete MIDI-/CC- und Zustandsvergleiche, 36 vorhandene MIDI-Exportdateien bytegleich; 144 direkte Wiederanlauffälle. Windows: 86/86 gezielte Tests, neun LIVE-Gruppen und pluginval Strictness 8 bestanden. Einzelheiten und verbleibende Echtzeitgrenzen stehen im [Performancebericht](development/4.1/startup-performance/STARTUP_PERFORMANCE.md).

Die offizielle Veröffentlichung durchläuft zusätzlich den vollständigen Windows-Release-Workflow sowie die Linux-/ASan-/UBSan-Abnahme für denselben main-Commit. Ein fehlgeschlagener oder abgebrochener Lauf darf keine Veröffentlichungsfreigabe ergeben.
