# Praktische Horns-Patchprüfung in Studio One

## Zweck und Vorbereitung

Erste Referenz: **Abbey Road One – Orchestral Foundations Horns**. Es werden weder Thematic Horns noch Grand Brass stillschweigend gleichgesetzt. Herstellerlisten der archivierten [Instrumentenstudie](../../../research/orchestral-colours/INSTRUMENTE.md) nennen Long, kurze Staccatissimo-/Marcato-/Tenuto-Techniken und Swells. Das liefert keine bestätigten Keyswitch-Nummern oder Umschaltzeiten des installierten Patches. Ein aufgenommenes SFZ oder Legato wird für Foundations Horns nicht angenommen.

1. Separates leeres Testprojekt anlegen, 4/4, **100 BPM**, keine Tempoautomation. Normale Abhörlautstärke zunächst deutlich reduzieren. Patchname, Pluginversion und gegebenenfalls Libraryversion notieren.
2. Horns auf einer direkt erreichbaren Instrumentenspur laden. Nur diese Spur abhören. Die Prüfdatei **direkt zum Instrument** routen, nicht durch STROMSCORE, MIDI-Transposition, Notenfilter oder eine zusätzliche Sound-Variations-Übersetzung. Zunächst kein doppeltes DAW-/Plugin-Mapping. MIDI-Kanal anpassen; 12 ist lediglich die vorhandene P1-Horns-Voreinstellung.
3. Musikreferenz `patchtest/00_HORNS_MUSIK_OHNE_KEYSWITCH.mid` an **Takt 1** importieren. Sie enthält MIDI 60, 62, 64 und 67 mit Velocity 80. Das sind Testtöne, keine Hersteller-Registergrenzen. Den tatsächlichen Klangbereich prüfen; bei Bedarf im Konfigurator die gesamte Musiklage ändern. Nicht die fertige Datei einschließlich Keyswitches pauschal transponieren.
4. Am geladenen Patch Long und genau **eine** kurze Technik wählen und deren tatsächliche Auslösetasten prüfen. Absolute MIDI-Nummern verwenden. MIDI 60 kann je Einstellung als C3 oder C4 erscheinen. Gegebenenfalls Studio-Ones MIDI-Monitor/Noteninspektor zur Zahlenkontrolle verwenden. Nicht allein von der gezeichneten Oktavbeschriftung auf die Nummer schließen.
5. Keyswitch-Tasten, Trigger-Modus, etwaige Velocity-Bedingung und gewählte Kurztechnik notieren. Sind für den Patch keine zwei notenbasierten Schalter eingerichtet, zunächst am Patch bewusst eigene Zuweisungen konfigurieren oder die Prüfung als „nicht verfügbar“ melden. Keine vermeintlichen Standardnoten ausprobieren lassen.

CC1/CC11 und weitere Klangparameter während eines Vergleichs unverändert lassen. Das Prüf-MIDI sendet **keine Controller** und setzt keine vorhandenen Werte zurück. Einen zu leisen Patch manuell hörbar einstellen und diese Einstellung dokumentieren. Sample-Ausklang, Dynamik und Aufnahme-Attack können die Beurteilung beeinflussen.

## Datei ohne Programmierkenntnisse anpassen

Das ZIP vollständig entpacken. `patchtest/PATCHTEST_KONFIGURIEREN.html` lokal in einem normalen Browser öffnen. Der Konfigurator läuft offline und spielt selbst nichts ab.

- Tatsächlichen Patchnamen, Zielkanal und gegebenenfalls Musik-Basiston eintragen.
- Die geprüften absoluten MIDI-Nummern für Long und die gewählte Kurztechnik eintragen; diese Felder sind **absichtlich leer**.
- Zuordnung und Spielbarkeit der Musiktöne ausdrücklich bestätigen. Dies bestätigt die Eingabe, noch nicht das akustische Umschaltverhalten.
- Zuerst „Testimpuls“ wählen und MIDI sowie Ereignisliste speichern. 50 ms Impulsdauer und Velocity 96 sind frei änderbare **Prüfwerte**, keine Herstellerdefaults.
- Bei unbekanntem Verhalten zusätzlich „Bis zur nächsten Umschaltung halten“ erzeugen und getrennt prüfen. Patchzustand vor jedem Durchlauf bewusst auf Long setzen. Nicht beide Dateien gleichzeitig abspielen.
- Eigene Zuordnung als JSON sichern. Beim Wiederladen verlangt die Testhilfe eine erneute Bestätigung des tatsächlich geladenen Patches. Die Datei enthält keine automatische akustische Freigabe und ist noch kein vom Plugin ladbares P2-Profil.

Die Impulsdauer ist die Haltezeit der technischen Umschalttaste, **nicht** der Vorlauf vor der Musiknote. Die Musik wird durch diese Einstellung nicht insgesamt verzögert. Die unterschiedlichen Vorläufe sind ausdrücklich in T08 notiert.

Der Konfigurator lehnt gleiche Umschalttasten und Kollisionen mit den vier Musiktönen ab. Velocitycodierte Mehrfachtechniken auf derselben Taste werden in dieser ersten Prüfung nicht modelliert. Die Umschalttasten bleiben absolut, während nur die Musiklage frei änderbar ist.

Alternativ mit Python 3, ohne Zusatzpakete: eigene Kopie von `patchprofil_LEER.json` ausfüllen und `python erstellen.py --profile EIGENE_ZUORDNUNG.json --output HORNS_PATCHTEST.mid` im Verzeichnis `patchtest` ausführen. Unausgefüllte/null-Tasten werden abgelehnt, niemals als MIDI 0 interpretiert.

## Ablauf: 32 Takte, 76,8 Sekunden

Die generierte Datei enthält Musik und Keyswitches auf **demselben Zielkanal in einem einzigen SMF-Typ-0-Track**. Nicht die technischen Noten allein auf eine andere Patchinstanz routen. Marker und die begleitende CSV identifizieren die Tests. Wenn Studio One Marker nicht übernimmt, die folgende Tabelle und Taktpositionen verwenden. Der Anfang hat einen Takt Vorlauf; bei Import an einer anderen Position verschiebt sich die Tabelle entsprechend.

| Test | Takt | Was hören/beobachten? |
|---|---:|---|
| T01 | 2–3 | Long und Short getrennt. Wird jeweils die beabsichtigte Technik aktiv? |
| T02 | 4–5 | Long hält sechs Viertel. Umschaltung zu Short in 4.3, anderer kurzer Ton in 5.1. Verändert/stoppt der Schalter den bereits klingenden Long-Ton? |
| T03 | 6 | Das MIDI-Gate der kurzen Note ist absichtlich eine Viertel lang; nach einer halben Viertel folgt Long auf anderer Höhe. Kein Beweis, dass das kurze Sample so lange klingt. |
| T04a / b | 8 / 9 | Gleicher Tick, unterschiedliche Reihenfolge: Long-Schalter → Long-Note → Short-Schalter → Short-Note; danach umgekehrt. Bleiben die Noten getrennt artikuliert oder gilt zuletzt gewählte Technik global? |
| T05 | 10–11 | Gleiche Musiktonhöhe erneut, vorher explizites Note-off. Long/Short/Long vergleichen. |
| T06 | 12 | Absichtlich überlappende gleiche Musiktonhöhe mit unterschiedlichen Technikwünschen. MIDI 1.0 besitzt hierfür keine eindeutige individuelle Noten-ID. Ein Abbruch oder Neuanschlag ist ein wichtiger Befund, keine Freigabe zur späteren unkontrollierten Ausgabe solcher Claims. |
| T07 | 14 | Long-Dreiklang und später Short auf einer anderen Tonhöhe. Bleiben Akkord und Mehrstimmigkeit intakt? |
| T08 | 16–22 | Sieben identische Short-Ziele in Zählzeit 3, nur der Keyswitch-Vorlauf ändert sich. Long-Referenz in jedem Takt. |
| T09 | 23 | Short-Taste ausdrücklich zwei Viertel gehalten; eine Note währenddessen, eine danach ohne weiteren Schalter. Bleibt Short oder kehrt der Patch zurück? „Latch“ nicht allein nach dem Namen interpretieren. |
| T10 | 25–26 | Gehaltene Note, manueller STOP/PLAY und separater Start mitten im Feld; siehe unten. |
| T11 | 28–29 | Manueller Seek, Loop und Start hinter der letzten Umschaltung; siehe unten. |
| Ende | 31–32 | Geplante Musik beendet; Ausklang und gegebenenfalls letzte technische Taste sicher freigegeben. Keine CC120/123-Panik im Test-MIDI. |

T04a/b ist eine absichtliche Belastungsprobe, **kein vorgeschlagenes Produktionsmuster**. Die MIDI-Datei schreibt die genaue Reihenfolge vor; ob Import, DAW und VST3-Weitergabe diese bei gleichem Zeitpunkt erhalten, ist mitzuprüfen. Zwei Technikwünsche am selben Tick garantieren keine unabhängige Mischartikulation.

Bei T06 sind zwei Note-ons und zwei Note-offs für dieselbe Musiknote absichtlich geschrieben. Eine reine aufsummierte Notenbilanz beweist nicht, dass die alte Stimme klanglich fortbesteht. Diese einzige gezielt problematische Überlappung getrennt von einem Fehler der anderen Tests bewerten.

### Tatsächliche Vorlaufzeiten

Bei 100 BPM und 960 PPQ entspricht ein Tick 0,625 ms. Auf dieser Zeitbasis werden angeforderte Millisekunden gerundet:

| Soll ms | Ticks | Tatsächlich ms |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 2 | 1,25 |
| 2 | 3 | 1,875 |
| 5 | 8 | 5 |
| 10 | 16 | 10 |
| 20 | 32 | 20 |
| 50 | 80 | 50 |

Nicht aus dem ersten erfolgreichen Versuch eine garantierte Mindestzeit ableiten. Die kurzen Fälle mindestens dreimal unter denselben Bedingungen wiederholen, dann nach Möglichkeit mit 64 und 128 Samples bei 44,1/48 kHz prüfen. Kleinsten zuverlässig funktionierenden Wert, Ausfälle und Blockgröße notieren. Die aufgezeichnete Sample-Attack/Legatozeit ist keine Keyswitch-Vorlaufmessung. Für einen belastbaren Timingvergleich gegebenenfalls Audio aufzeichnen und den Beginn der beabsichtigten Technik vergleichen.

## STOP/PLAY, Seek und Loop – manuelle Hostprüfung

Eine MIDI-Datei kann keine DAW-STOP-, Seek- oder Loop-Kommandos erzwingen. Diese Handlungen sind ausdrücklich vom Anwender auszuführen; ein Marker ist kein Transportereignis.

1. T10 normal von Takt 24 starten. In **25.3** stoppen, an unveränderter Position wieder starten. Technik, Note-offs, etwaige Hänger und Wiedereinsatz notieren.
2. Separat bei **25.3** starten, ohne vorher die Datei abzuspielen; Patch einmal bewusst auf Short, einmal auf Long voreinstellen. Im Dateiabschnitt fehlt vor dem Long-Anfang der bereits vergangene Long-Schalter. So wird erkennbar, ob die DAW Schalter/Noten rekonstruiert. Diese Testdatei selbst besitzt keinen Chase-Code.
3. Laufend und im Stillstand zu **29.2** springen, nachdem vorher Long bzw. Short aktiv war. Studio-Ones MIDI-Chase-/Notenverfolgungseinstellungen notieren, nicht deren Verhalten erraten.
4. Loop von **28.1 bis 30.1** setzen, mindestens drei Durchläufe. Der Long-Schalter steht absichtlich vor dem Loop bei 27.4. Unterscheiden sich erster Eintritt und Rücksprung? Dann zweiter Kontrollversuch mit Loopstart **27.4**, sodass die Umschaltung enthalten ist.
5. Einmal ganz an den Anfang zurückkehren. Bei hängenden Stimmen manuell den Host/Patch zurücksetzen und den auslösenden Test notieren; keine vermeintliche Sicherheit aus dem abschließenden Bilanztest ableiten.

Das ist eine Prüfung von Patch **und** tatsächlicher Studio-One-Routingkette, keine bereits implementierte STROMSCORE-Transportsteuerung. P2 muss später selbst vor benötigten Noten den Zielzustand zuverlässig herstellen.

## Rückmeldung und Freigabe

`ERGEBNISSE_LEER.csv` ausfüllen; zusätzlich Patchversion, Kanal, tatsächliche Tasten, Modus, Impulsdauer, Velocity, Musiklage, Tempo, Sample-Rate, Blockgröße, Sound-Variations-/Chase-Einstellungen und verwendete Zuordnungsdatei beilegen. Falls möglich kurzer Audiomitschnitt der problematischen Takte.

Entscheidend sind: sichere normale Umschaltung, Wirkung auf gehaltene Stimmen, Verhalten beim Tasten-Off, verlässlicher Vorlauf und Identität bei Neuanschlägen. **Ungeprüft bleibt ungeprüft.** Ein Patch, der alte Stimmen bei Umschaltung verändert, ist nicht pauschal unbrauchbar: feste Artikulationen bleiben möglich; automatische Wechsel dann nur bei tatsächlich konfliktfreiem Einsatz. Keine vorhandene Long-Note zur Erzwingung einer Kurztechnik abbrechen.

Anschließend die gleiche Prüfmethode bei den tatsächlich verwendeten Trumpets-/Low-Brass-Patches wiederholen; Horns-Ergebnisse nicht ungeprüft auf diese oder BBC Pro übertragen.
