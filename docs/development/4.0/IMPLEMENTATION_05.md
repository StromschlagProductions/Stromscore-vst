# Auftrag 05 – Musikalische Alternativen und Rückkehr

**Arbeitsstand, noch nicht zur Hörabnahme freigegeben.** Referenz: `fa3da47` / Produktquellen `3c93d0a`. Branch: `develop/stromscore-4.0`.

## Umgesetzter Pfad

`Interpretation` beschreibt eine ausdrückliche Materialentscheidung: stabile Harmonie-ID, bei eigenen Akkorden die geliehene Begleitquelle und eine Inhaltsbindung der unveränderten Benutzerfolge, automatische Flächen-/Bass-/Arp-Figuren, zulässige Schichtgruppen und einzelne Quellen vorhandener Schicht-/Sequencer-Verbraucher. Keine neue Zufallszahl und kein Transport- oder Motivspeicher-Snapshot wird übernommen.

Der bestehende XYZ-/Abwechslungskandidatenraum und die Stilgewichtungen bleiben maßgeblich. Eine begrenzte Suche erzeugt höchstens acht Vorschläge mit den vorhandenen Selektoren. Eine temporäre Variation dient ausschließlich zur Vorschlagsermittlung auf einer isolierten Engine-Kopie; sie wird weder im Live-Generator noch im Parameter, Verlauf oder Export eingestellt.

Die Prüfung spielt die vorhandene Engine kontinuierlich vom Anforderungszeitpunkt bis zum geplanten Einsatz und zwei Takte darüber hinaus. Es gibt keinen kalten Seek als Eignungsnachweis. Strukturvergleich aus Auftrag 04 und tatsächliche MIDI-Angriffe/-Freigaben müssen eine musikalische Änderung belegen. Velocity, CC, Kanäle, bloße Oktavänderungen und abweichende Alias-IDs reichen nicht aus. Unspielbare Quellen und ungeeignete Rückkehrpläne werden abgelehnt.

Die Probe-Renderings laufen auf einem instanzeigenen Hilfsthread. Ein Versuch, sie in kleinen Einheiten im Audiothread auszuführen, wurde wegen zusätzlicher Spitzen verworfen. Der Audiothread übergibt nur begrenzte Werte über drei reservierte Mailbox-Slots, prüft aktuelle Vorgaben und übernimmt an einem festen musikalischen Zeitpunkt. Keine Sperren, Dateioperationen oder neuen Heap-Allokationen im Audiopfad. Späte Ergebnisse und überholte Anforderungen werden verworfen. Schnelle Klicks ersetzen die noch offene Anforderung.

Eine feste Vorlaufreserve und der nächste Takt bestimmen die Übernahme; eine nahe Basszellengrenze kann Vorrang erhalten. Unveränderte Komponenten behalten ihre Phase. Unabhängige Pedale und gemeinsame Harmonieansprüche werden durch die vorhandenen Besitzer weitergeführt und harmonisch abgeglichen. Der DAW-Transport und das gemeinsame Motivgedächtnis werden nicht zurückgesetzt.

## Verlauf und Bedienung

Acht tatsächlich übernommene Vorgängerentscheidungen; kein Eintrag für verworfene Kandidaten. ZURÜCK prüft die gespeicherte Idee unter den aktuellen Vorgaben und setzt sie an der aktuellen Zeit fort. Unpassende Harmonik, inzwischen veränderte eigene Akkorde, manuelle Vorgaben oder nicht mehr spielbare Quellen führen zu einer ehrlichen Ablehnung. Natürliche Entwicklungen werden nicht als weitere Benutzerauswahl in den Verlauf geschrieben.

Die GUI zeigt ALTERNATIVE und ZURÜCK sowie Suche, wartenden Einsatz, Übernahme oder Nichtverfügbarkeit. Das XYZ-Quadrat bleibt 208 × 208. Die bisherige Variation bleibt hinter „…“ als Expertenfunktion; ABWECHSLUNG wird nicht umgebaut. Aktuelle ausdrückliche Materialentscheidungen werden mit dem Projekt gespeichert und beim MIDI-Export verwendet. Der Rückkehrverlauf bleibt sitzungsbezogen.

## Noch zu vervollständigen

- Gezielte Tests einschließlich tatsächlichem Plugin, Verlauf, Grenzbedingungen, Transport und Export abschließen.
- Vollständige unveränderte MIDI-Regression gegen `fa3da47` nachweisen.
- A/B-MIDI-Beispiele, Materialauswertung und Audio-Mehrkosten dokumentieren.
- Vollständige CI-/Sanitizer-/Windows-/pluginval-Prüfung und Windows-DEV-Artefakt.

Noch keine Aussage einer bestandenen musikalischen Hörabnahme. Kein Release oder Tag.
