# Verbindliche GUI-Korrekturen4.1

Basis0f95979a; ausschließlich PluginEditor.cpp verändert. Sämtliche anderen Source-Dateien und der gesamte Datenbestand sind bytegleich. SOURCE_COMPARISON.json enthält die einzelnen SHA256-Vergleiche. Der Kopfzeilen-Zeichenblock ist direkt mit600748d identisch; Versionsangabe bleibt4.1 DEV.

DRUMS verwendet wieder melodyX mit den ursprünglichen horizontalen Abständen für Titel, M/S und Leuchte. Ausgeklappt steht die Gruppe in der Fahrtzeile, eingeklappt in der kompakten Zeile, jeweils rechts über Melodie. Szene beenden und Beendigungsart stehen gemeinsam bei X720/B132 und X858/B118; ausgeklappt in der Szenenzeile, eingeklappt in der Kopfzeile. Der Status wird nur im kompakten Zustand in der Breite begrenzt.

Fenstermaße, sechs Instrumentenkästen, XY-Feld, übrige Komponenten, Parameter und musikalische Runtime bleiben unverändert. Der zusätzliche Workflow-Artefaktpfad dient ausschließlich der Sicherung tatsächlich unter Windows gerenderter Oberflächenbilder.

Vier tatsächliche JUCE-Renderings (beide Themes, eingeklappt/ausgeklappt) wurden visuell kontrolliert und liegen unter screenshots/. Die lokale GUI-Prüfung mit drei Skalierungen und unverändertem Parameterzustand ist bestanden. Kein offizielles Release.

Windows-DEV-Build11425be: erfolgreich. Zwei gezielte GUI-Prüfungen sowie pluginval und Paketprüfung bestanden; keine umfassende musikalische Regression ausgeführt. Auch die vier Windows-Renderings wurden visuell geprüft und liegen unter screenshots/.

Paket: windows/Stromscore-v4.1-DEV-11425be-Windows-VST3.zip
SHA256: e547c10a2b6259395d12830c2061c76e893be3aad45714b8fdda12dd8ed3249b
