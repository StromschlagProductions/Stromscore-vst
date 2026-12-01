# Auftrag 05 – Musikalische Alternativen und Rückkehr

**Technische Endprüfung läuft; musikalische Hörabnahme steht aus.** Referenz: `fa3da47` / Produktquellen `3c93d0a`. Branch: `develop/stromscore-4.0`. Eingefrorene Produktquellen: `359f73c`, Source-Baum `78ad014ae33452fa3c4ea5abf99272cd622645e8`.

## Umgesetzter Pfad

`Interpretation` beschreibt eine ausdrückliche Materialentscheidung: stabile Harmonie-ID, bei eigenen Akkorden die geliehene Begleitquelle und eine Inhaltsbindung der unveränderten Benutzerfolge, automatische Flächen-/Bass-/Arp-Figuren, zulässige Schichtgruppen und einzelne Quellen vorhandener Schicht-/Sequencer-Verbraucher. Keine neue Zufallszahl und kein Transport- oder Motivspeicher-Snapshot wird übernommen.

Der bestehende XYZ-/Abwechslungskandidatenraum und die Stilgewichtungen bleiben maßgeblich. Eine begrenzte Suche erzeugt höchstens acht Vorschläge mit den vorhandenen Selektoren. Eine temporäre Variation dient ausschließlich zur Vorschlagsermittlung auf einer isolierten Engine-Kopie; sie wird weder im Live-Generator noch im Parameter, Verlauf oder Export eingestellt.

Die Prüfung spielt die vorhandene Engine kontinuierlich vom Anforderungszeitpunkt bis zum geplanten Einsatz und zwei Takte darüber hinaus. Es gibt keinen kalten Seek als Eignungsnachweis. Strukturvergleich aus Auftrag 04 und tatsächliche MIDI-Angriffe/-Freigaben müssen eine musikalische Änderung belegen. Velocity, CC, Kanäle, bloße Oktavänderungen und abweichende Alias-IDs reichen nicht aus. Unspielbare Quellen und ungeeignete Rückkehrpläne werden abgelehnt.

Die Probe-Renderings laufen auf einem instanzeigenen Hilfsthread. Ein Versuch, sie in kleinen Einheiten im Audiothread auszuführen, wurde wegen zusätzlicher Spitzen verworfen. Der Audiothread übergibt nur begrenzte Werte über drei reservierte Mailbox-Slots, prüft aktuelle Vorgaben und übernimmt an einem festen musikalischen Zeitpunkt. Keine Sperren, Dateioperationen oder neuen Heap-Allokationen im Audiopfad. Späte Ergebnisse und überholte Anforderungen werden verworfen. Schnelle Klicks ersetzen die noch offene Anforderung.

Eine feste Vorlaufreserve und der nächste Takt bestimmen die Übernahme; eine nahe Basszellengrenze kann Vorrang erhalten. Unveränderte Komponenten behalten ihre Phase. Unabhängige Pedale und gemeinsame Harmonieansprüche werden durch die vorhandenen Besitzer weitergeführt und harmonisch abgeglichen. Der DAW-Transport und das gemeinsame Motivgedächtnis werden nicht zurückgesetzt.

## Verlauf und Bedienung

Acht tatsächlich übernommene Vorgängerentscheidungen; kein Eintrag für verworfene Kandidaten. ZURÜCK prüft die gespeicherte Idee unter den aktuellen Vorgaben und setzt sie an der aktuellen Zeit fort. Unpassende Harmonik, inzwischen veränderte eigene Akkorde, manuelle Vorgaben oder nicht mehr spielbare Quellen führen zu einer ehrlichen Ablehnung. Natürliche Entwicklungen werden nicht als weitere Benutzerauswahl in den Verlauf geschrieben.

Die GUI zeigt ALTERNATIVE und ZURÜCK sowie Suche, wartenden Einsatz, Übernahme oder Nichtverfügbarkeit. Das XYZ-Quadrat bleibt 208 × 208. Die bisherige Variation bleibt hinter „…“ als Expertenfunktion; ABWECHSLUNG wird nicht umgebaut. Aktuelle ausdrückliche Materialentscheidungen werden mit dem Projekt gespeichert und beim MIDI-Export verwendet. Der Rückkehrverlauf bleibt sitzungsbezogen.

## Tatsächlicher musikalischer Nachweis

24 kontinuierliche A/B-Paare über je 64 Takte, acht Stile × drei feste XYZ-Punkte, zeigen sämtlich eine reale musikalische Änderung. D / 100 BPM / 4/4 / Variation 3 / Abwechslung 0,60. Anforderung nach 8, 16, 40 Takten, Rückkehr nach 24, 48. 71 von 72 Alternativen und 36 von 48 Rückkehranfragen werden angenommen; keine Mindestquote erzwungen. Die tatsächliche Übernahme liegt in dieser Matrix ein bis zwei Takte nach Anforderung (2,4–4,8 Sekunden). Die isolierte Offline-Suche benötigte einschließlich Hilfsthread-Aufwachen median 22 ms, maximal 148,5 ms; das ist keine Zusicherung unter beliebiger Systemlast.

Konkretes Beispiel Dark Synth, mittleres XYZ: Nach Übernahme bei nullbasierter Taktposition 10 wechselt AR von der Viertelnotenfolge relativ zum Einsatz `0:65, 0,25:72, 0,5:77, 0,75:72` (je etwa 0,087 Viertel lang) zu `0:62, 0,5:69, 1:74, 1,5:69` (je 0,21 Viertel). KB wechselt gleichzeitig von einer vorhandenen synkopierten Figur zu einer anderen registrierten Bassfigur. Das sind reale Tonklassen-/Rhythmusunterschiede; keine bloße Oktav- oder Velocityänderung. Neutral und Williams zeigen ebenfalls belegte andere Harmonien und Figuren. Vollständige Beispiele: [MIDI_LISTENING.md](auftrag05/MIDI_LISTENING.md), exakte Ausschnitte in `NOTE_EXAMPLES.json`, alle 48 Dateien in `midi/ALTERNATIVE_AB_MIDI.zip`.

Die Untersuchung der 16 Experten-Variationen umfasst zusätzlich 128 × 64 Takte. [MATERIAL_ANALYSIS.md](auftrag05/MATERIAL_ANALYSIS.md) trennt tatsächlich referenzierte musikalische Inhalte, Stock-Figurfamilien, ausgewählte Harmonik und nicht auflösbare Quellenreferenzen. Die Auswertung ist eine Stichprobe an Taktgrenzen, kein Beweis vollständiger Erreichbarkeit des gesamten Vokabulars. Insbesondere gespeicherte Originalmotive werden nicht durch ALTERNATIVE ersetzt. Ein vollständiger Ersatz der bisherigen 16 Entscheidungsvarianten ist **nicht** nachgewiesen; deshalb bleibt „…“ ausdrücklich erhalten. Kein Repertoire wurde entfernt oder exklusiv an ALTERNATIVE gebunden. Ohne Bedienung bleiben XYZ-Fahren, Abwechslung und natürliche Entwicklung unverändert. Keine periodischen automatischen Alternative-Wechsel eingeführt.

## Grenzen des Bedienvertrags

- Maximal acht Vorschläge und ein zweitaktiges Nachweisfenster. Eine erst später hörbar andere Idee kann verworfen werden. „Keine Alternative“ bedeutet keine geeignete Idee innerhalb dieser begrenzten Suche, nicht eine erschöpfende Unmöglichkeitsbehauptung.
- Die vorherige beschlossene Materialidee wird am aktuellen musikalischen Zeitpunkt geprüft. Keine damaligen Note-für-Note-Ereignisse, Motivcursor, vergangenen XYZ-Fahrten oder Transportpositionen werden restauriert. Eine unpassende Rückkehr bleibt abgelehnt und verbraucht keinen Verlaufseintrag.
- Das kurze harmonische Präsentationsfenster endet an einer Phrasengrenze frühestens zwei Takte nach Einsatz. Danach setzt natürliche harmonische Entwicklung wieder ein. Keine implizite dauerhafte Harmony-Lock-Funktion. Unveränderte Schicht-/Sequencerquellen können ihre Phase behalten; nicht angegebene Quellen übernehmen keine Rolle und löschen keinen bisherigen Spieler.
- Projektzustand speichert die aktuelle explizite Materialentscheidung, nicht den achtstufigen Sitzungsverlauf. Der vorhandene Export rendert wie bisher eine frische Szene mit der aktuellen Entscheidung; er ist kein Mitschnitt der historischen Button- und Automationsfolge.
- Bei Stop, Positionssprung oder veränderten musikalischen Vorgaben wird eine laufende Suche abgebrochen. Eine am Stop gedrückte Alternative wird als gestoppt angezeigt. Nach Start ist die neue Anforderung wieder möglich. Stilwechsel löscht den nicht mehr passenden Rückkehrverlauf.
- Rechenzeitüberschreitung führt zu ausdrücklich verspäteter Ablehnung, nicht zu einem zufällig verspäteten musikalischen Wechsel. Die Tests definieren die fertig berechnete Hilfsthreadantwort als vollständigen Kontrollinput und warten ausschließlich außerhalb des Audiocallbacks. Keine Behauptung erfolgreicher deadline-unabhängiger Bedienung bei beliebiger Betriebssystemlast.
- Externe Instrumentenpatches sind unbekannt. Die Eignung beruht auf den bestehenden Generatorannahmen, Benutzerregistern und Artikulationsgrenzen. Musikalische Überzeugungskraft muss praktisch gehört werden.

## Technische Prüfungen

Lokal erfolgreich: vier gezielte Kern-Testgruppen, 26 tatsächliche Prozessorprüfungen einschließlich aller acht Stile, State-Roundtrip und Live-/Export-Gleichheit; 736 von 736 vollständige geordnete Note-/CC-Renderings ohne neue Bedienung exakt gleich zur Referenz. Die Kernvergleiche prüfen unter anderem zwölf Transpositionen, 3/8, 5/8 und 7/8 sowie weitere unterstützte Taktarten, 60/137 BPM, Swing bis 0,95, unterschiedliche Blockgrößen, manuelle Muster, beide Follow-Konstellationen, eigene Akkorde, extreme/eingeschränkte Register, Mute und geteilte Kanäle. Zusätzliche Blockgrößenvergleiche führen tatsächlich übernommene Ideen über Loop, Seek und Stop/Neustart. Physische Note-on/off-Bilanzen bleiben ausgeglichen; keine neuen Audio-Thread-Allokationen im kontrollierten Kern-/Prozessorpfad.

Die neue Suche enthält zwei bewusst abgesicherte Detailfälle: Eine korrekt zugelassene Goldsmith-AR-Zelle darf am nächsten Akkord regulär enden und wird nicht fälschlich wegen einer zwei Takte später verschwundenen Quellenwahl abgelehnt. Leere Quellvorgaben sind keine Anweisung, bestehende unabhängige Sequencer/Schichtgruppen zu löschen oder neu zu phasen. Laufende Stock-Motiv-/AR-Gates werden vor neuer Harmonie gegen deren tatsächliche Restdauer geprüft; ungeeignete Wechsel werden ohne Abbruch des Motivmaterials abgelehnt.

Der erste Windows-Lauf `46658626180` scheiterte beim Kompilieren des verschachtelten GUI-Menü-Captures unter MSVC. Der sichere GUI-Zeiger wird nun unmittelbar davor erzeugt und als Wert eingefangen. Keine musikalische Änderung durch diesen Build-Fix. Alle übrigen Source-Dateien entsprechen dem bereits lokal vermessenen Stand `26627c8`; der neue Windows-/Linux-Lauf prüft exakt `359f73c`.

Ausführliche Callback-Messung mit 40 Profil-/Pufferkombinationen: [PERFORMANCE.md](auftrag05/PERFORMANCE.md). Kein Probe-Rendering im Audiothread, aber weiterhin einzelne Budgetüberschreitungen bei kleinen Puffern; keine harte Echtzeitgarantie. Keine allgemeinen Performance-Refactorings in diesem Auftrag.

Windows `46660072700`: **84/84 Tests, pluginval Strictness 8 SUCCESS und Paketprüfung bestanden**. ZIP unabhängig heruntergeladen und SHA-256, CRC, PE-x64 sowie 4.0-DEV-Kennzeichnung geprüft. [Windows-Download](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46660072700/artifacts/15496700840), 30 Tage verfügbar. Inneres ZIP `Stromscore-v4.0-Windows-VST3.zip`, SHA-256 `f62d6c2a4284346de0f88fb20a6b49fe79e719493824655f84b18ddef81885a5`. Das äußere GitHub-Artefakt enthält dieses Installations-ZIP und die Prüfsumme. Installations-ZIP entpacken und den gesamten Ordner `Stromscore.vst3` bei geschlossenem Studio One nach `C:\Program Files\Common Files\VST3` kopieren. Anschließend Studio One neu starten und Plugins bei Bedarf neu einlesen.

Die noch laufende vollständige Linux-/ASan-/UBSan-Prüfung wird abschließend in `auftrag05/QUALIFICATION.json` eingetragen. Noch ausstehende Resultate nicht als bestanden behandeln. Kein Release oder Tag.

## Relevante Stellen

`Interpretation.h`: Wertmodell und Mailbox; `InterpretationAdapter.h`: Katalogprüfung, Aufnahme und musikalische Übernahme; `AlternativeSearch.h`: isolierter Kandidatennachweis; `AlternativeSession.h`: Hilfsthread, Abbruch und Verlauf; `InterpretationState.h`: Projektzustand. `PluginProcessor.cpp/.h` bindet Host/Vorhören, State und Export an, `PluginEditor.cpp/.h` die kompakte Bedienung. Schicht-/Sequencerpräferenzen werden in `LayerAdapter.h` und `SequenceAdapter.h` ausschließlich nach den vorhandenen musikalischen Eignungsprüfungen berücksichtigt. Keine neue parallele Kompositions- oder Notenverwaltungsengine.
