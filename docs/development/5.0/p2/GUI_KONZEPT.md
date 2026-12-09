# Kompakte instrumentenspezifische Artikulationskonfiguration

Konzept für P2 nach Patchprüfung, **noch keine Plugin-GUI-Implementierung**. P1-Fenster, beide Themes, Skalierung und persönliche SZENE-/FAHRT-Faltung bleiben erhalten. Gegenstimme und Melodie bleiben genau so hoch und ausgerichtet wie die anderen Basiskästen.

## Einstieg im Instrumentenkasten

In der vorhandenen Patchzeile der neuen Instrumente ersetzt **ARTIKULATIONEN** die bisherige statische Patchbeschreibung. Kein zusätzlicher Regler und keine zusätzliche Reihe; Kastenhöhe und Intensitäts-/Oktav-/Umfangszeilen bleiben stabil. Eine kompakte Beschriftung/Tooltip kann „Fest: Long“ bzw. „Auto: eigenes Horns-Profil“ zeigen. Keine zusätzlichen M/S-Buttons oder Aktivitätslampen; die globale Leiste bleibt zuständig.

Die erste aktivierte automatische Funktion ist auf Horns/Trumpets/Low Brass begrenzt. Piano bleibt fest; ein dort später gleichartig zugänglicher Konfigurationsdialog darf keine noch unwirksame Piano-Automatik vortäuschen. Die gleiche Dialogstruktur ist auf weitere vorhandene Rollen übertragbar, ohne sie jetzt schon umzustellen.

## Dialoginhalt

```text
HORNS – ARTIKULATIONEN
Steuerung:  (●) Fest / keine Umschaltung   ( ) Automatisch
Feste Technik: Long              Profil: Eigene Horns-Zuordnung
Instrument / Patch / Version: [informativer eigener Name]

Funktion       verfügbar    MIDI-Taste       Lernen    Status
Long           [x]          [— / 0..127]     [Lernen]  ungeprüft
Staccato       [ ]          [—]              [Lernen]  nicht zugeordnet
Staccatissimo  [ ]          [—]              [Lernen]  nicht zugeordnet
Marcato        [ ]          [—]              [Lernen]  nicht zugeordnet
Sforzando      [ ]          [—]              [Lernen]  nicht verfügbar
Tenuto         [ ]          [—]              [Lernen]  nicht zugeordnet
Swell          [ ]          [—]              [Lernen]  Dauervertrag offen

Profil wählen: [Mitgeliefert / Eigene Profile]
[Eigene Zuordnung laden] [Als eigenes Profil speichern]
Ausgewählte Zuordnung: Modus / Velocity / Off / geprüfter Vorlauf
Hinweis/Konflikt: konkret benennen, keine automatische Reparatur
```

Die Darstellung ist schematisch; keine fertigen Checkbox-/Factorywerte. Beim tatsächlichen Neuprofil sind keine Keynummern eingetragen, Auto ist AUS. „Nicht verfügbar“ und „noch nicht geprüft“ unterscheiden. Perspektivische Techniken/CC-Zuordnungen nicht als bereits nutzbare Steuerelemente präsentieren. Nur die jeweils gewählte Zeile zeigt die technischen Details; keine breite Hauptoberfläche voller Patchparameter.

## Absolute Tasten und Lernen

Nach dem ausdrücklichen Anwendernachtrag sind **Notennamen die primäre Anzeige**, beispielsweise C-2, C♯-2 und D-2. Die absolute MIDI-Nummer bleibt ergänzend im Tooltip: C-2 = MIDI 0, C3 = MIDI 60. Intern und in Profildateien bleiben absolute MIDI-Zahlen eindeutig erhalten. Musik-Benutzeroktave und Umfangsanlernen verändern die technische Taste nicht.

„Lernen“ aktiviert genau eine Zielfunktion, zeigt den eintreffenden absoluten MIDI-Wert und verlangt eine bewusste Übernahme. Ein bereits laufendes anderes Anlernen wird beendet. ESC/Schließen bricht ab. Ein leerer Wert ist „nicht zugeordnet“, niemals Note 0. Das bestehende Keyboard-Thru ist sichtbar zu berücksichtigen; eine gelernte KS-Taste darf nicht versehentlich als Konzertton angespielt oder in ein Motiv aufgenommen werden. Kein automatischer Testton beim bloßen Öffnen des Dialogs.

## Wiederverwendbare Profile und Projektzustand

Ein eigenes Instrumentenprofil enthält die bibliotheksunabhängigen technischen Zuordnungen und explizite Patchfähigkeiten. Dateiname/Librarytext sind informativ, nicht Teil der musikalischen Entscheidung. Projektzustand speichert die konkrete verwendete Zuordnung als Snapshot; ein später geändertes externes Profil darf alte Projekte nicht verdeckt umstellen. Laden/Speichern/Validierung erfolgen außerhalb des Audiothreads, Runtime erhält einen vorbereiteten unveränderlichen Snapshot mit Revision.

„Fest / keine Umschaltung“ ist vollständig nutzbar und erzeugt keine Keyswitches. „Automatisch“ ist erst mit gültiger und ausdrücklich bestätigter Zuordnung wirksam. Fehlende Technik, Tastenkollision, inkompatibler geteilter Kanal oder unklarer Trigger-Modus erscheinen als konkreter Konflikt. Keine geratenen ARO-/BBC-Defaults. Sobald entsprechende Anwenderdaten vorliegen und geprüft sind, stehen auch **mitgelieferte Instrumentenprofile** zur Wahl. Priorität und Prüfumfang: [INSTRUMENTENPROFILE.md](INSTRUMENTENPROFILE.md). Aktuell sind noch keine solchen Profile freigegeben. Das Offline-Prüfprofil dieses Auftrags ist bewusst **noch kein fertig importierbares Plugin-Profilformat**.

Auch nach Wahl eines mitgelieferten Profils bleiben alle Tasten, verfügbaren Funktionen und technischen Zuordnungen editierbar bzw. erlernbar. Änderungen erfolgen in einer eigenen Kopie und lassen sich mit eigenem Namen speichern; die ursprüngliche Vorlage bleibt wiederherstellbar. Geänderte Zuordnungen werden nicht weiter als unverändert geprüft dargestellt. Profilupdates überschreiben eigene Kopien oder Projekt-Snapshots nicht ungefragt. Keine Bibliothekserkennung oder automatische Kanalumstellung durch die Profilauswahl.

Das ist technische Instrumentenkonfiguration wie Kanal/Register, kein neuer kreativer XY-Regler. Ein Stilwechsel ändert sie nicht. MERKEN/CUSTOM speichert musikalische Artikulationsabsichten, keine installierte Library-/Keyswitchabhängigkeit. Unterschiedliche Instanzen teilen allenfalls explizit gespeicherte Profildateien, niemals ihren laufenden Artikulationszustand.

Spätere CC-Zuordnung erhält denselben Zeilenvertrag mit Controller/gewünschtem festen Wert oder bestätigtem Bereich. Gegen tatsächliche Dynamik-/Expression-Controller prüfen. Keine doppelte Wirkung des globalen CC-AUS-Resets und keine automatische Library-Erkennung versprechen.
