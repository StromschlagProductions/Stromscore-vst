# STROMSCORE 4.2 – MIDI und RADIO

RADIO spielt das vorhandene STROMSCORE wie ein virtueller Musiker: Es bewegt Färbung, Intensität und UNRUHE und kann auf Wunsch den Stil wechseln. Es ersetzt keine Kompositionsengine und übernimmt nicht den DAW-Transport.

## Starten und übernehmen

1. Gewünschte Instrumente, Stil und Wechselraster einstellen. FAHRT ausschalten, falls sie aktiviert ist; ihre Einstellungen bleiben erhalten.
2. Oben links neben DRUM SEQ auf RADIO klicken. Der eingebettete Dialog enthält Geschwindigkeit, Verweildauer, maximale Intensität und maximale UNRUHE sowie die optionale Checkbox „Automatische Stilwechsel erlauben“.
3. RADIO STARTEN drücken und die DAW-Wiedergabe starten. Der Dialog schließt sich, RADIO wird grün. Standard: Geschwindigkeit 30 %, Verweildauer 65 %, Intensitätsgrenze 80 %, UNRUHE-Grenze 25 %, keine Stilwechsel, Stilwechselhäufigkeit 50 %.
4. RADIO erneut öffnen, um Einstellungen anzupassen oder RADIO STOPPEN zu drücken. Das beendet nur die Steuerung; Position und laufende Musik werden nicht zurückgesetzt.

XY selbst greifen, UNRUHE ändern oder diese Parameter über MIDI, Automation oder LIVE steuern: RADIO beendet sich unmittelbar. Auch ein bewusster Stilwechsel übergibt die Kontrolle. Danach an der erreichten Position weiterspielen. RADIO startet nicht selbst den Host.

STOP pausiert die Reise. PLAY setzt sie fort. Ein Seek oder Loop setzt die Reise nicht zurück; die musikalische Engine behandelt den Positionswechsel weiterhin wie bisher. Tempoänderungen verändern die reale Dauer der in musikalischer Zeit geplanten Bewegung. Bei geschlossenem Editor läuft RADIO über den vorhandenen Prozessor-Timer weiter. Voraussetzung sind Host-Audiocallbacks und ein arbeitender Host-Nachrichten-Thread. Blockiert dieser Thread, wird die Steuerung seltener aktualisiert; der Audiothread wartet nicht auf RADIO.

## Entspannt erkunden

Geschwindigkeit bestimmt die Dauer einer Fahrt, Verweildauer die Aufenthalte. RADIO kann exakt stehen bleiben, lokal erkunden, Morphing-Verbindungen besuchen, große gekrümmte Reisen unternehmen und zurückkehren. UNRUHE entwickelt sich unabhängig von XY. Kleine Grenzen schließen einen großen Teil des Feldes bewusst aus. Beim Start außerhalb einer Grenze erfolgt eine sanfte Annäherung statt eines Sprungs.

Die automatischen musikalischen Spielartvariationen innerhalb des gewählten Stils bleiben unabhängig von dieser Checkbox erhalten.

Ohne Rotationshäkchen bleibt der gewählte Stil erhalten, auch X-MAS oder Morricone über längere Zeit. Mit Rotation werden noch wenig besuchte integrierte Stile bevorzugt; Wechsel erfolgen nach mehreren Phrasen, nicht alle paar Sekunden. CUSTOM wird nie zufällig gewählt. Bewusst gewähltes CUSTOM lässt sich ohne Rotation spielen; seine tatsächlich gespeicherten Punkte dienen als Ziele.

**CUSTOM-Besonderheit:** Die bestehende zusätzliche CUSTOM-UNRUHE ist ein relativer Zusatz zum gespeicherten Material, keine Neufärbung dessen eigener Grundspannung. RADIO begrenzt diesen vorhandenen Stellwert. Die bestehende CUSTOM-Anzeige skaliert ihn als 80–100 %; z.B. 25 % des Zusatzreglers entsprechen 85 % dieser Anzeige. Die im gemerkten Material bereits enthaltene Spannung wird nicht nachträglich verändert. Bei normalen Stilfeldern sind die RADIO-Grenzen direkte 0–100 %-Grenzen der entsprechenden Parameter.

RADIO beobachtet ausgeführte Wendungen getrennt von angefahrenen Ankern. Es kann weder jedes Material garantieren noch Mute/Solo, Instrumentengrenzen oder das musikalische Wechselraster umgehen. Die endgültige Auswahl und alle musikalischen Übergänge bleiben Sache der vorhandenen Engine.

## Stilwechselhäufigkeit

Direkt unter „Automatische Stilwechsel erlauben“ liegt die Stilwechselhäufigkeit. Ohne Häkchen ist sie ausgegraut. „Selten“ bis „Häufig“, 0–100 %, Standard 50 %:

| Wert | Musikalischer Zielbereich |
|---|---|
| 0 % | 128–256 Takte |
| 25 % | 64–128 Takte |
| 50 % | 32–64 Takte |
| 75 % | 16–32 Takte |
| 100 % | 8–16 Takte |

Zwischenwerte werden kontinuierlich exponentiell interpoliert. Die Zeitpunkte variieren und orientieren sich am vorhandenen Acht-Takt-Phrasenraster. Bei Zwischenwerten wird die gewählte Zielzeit auf die nächste Phrasendauer gerundet (höchstens vier Takte Unterschied), damit etwa 99 % nicht starr auf einen einzigen Abstand zusammenfallen. Beginnt RADIO mitten in einer Phrase oder ist die passende Grenze noch nicht erreicht, erfolgt der Wechsel an der nächsten geeigneten Phrasengrenze; deshalb sind die Bereiche musikalische Zielzeiten, keine harten Transportfristen. Auch bei 100 % werden unterschiedliche Wartezeiten gewählt.

Änderungen während RADIO wirken auf die bereits laufende Wartezeit. Ist sie nach einer Erhöhung der Häufigkeit bereits abgelaufen, wechselt der Stil an der nächsten geeigneten Grenze. Erkundungsgedächtnis, XY-/UNRUHE-Entwicklung und laufende Musik werden nicht zurückgesetzt. Geschwindigkeit und Verweildauer bleiben unabhängig. CUSTOM bleibt von der Rotation ausgeschlossen.

## MIDI-Export vorbereiten

Im MIDI-Feld die gewünschte Länge von 1–4096 Takten eingeben und bestätigen. Die Datei wird im Hintergrund vorbereitet. Nach dem Häkchen das MIDI-Feld in die DAW oder einen Ordner ziehen. Dieser Export erzeugt eine neue Aufführung aus dem Einstellungs-Snapshot; für die tatsächlich gespielte Live-Performance REC verwenden.

## Mitschneiden

REC funktioniert unabhängig von RADIO: orange bedeutet bereit beziehungsweise aufnehmend, grün kennzeichnet einen fertigen Take. Ein kurzer Klick auf einen vorhandenen Take fragt nach, bevor eine neue Aufnahme vorbereitet wird. Abbrechen erhält den Take vollständig. Herausziehen per Drag-and-drop bleibt ohne Nachfrage möglich. Der Mitschnitt kopiert die endgültigen MIDI-Daten einschließlich der aus der Performance entstehenden Musik und CC-Verläufe; es wird kein zweites Mal transponiert.

RADIO-Einstellungen werden mit dem Projekt gespeichert. Nach erneutem Laden ist RADIO immer ausgeschaltet. Takes weiterhin rechtzeitig exportieren; sie werden wie bisher im RAM gehalten.

Aktuelle Oberflächenbilder: [Dunkel](../../oberflaeche-dunkel.png) und [Hell](../../oberflaeche-hell.png). Die Funktionen wurden vom Anwender praktisch in Studio One positiv abgenommen. Vorherige Releases bleiben verfügbar; Homepage und Gesamtbundle bleiben unverändert.
