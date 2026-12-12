# STROMSCORE 4.2 DEV – MIDI festhalten

4.2 DEV erweitert ausschließlich Export und Mitschnitt. Spielarten, Musical Morphing und musikalische Engine stammen unverändert aus der veröffentlichten 4.1.

## Installation des DEV-Pakets

Studio One beenden. Das ZIP entpacken und den enthaltenen vollständigen Ordner **Stromscore.vst3** in den Windows-VST3-Ordner kopieren, üblicherweise `C:\Program Files\Common Files\VST3`. Eine vorhandene Installation vorher sichern. Danach Studio One neu starten und gegebenenfalls den Plugin-Scan erneuern. Keine Änderung der bisherigen Audiopuffer notwendig.

## Neue Szene exportieren: MIDI

1. Auf **MIDI** klicken, 1–4096 Takte eingeben und mit Enter bestätigen. Die Taktzahl wird im DAW-Projekt gespeichert.
2. MIDI einige Pixel ziehen: Ein Hintergrundauftrag bereitet eine neue Szene mit den aktuellen Einstellungen vor. Ein kleines Fortschrittsfenster zeigt die Berechnung; **Abbrechen** verwirft den Auftrag. Die Oberfläche bleibt bedienbar.
3. Sobald am MIDI-Feld ein Häkchen erscheint, das Feld erneut auf die DAW oder einen Ordner ziehen.

Der vorbereitete Export ist ein fester Snapshot des Vorbereitungszeitpunkts. Zum Exportieren inzwischen geänderter Einstellungen erneut auf MIDI klicken und vorbereiten. Frühere und zukünftige DAW-Automationsbewegungen werden nicht neu erfunden. Eine eingestellte endliche Szene und ihre Beendigungsart gelten weiterhin; für einen über die gesamte Exportdauer autonom fortlaufenden Durchlauf die Szenenlänge unbegrenzt lassen.

Ein generativer Export ist eine neue Aufführung. Er ist deshalb kein rückwirkender Abdruck der gerade gehörten Musik. Dafür REC verwenden. Instrumentenoktaven und Tonumfänge werden bereits im Generator berücksichtigt: Eine zusätzliche Bass-Transposition ist nicht erforderlich.

## Tatsächlich gespielte Musik aufnehmen: REC

- **REC im Stillstand:** Kreis und REC kennzeichnen die Aufnahmebereitschaft. Der nächste DAW-PLAY startet den Mitschnitt.
- **REC während PLAY:** Aufnahme ab dem nächsten verarbeiteten Audioblock. Das Quadrat kennzeichnet die laufende Aufnahme.
- **REC erneut oder DAW-STOP:** Mitschnitt abschließen. Die laufende Musik wird beim manuellen Aufnahmeende nicht unterbrochen.
- Danach steht dort die aufgenommene Dauer in Minuten/Sekunden; der Tooltip nennt die Dauer zusätzlich mit Millisekunden. Den fertigen Take zum Vorbereiten ziehen und nach dem Häkchen erneut in die DAW oder einen Ordner ziehen.
- Ein alter Take bleibt erhalten, solange eine neue Aufnahme nur vorbereitet ist. Erst der tatsächliche Aufnahmebeginn ersetzt ihn.

Aufgenommen wird die endgültige MIDI-Ausgabe einschließlich aller tatsächlich verwendeten Kanäle und Drums. Spät hinzukommende Stimmen und Pausen bleiben erhalten. Bei einem Beginn mitten in der Musik werden bereits gehaltene Töne und bekannte Controllerwerte am Take-Anfang rekonstruiert. Diese zusätzlichen Anfangsereignisse gehen nur in den Take, nicht an die Live-Instrumente. Ebenso werden noch offene Noten ausschließlich im Take abgeschlossen. Die Anfangsrekonstruktion setzt MIDI-Gates neu; vergangene Sample-Anschläge, Abklingphasen und der unbekannte Zustand externer Instrumente sind keine rekonstruierbare Audio-Vorgeschichte.

Seek und Loop lassen die Aufnahmetimeline nicht rückwärts laufen: Die während der Aufnahme tatsächlich verstrichene Spielzeit bleibt zusammenhängend; Tempo- und Taktwechsel werden mitgeschrieben. Es handelt sich nicht um eine Kopie der absoluten DAW-Taktzahlen und nicht um eine Aufnahme von Audio.

## Den Take anhören: Dreieck

DAW stoppen und das Dreieck drücken. STROMSCORE spielt ausschließlich den gespeicherten Take über die bisherigen MIDI-Ausgänge. Es wird dabei keine neue Musik komponiert und nichts erneut aufgenommen. Quadrat stoppt die Wiedergabe mit sicheren Notenenden; DAW-PLAY beendet sie ebenfalls und übergibt an den normalen Generator.

Die nachgeschalteten Instrumentenspuren müssen MIDI bei stehendem Transport empfangen. Der Host muss STROMSCORE weiter verarbeiten. Bei ausbleibenden Audiocallbacks zeigt der Button eine wartende Dreipunktanzeige statt einer vorgetäuschten Wiedergabe. Erneut klicken bricht die wartende Anforderung ab. Wenn Studio One das Routing im Stillstand unterbindet, den Take in die DAW ziehen und dort abspielen. STROMSCORE erhält keinen eigenen Instrumentenhost.

Beim Import in die DAW die gespeicherten Tempo-/Taktinformationen beachten. Zum Abhören importierter MIDI-Spuren den normalen STROMSCORE-Ausgang in der DAW stummschalten, damit nicht zusätzlich neue Musik generiert wird.

Die interne Testklangfunktion **Vorhören** befindet sich jetzt unter **MIDI / CC**. Sie ist vom Abspielen eines Takes zu unterscheiden.

## Grenzen und Speicherung

- Die Aufnahme ist ausdrücklich manuell. Ohne REC entsteht kein Verlauf und es gibt keinen rückwirkenden Ringspeicher.
- Ein Take hat 2.097.152 Ereignisplätze sowie 65.536 Tempo-/Taktkontexte und reservierte sichere Abschlussereignisse. Das sind etwa 49,55 MiB. Bei durchschnittlich 100 Ereignissen pro Sekunde reichen die Ereignisplätze rund 5 Stunden 49 Minuten; bei dichterer CC-Ausgabe entsprechend kürzer. Es gibt keine pauschale zeitliche Beschränkung für musikalische Pausen.
- Bei voller Kapazität wird der bis dahin vollständige Take kontrolliert beendet; Warnung und Ausrufezeichen machen die Grenze sichtbar. Die Musik läuft weiter.
- Takes liegen zunächst im RAM der jeweiligen Plugininstanz und werden nicht in den Projektzustand eingebettet. Für dauerhafte Sicherung rechtzeitig als MIDI herausziehen. Die Exporttaktzahl wird dagegen im Projekt gespeichert.
- MIDI-Dateien sind Format 1 mit einer Tempospur und je einer Spur pro tatsächlich verwendetem Kanal. Gemeinsam geroutete Rollen bleiben zusammengeführt. Generative Exporte verwenden weiterhin 960 PPQ; Mitschnitte 30.720 PPQ. Es findet keine musikalische Rasterquantisierung statt. Die MIDI-Datei kann Zeit dennoch nur in ganzzahligen Ticks und Tempo nur in ganzen Mikrosekunden je Viertel darstellen; der interne Take bewahrt die tatsächlichen Samplezeiten und seine Wiedergabe verwendet diese.
- Beim Anhören werden aufgezeichnete Controllerwerte ausgegeben. Beim Ende werden zuvor bekannte Controllerzustände der Instanz wiederhergestellt. Der tatsächliche Klang hängt weiterhin von den externen Instrumenten, deren Artikulationen und dem DAW-Routing ab.
