# Ergänzende GUI-Korrekturen – Musical Refinement I

9. Dezember 2026. Grundlage: abgeschlossene Runtime 58791c6, gesicherter Refinement-Abschluss e8cc412. Die musikalische Runtime einschließlich RISS-/Übergabekorrekturen und Blech-Ausdruck bleibt erhalten. Keine Änderung der unabhängigen 4.x-Linie und kein offizielles Release.

## Instrumentenfelder

Die vier nicht bedienbaren AUTO-Schriftzüge im rechten oberen Bereich sind entfernt. Der bisherige individuelle Schalter heißt **VERFÜGBAR** und verwendet denselben bestehenden Parameter. Die Farbgebung der Instrumententitel, **PALETTE AKTIV**, Mute/Solo, Instrumentengrenzen und die gesamte musikalische Freigabe bleiben unverändert. Der freie Platz kommt dem Instrumententitel zugute.

## Artikulationsprofile wählen

Im Dialog ARTIKULATIONEN ersetzt eine echte Pulldown-Auswahl das bisherige Namens-Textfeld. Die drei vollständigen Vorlagen **Abbey Road One Foundations Horns**, **Trumpets** und **Low Brass** verwenden ausschließlich die vom Anwender bestätigten Tasten:

| Funktion | Taste | MIDI intern |
| --- | --- | ---: |
| Long | C-2 | 0 |
| Staccatissimo | C♯-2 | 1 |
| Marcato | D-2 | 2 |
| Tenuto | D♯-2 | 3 |
| Swell kurz | E-2 | 4 |
| Swell mittel | F-2 | 5 |
| Swell lang | F♯-2 | 6 |

Die Vorlagen starten wie bisher mit **Automatik AUS**, 0 ms Vorlauf, 30 ms KS-Dauer und KS-Velocity 96. Unveränderte gehaltene Noten und die ausreichende Wirkung bei 0 ms Vorlauf bleiben Arbeitshypothesen; „Umschaltverhalten praktisch geprüft“ ist nicht automatisch gesetzt. Keine neue automatische Verwendung der Sample-Swells.

**Thematic Horns**, **Thematic Trumpets** und **Grand Brass** stehen ausdrücklich als **noch nicht konfiguriert** in der Liste und sind nicht als einsatzbereite Vorlage auswählbar. Es wurden keine Keyswitches übertragen oder erfunden. Eine selbst geprüfte Belegung lässt sich weiterhin unter eigenem Namen anlegen.

**Benutzerdefiniert** erhält die aktuellen Einstellungen. Änderungen an einer Vorlage betreffen den vollständigen Projekt-Snapshot; ein vom Original abweichender Zustand erscheint unter „Benutzerdefiniert – …“. Die eingebauten Originaldaten werden nicht geändert. **Vorlage zurücksetzen** stellt die bestätigte Foundations-Vorlage der betreffenden Instrumentengruppe wieder her.

## Eigene Profile

1. Vorlage wählen oder aktuelle Zuordnung bearbeiten beziehungsweise per MIDI lernen.
2. **Eigenes Profil speichern** anklicken und einen Namen eingeben.
3. Das Profil erscheint in der Rubrik **Eigene Instrumentenprofile**, auch in anderen Plugininstanzen. Beim Öffnen des Dialogs und beim Aufklappen der Liste wird der Ordner neu eingelesen.

Zentraler persönlicher Ordner unter Windows:

`%APPDATA%\Stromschlag Audio\STROMSCORE\Instrument Profiles`

Unter Linux: `$XDG_CONFIG_HOME/Stromschlag Audio/STROMSCORE/Instrument Profiles`, ersatzweise `~/.config/...`. Der tatsächlich verwendete Pfad steht auch im Tooltip der Profilauswahl. Der Ordner wird erst beim bewussten Speichern angelegt; keine Schreiboperation beim Wiedergabestart.

Gespeichert werden vollständige `.strominstrument`-Dateien im bestehenden Format: Name, alle sieben Zuordnungen einschließlich unzugewiesener Techniken, Automatik-/Halte-/Prüfstatus, Vorlauf, Pulsdauer und Velocity. Jede Speicherung legt eine neue eigene Kopie an; vorhandene Dateien und eingebauter Originalbestand werden nicht überschrieben. Doppelte Namen werden anhand des Dateinamens unterschieden. Verwaltung oder Weitergabe ist direkt in diesem Ordner möglich.

**Datei importieren** und **Datei exportieren** behalten den manuellen Dateiaustausch. Eine importierte externe Datei ist unmittelbar im Projekt wirksam; „Eigenes Profil speichern“ übernimmt sie zusätzlich in den zentralen Ordner. Dateien, die bereits dort liegen, werden automatisch angeboten. Nicht lesbare, zu große oder ungültige Zuordnungen werden nicht als gültige Profile angeboten und bei Import/Anwahl mit einem Fehler gemeldet.

## Projekte bleiben eigenständig

Die Projektzustandsstruktur ist unverändert. Sie enthält weiterhin die vollständigen Einstellungen und den Namen, keine Abhängigkeit von einem Pfad oder einer installierten Profildatei. Ein später umbenanntes, gelöschtes oder extern geändertes Profil verändert einen geladenen Projekt-Snapshot nicht. Bei einer ausdrücklichen Neuauswahl wird die Datei frisch geprüft. Änderungen in anderen Instrumentengruppen werden durch die aktuelle Dialogbearbeitung nicht überschrieben.

Dateioperationen und Listensuche erfolgen ausschließlich auf dem GUI-Thread. Die vorhandene atomare Artikulationsbank, technische Keyswitch-Identität, MIDI-Reihenfolge, Transport-, Timing-, Ownership- und Exportpfade bleiben unverändert. Nur eine bewusste Profil-/Zuordnungsänderung verändert wie bisher die Instrumentenkonfiguration.

## Prüfungen und Windows-Paket

GUI-Source: **21b7f82**. Sechs gezielte lokale Prozessor-Testgruppen bestanden: Artikulationen einschließlich neuer Profilbibliothek/GUI, Colours-GUI, 22 Colours-Live-/Export-Vergleiche, Zustand, Ownership und CC-Ausgabe. Zusätzlich enthält die Artikulationsprüfung acht Live-/Export-Paare, 64-Sample-Produktionsfahrt, MIDI-0-Lernen, alle drei Foundations-Vorlagen, gesperrte ungeprüfte Einträge, zentrale Speicherung/Neuentdeckung, doppelte Profilnamen, ungültige Dateien, unabhängige Instanzen und Wiederherstellung ohne Profildatei.

Tatsächliche Dialoge beider Themes wurden visuell geprüft: [Protokoll](validation/VISUAL_REVIEW.md), [Screenshots](screenshots/). [Runtime-/Datenintegrität](validation/UNCHANGED_RUNTIME.json): elf unmittelbar relevante Runtime-Dateien und der gesamte Datenbaum sind bytegleich zu 58791c6. Keine erneute allgemeine musikalische Grundlagenuntersuchung oder vollständiger Linux-/Sanitizer-Zyklus.

Der integrierte Windows-GUI-DEV-Lauf [48370129512](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48370129512) ist auf genau diesem Source-Commit erfolgreich abgeschlossen: **26/26 Funktionstestgruppen**, **9/9 echte LIVE-Gruppen**, **pluginval Strictness 8 SUCCESS**, sieben Tests des Paketprüfers sowie Windows-x64-/Versions-/ZIP-/CRC-Prüfung. Rohprotokolle und komplette CI-Prüfarbeitsdateien sind dauerhaft unter [validation/windows](validation/windows/) gesichert. Der historische Artefaktname „Stromscore-4.0-DEV-Targeted-Checks“ bezeichnet hier die tatsächlich geprüfte Version 5.0 DEV.

Der zuvor für die Namenskontrastkorrektur abgebrochene interne Lauf 48369689957 ist kein Endnachweis; kein Zwischenpaket wurde ausgeliefert. Die bisherigen 393 musikalischen Referenzverläufe und die umfassende Refinement-I-Abnahme bleiben unverändert gesichert. Eine erneute allgemeine Linux-/Sanitizer-Abnahme war für diesen eingegrenzten GUI-Nachtrag nicht erforderlich.

## Windows installieren

**[Geprüftes Windows-x64-VST3-DEV-ZIP herunterladen](windows/Stromscore-v5.0-DEV-21b7f82-Windows-VST3.zip)**

ZIP entpacken und den vollständigen Ordner `Stromscore.vst3` bei geschlossener DAW in das verwendete VST3-Verzeichnis kopieren, beispielsweise `C:\Program Files\Common Files\VST3\`. Studio One neu starten beziehungsweise Plugins neu einlesen. Nur die gewünschte Testkopie im Suchpfad verwenden. Version weiterhin **5.0 DEV**, Build **21b7f82**. Die ZIP-Datei ist unverändert aus dem geprüften CI-Lauf übernommen und dauerhaft im Repository gespeichert.

SHA-256:

`fb8f9df7451772fb873b0a12d127aa86d8a57b49a2810338e8bbe01f48c73dc7`

Für die praktische Kontrolle: Orchestral Colours öffnen, VERFÜGBAR und PALETTE AKTIV wie bisher verwenden. Bei einer Blechgruppe ARTIKULATIONEN öffnen, ein bestätigtes Foundations-Profil auswählen und die gewünschte Automatik bewusst aktivieren. Eine Zuordnung bearbeiten oder lernen, als eigenes Profil speichern und die Auswahl anschließend in einer anderen Instanz aufklappen. Projekt speichern und erneut laden; seine Zuordnung bleibt auch ohne externe Profildatei erhalten. Thematic/Grand Brass sind weiterhin keine einsatzbereiten Herstellerdefaults.

Keine musikalische Erweiterung, kein offizielles Release und kein Tag. Nach Auslieferung dieses integrierten Pakets keine weitere Entwicklungsphase begonnen.
