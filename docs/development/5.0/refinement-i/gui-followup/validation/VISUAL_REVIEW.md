# Visuelle Kontrolle – tatsächliche JUCE-Komponenten

Source 21b7f82, 9. Dezember 2026. Headless-Linux/Xvfb mit tatsächlichem Plugin-Editor, tatsächlichem Callout, nativer ComboBox-Popupliste und tatsächlichem AlertWindow; keine nachgezeichneten Mockups.

Kontrolliert: beide Themes, Dialog 660 × 526 ohne Vergrößerung, Hauptfenster 1200 px und bestehender 960-px-Skalierungstest. Keine überlappenden Bedienelemente, abgeschnittenen Profilnamen der mitgelieferten Auswahl oder außerhalb des Dialogs liegenden Kinder. Vier Dateifunktionen passen in die bisherige untere Buttonreihe. Bestätigte Profile sind auswählbar, ungeprüfte Profile klar beschriftet und grau. Musikalische Notennamen bleiben C-2 bis F♯-2; absolute MIDI-Werte stehen weiter in den Tastentooltips.

Im ersten visuellen Durchgang wurden die zu hellen leeren Checkbox-Ränder im hellen Theme und die zunächst weiß gezeichneten vorhandenen Zeichen im neuen Profilnamen-Texteditor erkannt. Der Endstand setzt passende Themefarben einschließlich bereits vorhandener Texte, Auswahl und Cursor. Der finale helle Speicherdialog wurde erneut visuell gelesen, nicht allein anhand einer Farbproperty als korrekt erklärt.

Endgültige Bilder unter `../screenshots/`:

- `articulations-dark.png`, `articulations-light.png`: vollständiger echter Dialog im Editor.
- `profile-menu-dark.png`, `profile-menu-light.png`: tatsächliche aufgeklappte Profilauswahl.
- `profile-save-dark.png`, `profile-save-light.png`: tatsächlicher Namens-/Speicherdialog.
- `dark-colours-collapsed-1200.png`, `light-colours-collapsed-1200.png`: vier Instrumentenfelder ohne statisches AUTO, mit VERFÜGBAR.

Die vorläufigen Screenshots wurden durch den erneut geprüften Endstand ersetzt. Die eigentliche akustische Artikulationsabnahme mit den verwendeten Libraries wird hierdurch nicht ersetzt.
