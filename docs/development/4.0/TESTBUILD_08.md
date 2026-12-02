# STROMSCORE 4.0 DEV – gemeinsamer Hörtest nach Auftrag 08

Musikalischer Quellstand: **18e4438** auf `develop/stromscore-4.0`.
Die zusätzlichen Build-Commits betreffen ausschließlich Workflow, Prüfaufbauten
und diese Anleitung. `Source/` und `data/` bleiben vollständig unverändert.
Version bleibt **4.0 DEV**. Kein Release, kein Tag.

## Ergebnis dieses Builds

[Windows-DEV-Testpaket herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46813097652/artifacts/15572177025)
(GitHub-Anmeldung erforderlich; Artefaktaufbewahrung 30 Tage).

Build `093cb2f`: musikalischer Quellstand weiterhin exakt `18e4438`.
Windows-x64-Build, pluginval Strictness 8, sieben Paketprüfer-Tests und die
Paketvalidierung bestanden; Download und Prüfsumme nachkontrolliert.
**23/24 gezielte Funktionstests bestanden.** Der vollständige
`ProcessorBassTransitions`-Live-/Export-Vergleich mit Swing bleibt fehlgeschlagen;
Details unten. Der CI-Lauf bleibt deshalb rot. Dies ist ein DEV-Hörtestpaket,
keine vollständig bestandene Funktionsabnahme.

[Maschinenlesbarer Ergebnisnachweis](TESTBUILD_08_RESULT.json),
[vollständiger gezielter Windows-Testbericht](testbuild08/windows-results.xml),
[pluginval-Protokoll](testbuild08/pluginval-stdout.txt).

## Installation in Studio One

1. Projekt sichern und Studio One schließen. Vorhandenes STROMSCORE-Plugin sichern.
2. GitHub-Artefakt herunterladen und entpacken. Darin das eigentliche
   `Stromscore-v4.0-DEV-…-Windows-VST3.zip` entpacken.
3. Den vollständigen Ordner **Stromscore.vst3** nach
   `C:\Program Files\Common Files\VST3\` kopieren. Eine vorhandene Testversion
   ersetzen; keine zweite Kopie desselben Plugins unter anderem Namen installieren.
4. Studio One starten, Plugins gegebenenfalls neu suchen lassen und STROMSCORE
   laden. Die Oberfläche muss **4.0 DEV** anzeigen. Dies ist eine Entwicklungsversion;
   für den Hörtest eine Projektkopie oder ein neues Projekt verwenden.
5. Externe Instrumente wie bisher auf die konfigurierten Kanäle routen.
   Standard: LF 1, KF 2, LB 3, KB 4, AR 5, TU 6, ST 7, GS 8, HM 9.
   Tonumfang, Oktaven, Artikulationen und feste/tonale Stich-Ausgabe müssen zum
   jeweiligen externen Instrument passen. STROMSCORE schreibt keine Instrumentierung vor.

## Empfohlener Ablauf

Mit 4/4, etwa 100–120 BPM, unbegrenzter Wiedergabe ohne Fahrt und Aufbau beginnen.
Zuerst DICHTE 100 %, automatische Spielweisen und einen bekannten Stil wählen.
Pro Einstellung mindestens 32–64 Takte hören; für langfristige Entwicklung eher
128 Takte. Anschließend andere Stile, bewegtes XYZ und optional die Hauptmelodie
vergleichen. Kein bestimmter Stil oder XYZ-Punkt ist eine Abnahmevorgabe.

- **Automatische Entwicklung:** Auch bei unverändertem XYZ kann sich die Musik
  aus dem tatsächlich gehörten Material weiterentwickeln. Langsame Fahrten durchs
  Feld sollen neue Bereiche organisch erschließen. ABWECHSLUNG und die nummerierte
  Expertenvariation sind aus der Bedienung entfernt.
- **ALTERNATIVE / ZURÜCK:** Eine andere geeignete musikalische Ausgestaltung
  anfordern beziehungsweise zur vorherigen zurückkehren. Die Übernahme wartet
  auf einen musikalisch geeigneten Zeitpunkt; lange Figuren können mehrere Takte
  benötigen. SPIELART zeigt den aktuellen Status. Nicht jedes Material bietet eine
  weitere geeignete Alternative.
- **HARMONIE HALTEN:** Die aktuelle Harmonik festhalten und XYZ/UNRUHE weiter
  erkunden. Erneutes Betätigen gibt die Entwicklung wieder frei. Im CUSTOM-Stil
  wird die gesamte gewählte Spielart gebunden, damit fremde Figuren nicht unter
  beliebige gehaltene Harmonien geraten.
- **DICHTE:** 100 %, 60 %, 25 % und 0 % vergleichen, insbesondere bei hoher
  Intensität und Unruhe. Der Regler schafft Freiräume durch vollständige musikalische
  Einheiten; er senkt weder XYZ-Intensität noch Velocity oder CC-Lautstärke.
  0 % ist sparsame Begleitung, kein Mute. Begonnene Figuren dürfen ausklingen.
  Explizite manuelle Spielweisen und Solo können die Dichtewirkung begrenzen.
- **MERKEN:** Während eine interessante Spielart tatsächlich erklingt, MERKEN
  drücken. Die laufende Wiedergabe bleibt erhalten. Unter CUSTOM-FELD lassen sich
  über ZULETZT GEHÖRT auch die letzten zwölf gehörten Materialfamilien auswählen
  und nachträglich merken. Geplant, aber nie gehörtes Material zählt nicht als gehört.
- **Custom Style Builder:** CUSTOM-FELD öffnen, gemerkte Spielart auswählen,
  HINZUFÜGEN drücken, Punkt verschieben und verständlich benennen. Mehrere Punkte
  aus unterschiedlichen Stilen hinzufügen. AUTOMATISCH VERTEILEN ist optional;
  manuell platzierte Punkte können dabei geschützt werden. In der normalen
  Stilauswahl CUSTOM wählen und das persönliche Feld spielen. Die Punktposition
  adressiert die gespeicherte Musik, verändert aber nicht ihren ursprünglichen
  musikalischen Kontext. Das Feld ist anfangs leer.
- **Sichern:** Bibliothek und aktive Feldauswahl werden im Plugin-Projektzustand
  gespeichert. SPEICHERN/LADEN im Builder tauscht das aktive Feld als
  `.stromscore-field` aus. VERGESSEN entfernt eine Merkliste-Spielart, lässt aber
  bereits platzierte Kopien im Feld bestehen. Abschließend Projekt speichern,
  schließen und erneut laden; auch Dichte und eine gehaltene Spielart prüfen.

Die neun MIDI-Ziele, Mute/Solo, Motivschalter und Instrumentengrenzen bleiben
maßgeblich. Eine unspielbare gespeicherte Figur wird nicht durch beliebige fremde
Musik ersetzt. Ein erneuter Aufruf ist keine MIDI-Schleife: Wiederkehr, Variation
und zulässige Entwicklung bleiben aktiv. Wechsel können wegen vollständiger
Figuren länger warten. Die bekannte fehlende musikalische Vorgeschichte bei kaltem
Seek und Rundungen von höchstens einem Sample an gebrochenen Samplegrenzen bestehen.

## Technischer Prüfumfang dieses Pakets

Windows-x64-VST3 mit DEV-Kennzeichnung, 24 gezielte CTest-Funktionsprüfungen für
Materialzustand, Entwicklung, Alternativen, Harmoniebindung, Dichte, Custom und
Plugin-Zustand/Notenbesitz; außerdem pluginval Strictness 8, Paketprüfer-Tests,
Windows-AMD64-/Versions-/ZIP-Prüfung und SHA-256. Die endgültigen Ergebnisse stehen
im zugehörigen GitHub-Actions-Lauf und dessen Prüfartefakten. Dies ist keine erneute
vollständige Linux-/Sanitizer-Abnahme und noch keine musikalische Anwenderabnahme.

### Korrigierte Prüfaufbauten beim ersten Windows-Lauf

Lauf `46810169803`: Plugin gebaut, 22/24 Funktionstests bestanden. Die beiden
fehlgeschlagenen Prüfaufbauten wurden ohne Änderung an `Source/` oder `data/`
korrigiert:

- `Development_lifecycle` setzte voraus, dass jede automatisch ausgewählte
  Wendung anschließend auch als explizit gebundene Interpretation zulässig sei.
  Am bisherigen Prüfpunkt besitzt die gewählte ID 1012 das Verhältnis
  0,270766 / 0,602601 = 0,449 gegenüber der besten XYZ-Passung; die bestehende
  Haltezulassung verlangt 0,5. Der Test prüft jetzt über 32 Seeds sowohl das
  tatsächliche Beibehalten geeigneter als auch das Verwerfen ungeeigneter Werte.
- `ProcessorBassTransitions` exportierte vor der ersten Host-Abfrage mit dem
  initialen Prozessortempo 120 BPM und verglich danach mit 100 BPM Live-Tempo.
  Ein gestoppter Hostblock übermittelt jetzt zuerst das gewünschte Tempo.
  Der vollständige Noten-/Controllervergleich und die Notenbilanz bleiben bestehen.

Diese Änderungen betreffen ausschließlich Tests. Sie korrigieren kein
musikalisches Verhalten des angeforderten Entwicklungsstands.

### Offener Live-/Export-Befund bei Swing

Nach Angleichung des Hosttempos bleibt im bestehenden vollständigen
`ProcessorBassTransitions`-Vergleich eine Abweichung: Dark Synth, C, 100 BPM,
40 Takte, Fahrt von Y=18 % nach 90 %, Swing 60 %, 512 Samples Live gegenüber
480 Samples Export. Lokal 1598 statt 1596 Ereignisse; der erste Unterschied ist
auf Kanal 6 (Tupfer) bei Tick 134976. Dieser Gesamtvergleich bleibt ausdrücklich
fehlgeschlagen. Daraus wird keine bestandene allgemeine Live-/Export-Abnahme
abgeleitet. Die Ursache wird in diesem Buildauftrag nicht musikalisch korrigiert.

Der DEV-Workflow darf bei einem solchen Regressionsergebnis ein mit pluginval und
Paketprüfung geprüftes Hörtestartefakt sichern, bleibt aber abschließend **rot**.
Die vollständigen CTest-Ergebnisse werden separat mitgeliefert. Ein vorhandenes
Artefakt ist daher keine Behauptung, dass sämtliche Funktionstests bestanden seien.

### Nachtrag: gezielte Korrektur in Auftrag 09

Der oben dokumentierte Befund ist im nachfolgenden Entwicklungsstand
`3d5cf2b` behoben und lokal mit dem unverändert strengen vollständigen
Prozessorvergleich geprüft. Ursache und Messwerte: [IMPLEMENTATION_09.md](IMPLEMENTATION_09.md).
Das hier beschriebene Windows-Artefakt und dessen damaliger roter CI-Status bleiben
unverändert. Für Auftrag09 wurde kein neuer Windows-/Installationsbuild erstellt.
