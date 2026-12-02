# STROMSCORE 4.0 DEV – gemeinsamer Hörtest nach Auftrag 08

Musikalischer Quellstand: **18e4438** auf `develop/stromscore-4.0`.
Der zusätzliche Build-Commit verändert ausschließlich Workflow und diese Anleitung.
Version bleibt **4.0 DEV**. Kein Release, kein Tag.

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
