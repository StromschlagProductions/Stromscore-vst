# Mitgelieferte und eigene Instrumentenprofile – verbindlicher P2-Nachtrag

9. Dezember 2026. Ergänzung des Anwenders zur P2-Vorbereitung. Historischer Plan mit aktuellem Nachtrag: Die ersten drei Foundations-Vorlagen werden inzwischen im [P2-Runtime-Auftrag](RUNTIME.md) implementiert und technisch geprüft. Die akustische Abnahme steht aus.

## Priorisierte geprüfte Profile

Neben vollständig manuellen und per MIDI erlernbaren Zuordnungen sollen später geprüfte Instrumentenprofile mit STROMSCORE geliefert werden. Vorrangig:

| Priorität | Instrument / Patch | Aktueller Stand |
|---|---|---|
| 1 | Abbey Road One Foundations Horns | Belegung C-2–F♯-2 (MIDI 0–6) vom Anwender bestätigt; Vorlage implementiert; Umschaltverhalten/Vorlauf praktisch offen |
| 2 | Abbey Road One Foundations Trumpets | Belegung C-2–F♯-2 (MIDI 0–6) bestätigt; Vorlage implementiert; Umschalteigenschaften praktisch offen |
| 3 | Abbey Road One Foundations Low Brass | Belegung C-2–F♯-2 (MIDI 0–6) bestätigt; Vorlage implementiert; Umschalteigenschaften praktisch offen |
| 4 | Thematic Horns | Tatsächliche Zuordnungen und praktische Prüfergebnisse ausstehend |
| 5 | Thematic Trumpets | Tatsächliche Zuordnungen und praktische Prüfergebnisse ausstehend |
| 6 | Grand Brass | Tatsächliche Zuordnungen und praktische Prüfergebnisse ausstehend |

Perspektivisch weitere Abbey-Road-One-Instrumente und **BBC Symphony Orchestra Professional**. Die Reihenfolge ist eine Arbeitspriorität, keine musikalische Qualitätsrangfolge. Foundations, Thematic und Grand Brass sind getrennte Patchverträge. Keine Keynummern, Artikulationslisten, Polyphonie- oder Umschalteigenschaften allein wegen derselben Herstellerfamilie übertragen.

Die tatsächlichen Zuordnungen reicht der Anwender anhand seiner installierten Instrumente nach. Bis dahin bleiben alle nicht bestätigten Keyswitch-Werte leer. Die archivierte Herstellerrecherche kann Technikkandidaten benennen, ersetzt aber nicht die praktische Bestätigung am konkreten Patch. Aktuell ist **keines** dieser sechs Profile als vollständig akustisch geprüft freigegeben. Für die drei Foundations-Profile sind die Tastenbelegungen inzwischen bestätigt; die ausdrücklich als Hypothese gekennzeichnete Umschaltung wird im P2-Auftrag erprobt.

## Inhalt eines geprüften Profils

Mitgelieferte und eigene Profile verwenden dasselbe bibliotheksunabhängige Datenmodell:

- Eindeutige Profil-ID, Format-/Profilrevision, Instrument-/Patchname und geprüfte Plugin-/Libraryversion, soweit feststellbar.
- Tatsächlich verfügbare Artikulationen mit ihrer abstrakten musikalischen Funktion. „Nicht verfügbar“, „noch nicht geprüft“ und „vorhanden, aber noch nicht zugeordnet“ bleiben verschiedene Zustände.
- Bestätigte absolute Keyswitch-Noten, gegebenenfalls nötige Velocity, Trigger-Modus, Halte-/Freigabeverhalten und besondere technische Bedingungen pro Zuordnung. Kein Oktavname ohne MIDI-Zahl als alleinige Identität.
- Soweit praktisch geprüft: verlässlicher Vorlauf samt Messbedingungen, Verhalten bereits gehaltener Stimmen, Gleichzeitigkeit verschiedener Techniken, wiederholte gleiche Tonhöhen, relevante Polyphonie-/Gategrenzen sowie STOP/PLAY-, Seek- und Loop-Ergebnisse.
- Herkunft und Prüfstatus der einzelnen Angaben. Ein bestätigter Keyswitch ist noch kein Beleg für polyphone Mischartikulationen oder für einen erfolgreichen Start ohne Vorlauf. Unbekannte Eigenschaften dürfen nicht als positive Fähigkeit gespeichert werden.

„Mitgeliefert und geprüft“ bedeutet eine dokumentierte, getestete Zuordnung für den angegebenen Patchstand. Es bedeutet weder eine automatisch erkannte Installation noch einen garantierten unveränderlichen Herstellerstandard. Abweichende Einstellungen oder Patchupdates können eine erneute Bestätigung erfordern. Keine universellen UACC-/CC32-Defaults ergänzen.

Die Profilnamen sind Instrumentenkonfiguration, keine Sonderlogik im musikalischen Kern. Ein musikalischer Long-/Marcato-/Kurzauftrag bleibt derselbe, unabhängig davon, ob die technische Zuordnung aus einer mitgelieferten Vorlage, manueller Eingabe oder MIDI-Lernen stammt.

## Vollständig individuell veränderbar

Jede vorbelegte Zuordnung und jede dazugehörige technische Einstellung muss jederzeit editierbar und, wo sinnvoll, neu erlernbar sein. Der Anwender kann das Ergebnis als **eigenes Instrumentenprofil** speichern und später wieder laden. Keine gesperrten ARO-/BBC-Zuweisungen und kein reduzierter Funktionsumfang für eigene Profile.

Die ausgelieferte Vorlage bleibt als wiederherstellbare Basis erhalten. Eine Änderung arbeitet auf einer editierbaren Kopie; „Als eigenes Profil speichern“ erzeugt eine eigene ID und kann die Herkunftsprofil-ID/-revision rein informativ behalten. Eine Änderung an Taste oder Trigger-Modus verliert die bisherige Bestätigung für die betroffene Zuordnung, ohne unveränderte dokumentierte Angaben pauschal zu verwerfen. Ein aktualisiertes mitgeliefertes Profil überschreibt weder eine eigene Kopie noch bestehende Projekte ungefragt.

Projektzustand speichert weiterhin den tatsächlich verwendeten Profil-Snapshot. Laden, Speichern, Prüfen und Aufbereiten erfolgen außerhalb des Audiothreads. Keine globale mutable Artikulationszuständigkeit zwischen Plugininstanzen. Die Bereitstellung von Vorlagen verändert weder Kanalwahl noch Instrumentenaktivierung automatisch. Standard für neue Instanzen bleibt ohne unbestätigte automatische Umschaltung.

## Aufnahme in die spätere Implementierung

1. Nachgereichte Anwenderdaten pro Patch/Version erfassen und Unklarheiten offenhalten.
2. Zuordnungen technisch validieren und die entscheidenden Umschalteigenschaften praktisch mit dem dokumentierten MIDI-Verfahren prüfen. Das aktuelle Horns-Prüfpaket ist ein Long-/Kurz-Ausgangspunkt, kein Vollnachweis sämtlicher Techniken dieser sechs Patches.
3. Nur bestätigte Zuordnungen und deren tatsächlich belegten Fähigkeiten als mitgeliefertes Profil freigeben. Ein in Teilbereichen geprüftes Profil weist seinen begrenzten Umfang aus; keine ungeprüften Techniken automatisch aktivieren.
4. Im geplanten ARTIKULATIONEN-Dialog mitgelieferte und eigene Profile auswählbar machen, sämtliche Zuordnungen bearbeiten/lernen und als eigene Kopie speichern lassen. Dieselben Konfliktprüfungen, Transport-/Ownership- und Exportverträge gelten für beide Herkunftsarten.

**Dieser Nachtrag beginnt keinen dieser Runtime-Schritte.** Zunächst folgen die tatsächlichen Patchzuordnungen und die praktische Prüfung durch den Anwender.
