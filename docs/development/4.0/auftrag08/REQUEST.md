# STROMSCORE 4.0 – Auftrag 08
## MERKEN und Custom Style Builder

Ausgangsstand: `d6d4e29` auf `develop/stromscore-4.0`.

### 1. Ziel

Der Anwender soll beim normalen Spielen mit STROMSCORE besonders gelungene musikalische Spielarten festhalten und daraus persönliche XY-Stimmungsfelder zusammenstellen können.

Dies ist keine Sammlung gewöhnlicher Parameterpresets und keine Aufnahme starrer MIDI-Schleifen.

Gespeichert werden tatsächlich gehörte musikalische Identitäten, die weiterhin lebendig, musikalisch entwicklungsfähig und steuerbar bleiben.

### 2. MERKEN

In der normalen STROMSCORE-Oberfläche einen Button MERKEN integrieren.

Typischer Ablauf:

1. Der Anwender wählt einen beliebigen Stil.
2. Er fährt während der Wiedergabe durch das XYZ-Feld.
3. Eine musikalische Spielart gefällt ihm besonders gut.
4. Er drückt MERKEN.
5. Die Spielart steht anschließend im Custom Builder zur Verfügung.

Die Musik läuft dabei ungestört weiter.

Die Aufnahme muss sich auf tatsächlich realisierte musikalische Eigenschaften beziehen, nicht ausschließlich auf gerade geplantes oder noch nicht ausgeführtes Material.

Insbesondere berücksichtigen:

- Musikalische Herkunft und Stilidentität.
- Tatsächlich verwendete Harmonik und Akkordfarben.
- Bassfiguren, Rhythmik und Arpeggien.
- Charakteristische Rollenbeziehungen.
- Etablierte Motive und musikalische Figuren.
- Harmonische Bindungen und unabhängige Schichten.
- Zulässige natürliche Weiterentwicklung.

Die vorhandene Identitäts- und Realisierungsbeschreibung sowie das bestehende Interpretation-Modell weiterverwenden und gezielt vervollständigen.

### 3. Retrospektives Merken

Der Anwender benötigt einige Augenblicke, um zu erkennen, dass ihm eine musikalische Passage besonders gut gefällt.

Deshalb eine begrenzte Historie tatsächlich realisierter musikalischer Identitäten vorhalten.

Der Anwender soll auch eine unmittelbar zuvor gehörte Spielart auswählen können, wenn sich die Musik inzwischen weiterentwickelt hat.

Keine komplizierte Timeline und kein zusätzlicher MIDI-Editor.

Eine überschaubare Liste kürzlich gehörter Spielarten mit verständlichen Materialbezeichnungen genügt.

Keine erfundenen Beschreibungen musikalischer Inhalte.

Die aktuelle Spielart muss mit einem einzigen Klick gesichert werden können.

### 4. Custom Style Builder

Eine separate Bearbeitungsansicht innerhalb von STROMSCORE integrieren, vergleichbar mit dem vorhandenen Drum-Editor.

Die normale Oberfläche nicht mit sämtlichen Bearbeitungsfunktionen überladen.

Im Builder sollen folgende Funktionen verfügbar sein:

- Gemerkte Spielarten auswählen.
- Spielarten benennen.
- Eine Spielart an einer frei gewählten XY-Position ablegen.
- Vorhandene Punkte verschieben.
- Einzelne Spielarten entfernen.
- Das eigene Stimmungsfeld automatisch verteilen lassen.
- Unbelegte Zwischenbereiche musikalisch sinnvoll erschließen.
- Das gesamte Custom-Feld speichern und erneut laden.
- Mehrere unterschiedliche persönliche Custom-Felder verwalten.

Der Anwender soll beispielsweise seine bevorzugten Williams-, Goldsmith-, Herrmann-, Barry-, Morricone- und Dark-Synth-Spielarten in einem gemeinsamen Best-of-Feld zusammenstellen können.

Keine vorgegebenen Künstlerbereiche im persönlichen Feld.

### 5. Verhalten des Custom-Feldes

Die Position eines gespeicherten Favoriten innerhalb des Custom-Feldes ist dessen Bedienadresse.

Das Verschieben eines Favoriten darf nicht seine gespeicherte musikalische Identität verändern.

Beim Herumfahren müssen die persönlich ausgewählten Spielarten zuverlässig wiedererkennbar sein.

Zwischenräume durch geeignete Einflussbereiche und musikalisch sinnvolle Übergänge erschließen.

Nicht wahllos Harmonik, Motive oder Figuren unterschiedlicher Favoriten vermischen.

Manuell platzierte Punkte bei automatischer Verteilung auf Wunsch bewahren.

Keine zusätzlichen, nicht ausgewählten Spielarten ohne Zustimmung in das persönliche Best-of-Feld einfügen.

### 6. Musikalische Steuerbarkeit

Die gemerkten Spielarten bleiben lebendig.

Insbesondere:

- UNRUHE bleibt innerhalb der gespeicherten musikalischen Identität wirksam.
- DICHTE bleibt unabhängig einstellbar.
- Tonart und Tempo bleiben musikalisch nutzbar.
- Natürliche Entwicklung bleibt möglich.
- Harmonik, Figuren und charakteristische Eigenschaften bleiben wiedererkennbar.
- HARMONIE HALTEN funktioniert weiterhin nachvollziehbar.
- ALTERNATIVE und ZURÜCK dürfen die gespeicherten Favoriten nicht unbeabsichtigt überschreiben.

Keine zufällige Neuauswahl, durch die der ursprünglich gemerkte Charakter verloren geht.

### 7. Bedienoberfläche

CUSTOM als zusätzliche Auswahl unter den vorhandenen acht Stilen integrieren.

Bei aktivem Custom-Feld dessen tatsächliche Stimmungspunkte und individuell vergebenen Bezeichnungen anzeigen.

Das XY-Feld bleibt quadratisch.

In der normalen Bedienoberfläche nur die unmittelbar benötigten Funktionen anzeigen.

MERKEN und der Zugang zum Custom Builder müssen leicht verständlich sein.

Bestehendes visuelles Design und beide Themes erhalten.

Keine weiteren abstrakten Auswahlregler oder Expertenmodi.

### 8. Speicherung

Ein robustes, versioniertes Format für persönliche Custom-Felder und musikalische Favoriten entwickeln.

Custom-Felder unabhängig vom jeweiligen Studio-One-Projekt speichern und austauschen können.

Projektzustand muss das verwendete Custom-Feld zuverlässig wiederherstellen.

Keine temporären Quellzeiger, lokalen Motivindizes oder vollständigen Generator-Speicherabbilder als dauerhaftes Speicherformat verwenden.

Stabile Materialreferenzen und erforderlichenfalls tatsächlich aufgelöste musikalische Inhalte speichern.

Fehlende oder ungültige Referenzen nachvollziehbar behandeln, nicht unbemerkt durch beliebige andere Musik ersetzen.

### 9. Vorbereitung der Live-Steuerung

Das Custom-Feld wird später das zentrale musikalische Bedieninstrument von STROMSCHLAG LIVE.

Deshalb eine eindeutige maschinenlesbare Beschreibung ermöglichen:

- Name des Custom-Feldes.
- Positionen und Namen der Favoriten.
- Tatsächliche Einflussbereiche.
- Aktuelle musikalische Identität.
- XYZ-Position.
- DICHTE.
- Harmoniesperre.
- Rollenaktivität.

Noch keine Netzwerkverbindung oder Remote-Schnittstelle implementieren.

### 10. Musikalische und technische Anforderungen

Vorhandenes musikalisches Vokabular und alle acht regulären Stilprofile unverändert erhalten.

Vorhandene Engine, Übergangsmechanismen, Zeitbasis und Notenverwaltung weiterverwenden.

Keine zweite Kompositionsengine.

Keine Dateioperationen, dynamischen Speicherallokationen oder blockierenden Synchronisierungen im Audiothread.

Unabhängige Plugin-Instanzen, Transport und MIDI-Export berücksichtigen.

Gezielt nachweisen, dass tatsächlich gehörte Spielarten gespeichert, später wieder aufgerufen und an anderen XY-Positionen verwendet werden können, ohne ihre charakteristischen musikalischen Eigenschaften zu verlieren.

Natürliche Weiterentwicklung und exakte Wiederholung einer früheren MIDI-Ausgabe nicht miteinander verwechseln.

### 11. Entwicklungsrhythmus und Abschluss

Direkte Implementierung der tatsächlich nutzbaren Funktionen MERKEN und Custom Builder.

Keine vorgeschaltete allgemeine Architekturuntersuchung.

Gezielte lokale Funktions- und Regressionstests, sichere Zwischencommits und abschließender Push.

Keine vollständigen CI-, Windows- oder Sanitizer-Zyklen.

Kein separates Installationspaket und keine Veröffentlichung.

Kompakter Abschlussbericht mit den implementierten Funktionen, konkreten Bedienungsabläufen und verbleibenden Einschränkungen.

Version weiterhin 4.0 DEV.

Automatic Orchestral Expression und Remote-Anbindung bleiben nachfolgende Arbeitspakete.