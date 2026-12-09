# Aufgabenübernahmen und Übergänge

## Ein Gedanke, drei Möglichkeiten

Für jeden bestehenden harmonischen Gedanken fällt **eine** begrenzte Arrangemententscheidung: Ergänzen, zeitweilig Übernehmen oder Schweigen.
Es gibt keinen zweiten Materialwurf je Farbe, keine zweite Harmonieauswahl und keinen eigenen Zeitgeber. Neue Farben sind standardmäßig aus;
bei ausgeschalteter Palette ist die MIDI-/CC-Ausgabe identisch mit 600748d.

| Objekt | ersetzt für diesen Gedanken | bleibt unabhängig |
|---|---|---|
| OC-P01 Einzelne Klaviertöne | AR (Figur 121084) für diesen Gedanken – keine AR-Kopie daneben | LF (z. B. R01 Prärie-Atem), LB, falls das Bündel ihn enthält, HM/GS |
| OC-P02 LH/RH-Wiege | AR (121094 bzw. 111144), KB (121093), LB für diesen Gedanken | LF, TU, HM/GS |
| OC-P03 Synkopierte warme Akkorde | KF (121101), LB (121102) | LF darf leise weiterklingen, wenn sie nicht denselben vollständigen Akkord verdoppelt; im Standard ruht LF, HM/GS |
| OC-P04 Mäandernder Klavierteppich | AR (121114), LB nur in der Übernahmeform | LF, LB (Standard), HM/GS |
| OC-P05 Klavier gegen den Takt (5/8-Zyklus) | AR (121224) | LF, LB, HM/GS |
| OC-P06 Kurze melodische Antwort | – | alle bestehenden Rollen |
| OC-P07 Tiefe Einzeltöne unter hoher Fläche | TU (die Quelle sieht TU als Klavier vor) | LF hoch, LB |
| OC-P08 Dramatischer Akkordakzent | – | alle bestehenden Rollen |
| OC-B01 Warmer Hornchoral (voll) | LF für diesen Gedanken | LB (R37), HM/GS |
| OC-B01 Warmer Hornchoral (ergaenzung) | – | LF/KF bleibt Akkordträger, LB, HM/GS |
| OC-B02 Lyrischer Hornruf (voll) | zurückgestellte ST-Spur AM-R34 (wird nicht in den festen ST-Trigger gequetscht) | KF/LB (z. B. AM-R28), HM/GS |
| OC-B03 Punktierte Trompetengeste (voll) | KF (101261) für diesen Gedanken | LB-Streicher (Low Brass verstärkt nur 1 und 3 im Einklang), HM/GS |
| OC-B04 Rhythmischer Teilakkord (voll) | KB (Kurzer Bass aus AM-R29) | KF (AM-R29 vollständig), HM/GS |
| OC-B05 Tiefer Bläserblock (voll) | KF, LB für diesen Gedanken (Low Brass trägt Bass und Akkord) | ST, HM/GS |
| OC-B06 Bedrohlicher geschichteter Klang (voll) | LF (untere Komponente), LB (Bass C2), TU (obere Komponente vereinzelt) | HM/GS |
| OC-B07 Hymnische Kulmination (voll) | KF (121381), KB, LF ruht in der Kulmination (sonst doppelter vollständiger Akkord) | HM/GS |
| OC-B08 Ruhiger archaischer Satz (voll) | LF (Choral), LB | HM (Lead JG-M-017, dann Ausdünnung) |

Manuell gewählte Spielweisen, Solo und Mute behalten Vorrang: eine automatische Übernahme ersetzt kein ausdrücklich gewähltes Bass-/Pad-/AR-Verhalten.
Ist z. B. LB manuell erzwungen, spielt P02 nur die RH und P04 keine LH.

## Übergänge (für alle Module, einzelne Abweichungen in 02)

- **hinein:** Eintritt am nächsten Phasenpunkt der laufenden Quellperiode (Phase läuft ab Szenenursprung weiter, keine Rücksetzung auf die Takteins). Bei einem neuen harmonischen Gedanken am Wechselraster; kein Einblenden über mehrere Takte.
- **heraus:** Ab dem eingestellten Wechselraster keine neuen Anschläge; bereits klingende Töne enden mit ihrer notierten Dauer (bzw. an der Harmoniegrenze, falls ihr Ton im Folgeakkord fehlt). Kein Abschneiden, keine Abschlussfloskel.
- **richtungsumkehr:** Kein eigener Vorgang: Umkehr der XY-Bewegung wird wie jeder andere Feldwechsel behandelt; das Modul bleibt bis zum Wechselraster derselbe Gedanke.
- **positionssprung:** Deutlicher Sprung wirkt am eingestellten Wechselraster: Modul wird verlassen (Regel „heraus“) oder in der neuen Harmonie mit laufender Phase fortgesetzt, wenn das Zielbündel es enthält. Keine obligatorische mehrtaktige Zwischenkette.
- **statisches_xyz:** Vollständige Zellen wiederholen sich bis zur vorhandenen Phrasenfälligkeit an einem abgeschlossenen Umlauf (Qualitätsrevision 600748d); kein neuer Materialwurf je Umlauf, keine Mindestverweildauer.
- **morphing:** Das Modul ist harmonierelativ: bei Musical Morphing folgt es der gemeinsamen Harmoniezeitachse ohne eigene Akkordwahl; Zellidentität und Phase bleiben erhalten.
- **unruhe:** UNRUHE ist unabhängig: keine Pflichtschwelle für Ein-/Ausschalten. Vorbereitete Zwillingszellen werden nur dort verwendet, wo sie als Quelle existieren; beide Hände wechseln gemeinsam.

## Klavier: gemeinsamer Ausgang

- **Tastenbesitz:** Gleiche Taste in beiden Händen zur selben Zeit = ein Anschlag (Unisono, längere Dauer gilt). Ein späterer Anschlag auf eine noch
  gehaltene Taste ist ein Neuanschlag: die ältere Note endet am selben Tick (Note-off vor Note-on), der neue Anschlag übernimmt die restliche Haltedauer.
  So geht kein Basston verloren und es entstehen keine überlappenden gleichen Tasten.
- **Griffweite:** Liegt der RH-Griff über einer Dezime (16 Halbtöne), wandert der tiefste neu angeschlagene RH-Ton in die LH, wenn deren Griff dadurch
  ≤ 16 bleibt. Tonhöhen und Zeiten ändern sich nicht. Verbleibende Fälle stehen als Hinweis im Konsistenzbericht.
- **LH und Bass:** Übernimmt die LH den Bass (P02, P03, P04-Übernahmeform), ruhen LB/KB für diesen Gedanken. Sonst hat das Modul keine LH oder die LH
  ergänzt nur (P07, P08).
- **RH und Hauptmelodie:** keine zweite Dauermelodie; P06 nur im Antwortfenster, P08 nur am Gedankenbeginn.
- **Pedal:** ausschließlich über Notendauern; CC64 ist nicht erforderlich.

## Blech

- **Harmoniegrenzen:** Ein Ton klingt über einen Akkordwechsel nur weiter, wenn er im Folgeakkord liegt (physischer Gemeinsamton); sonst endet er an der Grenze.
- **Bindung:** nur wo der Satz es vorsieht (B01, B03-Hörner, B08-Periodenwechsel).
- **Atem:** jede Bläserstimme atmet spätestens nach vier Takten (Lücke ≥ 240 Ticks); B06 atmet versetzt, damit die untere Komponente nie ganz verschwindet.
- **Feste Artikulation P1:** Trompeten spielen nur kurze Werte (≤ 480 Ticks). Haltewerte übernehmen die Hörner (B03, B07).
- **Grand-Brass-ähnliche Träger** sind Trägereigenschaft, keine neue Rolle: bei eingebauter Tuba-Unteroktave entfällt Low Brass für dieselbe Funktion.

## Transport und Bedienung (zu erhaltende Verträge)

STOP/PLAY setzt den geplanten Gedanken fort; Seek/Loop rekonstruiert Zelle und Phase aus dem Szenenursprung (AM-R22: Periode 2400 läuft weiter).
HARMONIE HALTEN hält die Harmonie, Module dürfen weiterspielen, ohne neue Töne einzuführen. DICHTE entscheidet über ganze Module/Sätze, nie über Einzelnoten
einer Fanfare. MERKEN/ALTERNATIVE/ZURÜCK erfassen Modul-/Zell-/Formwahl als musikalische Identität; reine Kanal-/Patchänderung ist keine neue Komposition.
