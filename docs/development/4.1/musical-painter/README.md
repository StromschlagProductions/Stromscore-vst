# STROMSCORE 4.1 – The Musical Painter

Entwicklung unmittelbar auf der unveränderten musikalischen Goldreferenz `600748dc9e5523583a2e1b0a39c8902a7665eb14`. Kein Rückbau der 5.0-Architektur. Branch: `develop/musical-painter-4.1`.

[Verbindlicher Auftrag](AUFTRAG.md). Der vollständige 5.0-Stand bleibt auf `archive/oc-paused-20261209-056b185`; die zusätzliche Untersuchung einschließlich Rohdaten und Werkzeugen auf `research/base-orchestra-preservation-5.0`, letzter gesicherter Nachweiscommit `87fc2b33`.

Interne Schritte:

1. Ausschließlich Version 4.1 DEV, LIVE-Produkttext und kompakte Vierer-GUI. Kein Engine-/Katalog-/Parameterumbau. Direkte musikalische Gleichheitsprüfung und tatsächliche GUI-Prüfung vor Abschluss dieses Schritts.
2. A01/A02 getrennte RISS-Ansprüche auf der ursprünglichen Neun-Ausgänge-/Sechs-Ebenen-Architektur. Keine neue Tonwahl, Velocity oder Einsatzlogik.
3. A03-Ursachen auf 4.x reproduzieren. Nur lokal nachgewiesene Korrekturen übernehmen; keine Piano-/Blechpfade. Die 15 alten Null-Gates untersuchen. U01 ist Ausschlusskriterium; unklare Übertragungen zurückstellen.
4. 1.649 passende tatsächliche Prozessorfälle und dichtes Auswahlraster wiederverwenden. Individuelle kausale Zuordnung jeder musikalischen Änderung. Relevante Funktion/Transport/Ownership/LIVE/Export/Performance-Prüfungen, tatsächliche GUI in beiden Themes.
5. Ein integrierter Windows-x64-VST3-DEV-Build einschließlich pluginval Strictness 8, Paketprüfung, dauerhaftem Paket und Bericht. Kein Zwischenpaket, Release oder Homepage-Eingriff.

**Status: Umsetzung und Prüfung laufen. Noch keine neue musikalische Abnahme oder Produktionsfreigabe.**
