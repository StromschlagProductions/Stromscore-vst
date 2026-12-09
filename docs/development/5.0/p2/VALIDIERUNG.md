# Technische Prüfung der P2-Vorbereitung

9. Dezember 2026. Nur Dokumentation und eigenständiges Offline-Patchprüfwerkzeug. Keine akustische Patchprüfung, kein neuer Plugin-Build, keine Änderung an P1-Runtime, Instrumentenzuweisungen, 4.x oder generierten musikalischen Daten.

## Gezielte Prüfungen

`python3 patchtest/pruefen.py`: **8/8 bestanden**. Python-Standardbibliothek und Node.js; der Anwender benötigt für die ausgelieferte HTML-Testhilfe weder Python noch Node.

1. Geschriebene binäre MIDI-Referenz unabhängig dekodiert: SMF Typ 0, ein Track, 960 PPQ, 100 BPM, 4/4, Ende nach 32 Takten, nur die vier konfigurierten Musiktöne. Keine Controller, Programme, SysEx oder unbestätigten KS-Tasten.
2. Beide technischen Modi über drei Musiklagen und drei Kanäle geprüft. Keys bleiben absolut, nur Musik transponiert; tatsächliche On/Off-Bilanz aller Musik-/KS-Tasten ausgeglichen. Der eine absichtlich überlappende gleiche Musikton in T06 ist separat erkannt.
3. Vorlauf-Ticks 0/2/3/8/16/32/80 und KS-vor-Musik-Reihenfolge geprüft. Bei regulärem Neuanschlag gleicher Musiktonhöhe erfolgt das alte Note-off zuerst.
4. Absichtlich verschachtelte Reihenfolge gleicher Zeitpunkte in T04a/b und expliziter technischer Releaseversuch T09 in beiden Modi geprüft.
5. Leere, unbestätigte, gleiche, außerhalb MIDI liegende und mit Musik kollidierende Keyzuordnungen sowie ungültige Kanal-/Modus-/Dauerwerte werden abgelehnt. `null` ist keine Taste 0.
6. Python- und JavaScript-MIDI-Erzeugung für Referenz sowie beide Modi in unterschiedlichen Lagen **bytegleich**.
7. Tatsächlich ausgelieferte eigenständige HTML-Datei inklusive eingebettetem Renderer in einem DOM-Harness ausgeführt: leerer MIDI-Export abgelehnt; nach ausdrücklicher synthetischer Testzuordnung funktionierender Speicherbutton und korrektes binäres MIDI. Keine externen Scripts oder Netzwerkabrufe. Dies ist ein Funktionstest, keine visuelle Browser-/Studio-One-Abnahme.
8. Reproduzierbare Erzeugung: MIDI, Ablauf-JSON, HTML, Ereignis- und Ergebnis-CSV nach erneuter Generierung bytegleich.

Die synthetischen Tasten in der Testsoftware dienen ausschließlich dem Prüflauf. Es wird **keine damit vorbelegte Umschalt-MIDI-Datei** als angebliche ARO-Zuordnung ausgeliefert. Die tatsächlich spielbare Umschaltdatei erzeugt erst der Anwender mit seinen bestätigten Tasten.

Protokoll: [patchtest.log](validation/patchtest.log). Dateimanifest: [manifest.json](validation/manifest.json).

## Nachweis unveränderter Runtime

P1-Referenz `852703cc13b28e931b0f272ee837365a407ba6b4`:

- Source-Tree: `468c5cf476a9408da88f1c2530034bbb7dd4a415`.
- Data-Tree: `837884a7314af85ad6f3326b69a38e8d8090241a`.
- Neue Dateien ausschließlich unter `docs/development/5.0/p2/`.

Die Quell-/Datenbäume werden beim Sichern nochmals mit diesen Referenzen verglichen. Keine umfassenden P1-Testzyklen oder Windows-Builds wiederholt, da keine Produktkomponente geändert wird.

## Praktisch weiterhin offen

Tatsächliche KS-Nummern, Library-/Pluginversion, Trigger-Modus, Effekte auf gehaltene Stimmen, Patchpolyphonie, sichere Vorlaufzeiten und Studio-One-Chase-/Loop-/Gleichzeitigkeitsverhalten. Keine dieser Eigenschaften kann aus einer gültigen MIDI-Datei allein bestätigt werden. Horns-Ergebnisse gelten nicht automatisch für Trumpets, Low Brass oder BBC Pro. Automatische Runtime-Implementierung bleibt bis zur praktischen Prüfung aus.

## Dokumentationsnachtrag: mitgelieferte Profile

Die sechs priorisierten ARO-Profile, deren Prüfvoraussetzungen und vollständig editierbare eigene Kopien sind in [INSTRUMENTENPROFILE.md](INSTRUMENTENPROFILE.md) aufgenommen. Implementierungsplan und GUI-Konzept entsprechend abgestimmt. Noch keine bestätigten Zuordnungen nachgereicht oder aktiven Profilvorlagen erzeugt. Testwerkzeug, Musikreferenz und Prüfdaten unverändert; die bestehenden acht Werkzeugprüfungen bleiben gültig und werden für diesen reinen Dokumentationsnachtrag nicht wiederholt. Paketmanifest und ZIP werden auf den vollständigen neuen Dokumentationsstand aktualisiert und auf Inhalt/Prüfsummen geprüft.
