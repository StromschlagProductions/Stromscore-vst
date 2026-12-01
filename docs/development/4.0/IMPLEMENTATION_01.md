# STROMSCORE 4.0 – Auftrag 01

## Architektur und Umfang

Einzige aktive musikalische Auswahl ist die bestehende Parameter-ID `komponist`. Alte IDs 0–6 bleiben unverändert; ID 7 ist 80s Pop-Rock. Sichtbare Reihenfolge: Neutral, Williams, Barry, Goldsmith, Herrmann, Morricone, Dark Synth, 80s Pop-Rock. Der validierte Datenpfad beschreibt die Basisstrategie typisiert als `StyleStrategy`. `selectStyle(Settings&, ProfileId)` stellt Identität, interne Strategie und Policy gemeinsam ein; `PluginProcessor::currentSettings()` verwendet diese eine Stelle für Live-Ausgabe, Anzeige und Export.

Die vorhandenen musikalischen Score-/Pop-Rock-Mechanismen bleiben als interne Ausführungsstrategien erhalten. `Settings.genre` ist ein internes Rendererfeld für bestehende musikalische Verfahren und deren isolierte Prüffixtures, kein zweiter Benutzerparameter. Neue Pop-Identitäten werden im Generator in den Pop-Pfad geleitet. Kein paralleler Legacy-Generator und keine neue Kompositionsregel. Der bestehende Goldsmith-Datengenerator behält seine feste ID 6 unabhängig von später angehängten Profilen.

Die Genre-Buttons samt Bindungen entfallen. XYZ bleibt bei 208 × 208 und unverzerrt; seine Überschrift nutzt die freigewordene Breite. Die übrigen Bedienelemente behalten ihre Positionen. Wendungsinfo zeigt ausschließlich den Katalog des gewählten Stils.

## Referenz und bisherige Ergebnisse

Unveränderlicher 3.0-Tag fd8df90. Zunächst 147 alte Pop/Rock-Renderings: alle sieben gespeicherten Künstlerwerte bei gleichen Einstellungen ohne MIDI-Unterschied. Der frühere Wechsel eines solchen Werts setzte dennoch die laufende Planung zurück (`Generator::process`, lastProfile). Diese wirkungslose zweite Auswahl entfällt.

736 vollständige geordnete Note-/Controller-Ereignisvergleiche gegen v3.0 sind bytegleich: sieben ursprüngliche Score-Stile und der bisherige neutrale Pop-Pfad; statisches/langsames/schnelles XYZ, Ruhe/Maximum, Variationen 1/9/16, Abwechslung 10/70 Prozent, Tonarten C/D/H, 4/4 und 3/8/5/8/7/8, eigene Akkorde, Swing, Loop sowie Blockgrößen 127/512/1024. Vollständige Prüfsummen und Fallparameter: MIDI_REGRESSION/summary.json. Datenpfad: 12/12 Tests bestanden. Zusätzlich sind 240 Ereignisstrom-Prüfsummen des tatsächlichen Prozessors unverändert (Provenienz unter PROCESSOR_REGRESSION.json). Lokal 23 Prozessorprüfungen abgedeckt: zunächst 20/23, drei GUI-Startfehler mangels X11-Display; nach Start des Testdisplays diese drei vollständig bestanden. CI-Prozessor Release und ASan/UBSan jeweils 23/23, Windows 75/75 einschließlich pluginval Strictness 8 und Paketprüfung. Alle vier instrumentierten Kerngruppen sind bestanden: 73/73 eindeutige Tests, keine ausgelassenen Fälle. Der zusätzliche StyleArchitectureRegression-Test besteht auch im instrumentierten CI-Build. Ausführliche XML-/Textprotokolle unter validation/.

Ein ausdrücklicher Wechsel zwischen dem neuen Pop-Stil und einem anderen Stil verwendet die vorhandene vollständige Stil-Neuplanung. Anders als beim alten bloßen Genre-Schalter wird dabei eine andere Stilidentität gesetzt; Notenbesitz und Motiv-/Voicinghistorie werden eindeutig zurückgesetzt. Keine Garantie einer fortgesetzten alten Phrase über einen bewusst ausgelösten Stilwechsel.

## Übernahme von 3.0

Die reservierte Parameter-ID `genre` bleibt an ihrer bisherigen Position zur Zuordnung alter Zustände erhalten, ist nicht automatisierbar, als Importparameter bezeichnet und wird vom laufenden Prozessor nicht ausgewertet. Das ist keine zweite aktive Stilsteuerung.

Fehlt die Zustandsmarkierung `styleSchema=4`, wird genre=Pop unabhängig vom gespeicherten Künstlerwert auf Stil-ID 7 abgebildet; genre=Score erhält die alte ID 0–6. Sonstige Parameter, Kanäle, Oktaven, Bereiche, Drums, CC und eigene Akkorde werden regulär wiederhergestellt. Neue Speicherstände tragen die Markierung 4, damit ein alter verbliebener Genre-Wert eine später gewählte Identität nicht erneut überschreibt.

**Hostgrenze:** Die Importzusage bezieht sich auf den Plugin-State. Alte Genre-Automationsspuren werden nicht in neue Stil-Automation übersetzt. Die Erweiterung der Choice von sieben auf acht Werte verändert zudem normalisierte Hostwerte (z. B. Goldsmith vorher 1.0, jetzt 6/7). Solche alten Stil-Automationsspuren müssen in der DAW geprüft und bei Bedarf neu zugeordnet werden. Es gibt keine pauschale Zusage für jedes ältere Host-Automationsformat. Kopien bestehender Projekte verwenden. Die VST3-Identität bleibt erhalten; 3.0 und 4.0 DEV nicht parallel mit identischer Plugin-ID installieren.

## Ausdrücklich nicht umgesetzt

Keine neuen musikalischen Verfahren, Vokabulare, Künstler, CC-Strategien, Alternative-/Presence-/Lock-/Custom-/Remote-Funktionen. Folgeanforderungen vollständig unter MASTERPLAN.md, Pakete A–J. Keine Veröffentlichung, kein Tag, keine Main-/Homepage-/Bundle-Änderung.

## Konkreter Verlauf beim Wechsel zwischen Stilfamilien

Zusätzlicher A/B-Vergleich: sieben 32-Takt-Verläufe mit Wechseln bei Takt 8/16/24 (je ursprünglicher Score-Stil ↔ Pop). Vor dem ersten Wechsel sind die Ereignisse identisch; beide Fassungen haben ausgeglichene Notenbilanzen. Nach den Wechseln unterscheiden sich in sechs Verläufen 4–40 entfernte und 4–28 hinzugekommene Ereignisse, überwiegend spätere Dialog-/Melodietöne aufgrund der neu gestarteten Linien-/Voicinghistorie. Dark Synth ↔ Pop ist in diesem Beispiel vollständig identisch. Bei Barry sind es 40 entfernte/16 neue Ereignisse, also nicht bloß eine zeitliche Verschiebung.

Das wird ausdrücklich **nicht** als bytegleicher alter Genre-Wechsel ausgegeben. Ein anderer Stil ist jetzt eine andere Identität; die vorhandene vollständige Profil-Neuplanung löscht dessen Vorgeschichte. Der alte Genre-only-Pfad ließ Teile dieser Vorgeschichte bestehen. Es wurden dafür keine neuen musikalischen Regeln oder Übergangsalternativen eingeführt. Konkrete Noten-/Zeitbeispiele und Prüfsummen: STYLE_SWITCH_AUDIT.json; reproduzierbar mit scripts/audit_style_switch_v4.py. Automatisierte GUI-/Transportprüfungen sichern den tatsächlichen Profilwechsel ab. Organischere Texturübergänge bleiben das ausdrücklich noch nicht implementierte Folgepaket C.

## Abschluss Auftrag 01

Produktquellstand: **94acaaa8f4bd985e2fbae318875e62fa58a0d8f0**, ausschließlich auf `develop/stromscore-4.0`. Nachfolgende Commits sichern Prüfwerkzeuge und Dokumentation; Source, Daten, Version und Buildkonfiguration des Windows-Produkts sind unverändert.

- Windows-Lauf 46584625378: 75/75, pluginval Strictness 8, sieben Paketprüfer-Tests, konkreter ZIP-/Versionsnachweis erfolgreich.
- Linux-Lauf 46584630864: 73/73 ASan/UBSan-Kernprüfungen, 23/23 reguläre und 23/23 instrumentierte tatsächliche Prozessorprüfungen erfolgreich. GUI-Prozessorjobs behalten die dokumentierte Leak-Cache-Ausnahme von 3.0; Kern-Leakprüfung aktiv.
- Lokal: 12 Datenpfadtests, Policy-Test, Hauptprozessor und alle 23 Prozessorfälle erfolgreich (20 im ersten Gesamtlauf plus drei vollständige Nachläufe nach Bereitstellung des Testdisplays). GUI-Geometrie, beide Looks und Größenprüfungen bestehen. Die helle Oberfläche wurde zusätzlich visuell kontrolliert: keine Genre-Buttons, quadratisches Feld, Anzeige v4.0 DEV.
- 736/736 geordnete Engine-MIDI-Vergleiche zu v3.0 bytegleich; 240/240 vollständige Prozessor-Ereignisstrom-Prüfsummen gleich.
- Sieben 32-Takt-Wechselverläufe gesondert dokumentiert; bewusst andere vollständige Stilinitialisierung gegenüber alten Genre-only-Wechseln, keine hängenden Noten.

[Windows 4.0 DEV herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46584625378/artifacts/15457770614). GitHub-Anmeldung erforderlich. Darin Stromscore-v4.0-Windows-VST3.zip. Zusätzlich heruntergeladen: CRC/Pfade/AMD64, Modulversion 4.0, DEV-Text im Binärprodukt, beide unveränderten VST3-IDs und SHA-256 verifiziert. SHA-256: `d786664fa64e48e4a018e3c2ff16c79b3170c1ad2a1020263c62da838081c5d5`.

3.0-Tag fd8df90, main ce49578 und veröffentlichter 3.0-Download bleiben unverändert. Kein 4.0-Release und kein neuer Tag. Keine Folgepakete A–J implementiert. Die endgültige praktische Studio-One-Abnahme steht aus. Insbesondere Kopien alter Projekte einschließlich Automation prüfen; siehe obige Hostgrenze. Nach Abschluss keine weiteren Entwicklungsschritte ohne neuen Auftrag.
