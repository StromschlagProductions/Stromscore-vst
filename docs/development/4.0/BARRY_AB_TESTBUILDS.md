# Barry-Feldkorrektur: getrennte Windows-DEV-Varianten A und B

> **Anwenderentscheidung vom 5. Dezember 2026:** V9 wird als weitere Entwicklungsgrundlage bevorzugt. V11 bringt keinen ausreichend wahrnehmbaren praktischen Zusatznutzen und wird vorerst nicht übernommen. Die A/B-Paketprüfungen unten bleiben historische Nachweise. Die weiterhin fehlende feine Feldreaktion und die gemeinsame Bedeutung des Wechselrasters sind in [GRID_RESPONSE_V9_AUDIT.md](GRID_RESPONSE_V9_AUDIT.md) kausal untersucht. Kein neuer Testbuild aus dieser Untersuchung.

5. Dezember 2026. Gemeinsame Produktionsbasis: 33f387c, Dokumentation/Variantenstudie 0cb438f. Version weiterhin 4.0 DEV. Das offizielle Release und der reguläre Entwicklungsbranch werden nicht verändert.

- **A / V9**, Testbranch `test/barry-lower-a-v9`: ausschließlich sechs profilspezifische Barry-Anker und vier tatsächlich geänderte Auswahlpräferenzen aus dem akzeptierten V9-Kandidaten. Originale Harmonien, Dauern, IDs und Rezepte bleiben erhalten. Die gemeinsame Bewegungsbeibehaltung bleibt unverändert.
- **B / V9+V11**, Testbranch `test/barry-lower-b-v9-v11`: dieselben Daten; zusätzlich frühere Ablösung nur bei tatsächlicher XY-Bewegung und gerade einteiliger Barry-Wendung. Innerhalb 0–35 % .8, Übergang bis 50 % zurück auf .5. Keine Aktivierung durch reine Z-Bewegung, im Stand, für mehrakkordige Vorlagen, andere Stile, eigene Akkorde/CUSTOM oder HARMONIE HALTEN. Die XY-Absicht wird bis zum eingestellten Wechselpunkt vorgemerkt; ein Parameterereignis zwischen zwei Schlägen darf nicht verloren gehen.

Die Paketnamen enthalten den konkreten Git-Commit. Beide Plugins behalten dieselbe reguläre Plugin-ID und Version; zum Vergleichen Studio One schließen und jeweils den gesamten `Stromscore.vst3`-Ordner ersetzen. Keine parallelen Kopien im Plugin-Suchpfad. Gleiche Projekte, Instrumente, Wurf/Seed, XYZ und CC-Bereiche verwenden. Keine Entscheidung wird vor dem Anwender-Hörtest als musikalisch überlegen bezeichnet.

Geplante gemeinsame DEV-Abnahme je Variante: 45 gezielte CTests einschließlich BarryLowerField, echte LIVE-Verbindung (9 Gruppen), Paketprüfer (7 Tests), pluginval Strictness 8, Prüfung des heruntergeladenen Windows-x64-ZIPs und der veröffentlichten SHA-256. Noch keine Windows-Freigabe in diesem Sicherungsstand. Keine vollständige neue Linux-/Sanitizer-Abnahme.

## Gesicherte Quellstände und lokaler Nachweis

- A: `f1c9ba6`, Windows-Lauf [47517899155](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47517899155).
- B: `9bb7550`, Windows-Lauf [47518214681](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47518214681).
- Identischer data-Baum: `afaf8d9efcf6e83b33326c1ed2be837bef2e82be`. B unterscheidet sich im musikalischen Laufzeitkern ausschließlich in der lokalen Beibehaltungsfunktion und der vorgemerkten XY-Absicht. Keine Änderung an Notenbesitz, Tonbindungen, Motiven, Rollenübergaben oder Zeitbasis.
- Neue gezielte lokale Prüfung je Variante bestanden: Originalbestand, alle Mehrakkorde und alle acht Profile auf Funktionsbereich geprüft; tatsächliche Ausgabe in zwölf Tonarten, Mute/Hold, warmem Sprung/Loop und unterschiedlichen Blockgrößen, deterministische Wiederholung, keine C++-Allokationen und geschlossene physische Ansprüche.
- [Direkter Produktionsvergleich](barry-ab-builds/comparison/RESULTS.json): **38/38 bytegleiche Schutzfälle** (14 andere Stil-/Z-Kontexte, 15 Standläufe, drei reine Z-Fahrten, drei Hold- und drei eigene Mehrakkordfälle). **6/9 aktive Barry-Fahrten unterscheiden sich tatsächlich**, ohne künstliche Notenerhöhung. Innerhalb beider Varianten stimmen die geprüften Noten-/CC-Ausgaben bei unterschiedlichen Blöcken überein (maximal ein Sample Timingtoleranz).
- [MIDI-Vergleiche der tatsächlichen Produktimplementierungen](barry-ab-builds/comparison/ACTUAL_MIDI_AB.zip), vollständig rückgelesen; alle geprüften Gate-Bilanzen geschlossen.

Die kurzzeitige XY-Absicht wird beim nächsten erlaubten Wechselpunkt verbraucht, ebenso bei einer regulären neuen Phrasenauswahl. Sie darf nicht nach einer bereits erledigten Materialentscheidung erneut wirken. Eine reine Z-Änderung setzt diese Zusatzabsicht nicht. Technische Note-off-/Tie-Ownership-Verfahren werden nicht umgebaut. Bei gleicher Harmonie müssen nicht künstlich neue Töne entstehen.

**Windows-Freigabe noch ausstehend** in diesem Sicherungscommit. Die Ergebnisse werden nach vollständiger Prüfung des jeweiligen Laufes und Downloadpakets ergänzt. Beide Testpakete sind alternative Installationen desselben Plugins, keine gleichzeitig verwendbaren Plugin-Identitäten.

## Abschließende technische Freigabe beider Pakete

**Beide Windows-Läufe erfolgreich**, keine ausgelassenen oder fehlgeschlagenen CTests. Je Variante **45/45 gezielte CTests**, **9/9 echte LIVE-Gruppen**, **7/7 Paketprüfer-Tests**, **pluginval Strictness 8 SUCCESS**. Zusätzlich wurden die tatsächlich heruntergeladenen ZIPs mit ihren veröffentlichten SHA-256-Werten, ZIP-CRC, direkter VST3-Bundle-Struktur, Windows-AMD64-Identität und Version 4.0 geprüft. Die Binärdateien sind verschieden und enthalten dieselben Plugin-Class-IDs; es handelt sich um alternative Installationen.

| Variante | Gebauter Commit | Separater Testbranch | Installationspaket |
|---|---|---|---|
| A – nur V9 | f1c9ba6 | test/barry-lower-a-v9 | [Windows-x64-VST3-DEV A](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47517899155/artifacts/15932666162) |
| B – V9 + V11 | 9bb7550 | test/barry-lower-b-v9-v11 | [Windows-x64-VST3-DEV B](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47518214681/artifacts/15932691353) |

- A: `Stromscore-v4.0-DEV-f1c9ba6-Windows-VST3.zip`, SHA-256 `922936dc2fa430734cf3729af0656b34007f8ba2e319554c58b7586589af2cc3`.
- B: `Stromscore-v4.0-DEV-9bb7550-Windows-VST3.zip`, SHA-256 `b8d33740cb9ca22d3776e68c56b1d6e513add1f8eedd354e0ae72d7386e158dc`.

[Nachweise beider Läufe](barry-ab-builds/windows/SUMMARY.json), [Identitäts-/Binärvergleich](barry-ab-builds/windows/AB_IDENTITY_CHECK.json), [kurze Studio-One-Hörtestanleitung](barry-ab-builds/HOERTEST.md). Die rohen CTest-/LIVE-Dateien, Quellbaumbezüge und pluginval-Protokolle liegen je Variante im Windows-Verzeichnis. Das Prüfskript `verify_windows.py` wurde für beide heruntergeladenen Pakete ausgeführt.

Die abschließenden Sicherungscommits ergänzen ausschließlich Bericht und Prüfnachweise; Source- und Datenbäume der gebauten Varianten bleiben unverändert. Kein Merge in den regulären Entwicklungsbranch, kein offizielles Release, kein Tag. Keine weitere musikalische Änderung. Technische Abnahme fertig; die musikalische Entscheidung zwischen A und B erfolgt nun durch den Anwender in Studio One.
