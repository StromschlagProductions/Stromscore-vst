# Veröffentlichung 4.2 – Abschlussstand

Produktcode 38851cb unverändert. Vollständige Abnahme auf afef77ccd21ae537d2552ee79de70a8bebae0bb6 erfolgreich:

- Windows 49037191971: 160/160, pluginval Strictness 8, native Versionsprüfung und Installationspaket erfolgreich.
- Linux 49037191792: 55/55 Prozessortests in Release und 55/55 unter ASan/UBSan, keine Fehler oder ausgelassenen Fälle.
- Alle 127 Kern-Sanitizerfälle vollständig erfolgreich ausgeführt im Lauf 49028910566; für die unveränderten ENGINE_ONLY-Eingaben exakt geprüft wiederverwendet. Alle acht erforderlichen Gruppen erfolgreich, Rohbelege und Gültigkeitsnachweise dauerhaft in final/. Wiederverwendung einmalig auf den konkret geprüften Qualifikationscommit begrenzt; spätere Stände führen die vollständigen Shards aus.
- Source, Daten, Werkzeuge, CMake und VERSION objektidentisch 38851cb. Eine reine Desktop-Testfixture korrigiert, keine Produkt-/GUI-/Musikänderung. Keine Prüfung gelockert oder deaktiviert.
- Sieben echte Windows-Screenshots 4.2, Dunkel/Hell visuell geprüft.

Abschließender Release-Commit und Veröffentlichung des unveränderten qualifizierten Windows-ZIPs folgen. Öffentlichen Download und Prüfsumme anschließend erneut prüfen; alle vorherigen Releases erhalten. Homepage und Gesamtbundle unberührt. Frühere Zwischenstände und Fehlversuche: CHRONOLOGIE.md, TOOLTIP_TEST.md und Roharchive.

## Veröffentlichung abgeschlossen

STROMSCORE v4.2 ist seit 2026-12-13T00:13:40Z offiziell öffentlich veröffentlicht, Release-ID 479952498, Tag auf 528dda4742e65e35566fd03a854530fd886af286. Der reguläre Veröffentlichungslauf 49041810462 hat ebenfalls 160/160 Windows-Tests, pluginval Strictness 8, Version/ZIP/Prüfsumme und die Wiederverwendung der vollständigen Linux-Freigabe erfolgreich abgeschlossen. Der direkte Workspace-Assetupload war mit 401abgewiesen worden und hinterließ kein öffentliches Release; die Veröffentlichung erfolgte erfolgreich mit der Berechtigung des regulären GitHub-Actions-Workflows. Keine Produktänderung.

Öffentliches ZIP und SHA256-Datei ohne Anmeldung erneut heruntergeladen: beide HTTP 200. API-Digests, tatsächliche Prüfsumme, sichere ZIP-Struktur/CRC, AMD64 und VST3-Version 4.2 stimmen. Endgültiges ZIP-SHA256: 3bddf81ee4ee7bde1069045431dfefd9555c5c4112eb82dfaa5510bc757622fb. Alle 23 vorherigen Releases und deren Asset-IDs/Digests unverändert. V4.1-Tag erhalten. Produktcode weiterhin objektidentisch 38851cb; Homepage und Gesamtbundle unberührt.

Dauerhafter Download: https://github.com/StromschlagProductions/Stromscore-vst/releases/download/v4.2/Stromscore-v4.2-Windows-VST3.zip

Maschinenlesbarer Abschlussnachweis: PUBLICATION.json. Vollständiges Veröffentlichungsprotokoll: final/official-publish.log.gz. Entwicklungsstopp.
