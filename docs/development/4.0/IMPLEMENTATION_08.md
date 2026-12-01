# Auftrag 08 – MERKEN und Custom Style Builder

Basis `d6d4e29`, `develop/stromscore-4.0`, Version **4.0 DEV**. Ausschließlich dieser Auftrag; keine Expression- oder Remote-Implementierung, kein Windows-/Installationspaket.

## Bedienung

1. Einen der acht Stile spielen oder intern vorhören. Sobald tatsächlich Noten ausgegeben wurden, **MERKEN** drücken. Die laufende Musik wird dadurch nicht verändert.
2. **CUSTOM-FELD** öffnet die separate Builderansicht. Unter **ZULETZT GEHÖRT** lassen sich auch vorherige gehörte Spielarten auswählen und merken. Die zwölf Einträge sind musikalische Materialfamilien, keine Parameter- oder MIDI-Timeline. Neue Kontextwerte derselben unmittelbar folgenden Familie aktualisieren deren Eintrag.
3. Unter **GEMERKTE SPIELARTEN** wählen und **HINZUFÜGEN**. Den Punkt frei im quadratischen Feld verschieben und rechts benennen. Verschieben oder Umbenennen verändert nicht seinen musikalischen Inhalt. **VERGESSEN** entfernt einen Eintrag aus der Merkliste; bereits platzierte Punkte behalten ihr Material.
4. **AUTOMATISCH VERTEILEN** verteilt neue Punkte geometrisch im Feld. Auf Wunsch bleiben bereits manuell verschobene Punkte erhalten. Mehrere persönliche Felder lassen sich erstellen, auswählen, benennen und entfernen. **SPEICHERN/LADEN** tauscht ein vollständiges aktives Feld als `.stromscore-field` aus.
5. In der normalen Stilauswahl **CUSTOM** wählen. Das unverändert quadratische208×208-Feld zeigt die tatsächlichen Punkte, Namen und Einflussgrenzen. UNRUHE, DICHTE, Tonart, Tempo und eigene Instrumenteneinstellungen bleiben nutzbar. Neue Custom-Instanzen besitzen ein leeres Feld; es wird keine ungefragte Musik hineingefüllt.

## Gespeicherte Musik und Weiterentwicklung

`CustomIdentity` verwendet das bestehende `Interpretation`-Modell und die tatsächlichen `RoleRealization`-Belege. Eine nie beigetragene geplante Quelle wird nicht als gehört festgeschrieben. Ein lediglich importierter oder vollständig stummgeschalteter Favorit erzeugt allein keinen neuen Höreintrag. Die Beschreibungen stammen aus realen Stil-, Harmonie- und Figurenbezeichnungen.

Gesichert werden Herkunft, aufgelöste harmonische Farben, relative Grund-/Basstöne und Dauern, nachgewiesene Begleit-/Sequenz-/Schichtquellen, gemeinsame Rhythmusgruppen und abgeschlossene tatsächliche Motivmaterialien. Deren Intervalle, PPQ-Rhythmus, Dauern, Artikulation und Aufnahme-Swing bleiben erhalten. Referenzen auf Szene-Cursor, lokale Motivindizes oder rohe Generatorabbilder werden nicht gespeichert. Unvollständige laufende Motiventwürfe werden nicht als bereits vollständig gehörtes Motiv ausgegeben.

Die Favoritenkennung unterscheidet den musikalischen Inhalt einschließlich seines ursprünglichen kompositorischen Kontextes. Die Zieladresse im Custom-Feld gehört ausdrücklich nicht dazu. Die ursprüngliche Färbung/Intensität führt innerhalb des Favoriten die Komposition; die neue XY-Adresse wählt den Favoriten. UNRUHE steuert seine zulässige Ausgestaltung, ohne seine ausdrücklich gesicherten harmonischen Farben umzuschreiben. DICHTE bleibt der vorhandene unabhängige Regler. Tonart/Benutzeroktaven, Tonumfänge, manuelle Spielweisen, Mute/Solo und Motivschalter bleiben aktuelle Benutzerentscheidungen.

Die vorhandenen Performer übernehmen die Wiedergabe. Der manuelle Drum-Editor und die externe Instrumentierung bleiben eigenständige Benutzerentscheidungen; sie werden nicht je Favorit überschrieben. Das Motivmaterial wird im bestehenden gemeinsamen Katalog veröffentlicht; die Stimmen erhalten unabhängige Verwendungszustände. Rhythmische Zellen, Sequenzen, motivische Wiederkehr/Variation und zulässige Schichtentwicklung bleiben lebendig. Das Wiederaufrufen beginnt eine musikalische Verwendung; es rekonstruiert keine frühere MIDI-Schleife oder sämtliche historische Stimmführungs-/Echophasen. Generierte Tupfer-Echos entwickeln sich weiterhin aus den vorhandenen musikalischen Beziehungen.

## Einflussbereiche und Übergänge

Ein Punkt besitzt seinen echten Voronoi-Einflussbereich. Die Zwischenräume sind lückenlos belegt, ohne Quellen verschiedener Favoriten zufällig zusammenzusetzen. Bei gleichen Entfernungen entscheidet die Feldreihenfolge; deckungsgleiche Punkte benötigen eine neue Adresse, um beide einzeln erreichbar zu sein. Die automatische Verteilung ist geometrisch, keine erfundene Künstler- oder musikwissenschaftliche Stimmungsordnung.

Ein Wechsel wartet auf tatsächlich begonnene vollständige Figuren/Motivfenster und einen nominalen Taktübergang. Lange Zyklen können daher länger warten; es gibt keine pauschale Sofortumschaltung. Bei einem Positionssprung werden veraltete Wartefenster verworfen und die angeforderte Identität am neuen Transportziel verwendet. Bereits abgeschlossene alte Figuren beginnen während dieser Übergangsphase nicht unbegrenzt neue Zellen. Identische gehaltene Grundlagen können bei passender Harmonik mit ihrer Akkordphase weiterlaufen. Bei anderen harmonischen Identitäten erfolgt eine geordnete Übergabe über die bestehende Notenverwaltung. Der vorhandene Dispatcher verarbeitet den Adoptionstermin auch innerhalb eines Hostblocks; keine zweite Kompositionsengine und kein neuer Schritt-Zeitgeber.

**HARMONIE HALTEN** hält im Custom-Feld die aktuell verwendete ganze Spielart. Dadurch werden keine fremden Motive oder Schichten unter eine beliebige gehaltene Harmonie gelegt. UNRUHE/DICHTE bleiben bedienbar. **ALTERNATIVE/ZURÜCK** arbeiten innerhalb kompatibler musikalischer Entscheidungen, schreiben jedoch niemals die Favoritenbibliothek um. Bei vollständig festgelegtem oder ungeeignetem Material kann keine Alternative verfügbar sein.

## Speicherung und Echtzeit

Das Projekt enthält die gesamte persönliche Bibliothek und die aktive Feldauswahl. Eine mit HARMONIE HALTEN gebundene Spielart wird zusätzlich als musikalischer Wert erhalten; eine inzwischen andere XY-Zeigerposition hebt diese Bindung beim Laden nicht auf. Ein exportiertes Feld enthält sämtliche benötigten Materialwerte. Fehlende/ungültige Referenzen und nicht unterstützte Versionen werden mit einer Meldung abgelehnt; ein leeres/ungültiges Custom-Feld wird nicht auf Neutral oder Katalogeintrag0 umgedeutet.

Ein außerhalb des Audiothreads veröffentlichtes unveränderliches Dokument wird unter atomarem Leserbesitz gelesen. Im Callback gibt es keine neuen Dateioperationen, dynamischen Speicheranforderungen, XML-Prüfungen oder blockierenden Synchronisationen. Die begrenzte Hörrückschau benutzt die vorhandene Wert-Mailbox. Die vorhandene MIDI-Ownership, Controllerfunktion und Transportlogik bleiben zuständig.

Details zum Format und zur maschinenlesbaren Live-Beschreibung: [auftrag08/FORMAT.md](auftrag08/FORMAT.md). Es gibt keine Netzwerkverbindung.

## Prüfung und Grenzen

**Abschluss:** sechs gezielte Prüfgruppen bestanden;64/64 normale MIDI-/CC-Verläufe bytegleich. Versetzen und Standardtempovergleiche exakt; gebrochene Samplegrenzen innerhalb der ausdrücklich ausgewiesenen bestehenden Ein-Sample-Grenze. Auch die Projektwiederherstellung einer gehaltenen Spielart bei anders positioniertem Zeiger und der rückwärtige Seek während eines wartenden Wechsels sind geprüft.

Die abschließend tatsächlich ausgeführten gezielten Prüfungen und Quellstände stehen in `auftrag08/QUALIFICATION.json`; Messdaten, GUI-Nachweise und ein aus realer Ausgabe erzeugtes Austauschfeld unter `auftrag08/validation/`.

Der Vergleich gegen Auftrag07 umfasst alle acht normalen Stile, statische und bewegte XYZ-Eingaben sowie100%/25% Dichte. Die normalen MIDI-/CC-Verläufe müssen vollständig bytegleich bleiben. Keine vollständige Linux-/Windows-/Sanitizer-Qualifikation wurde angefordert oder behauptet.

Bereits in `d6d4e29` besteht bei gebrochenen Samplegrenzen eine Rundung um maximal ein Sample: bei97BPM ergaben128 gegenüber1024 Samples im separaten unveränderten Neutral-Vergleich2640 gleich geordnete Ereignisse, davon vier um genau ein Sample versetzt. Diese musikalisch vernachlässigbare bestehende Grenze wird dokumentiert und außerhalb dieses Auftrags nicht global umgebaut. Die Custom-Prüfung verlangt gleiche Noten, Controller und Reihenfolge und höchstens diese eine Sampleabweichung; die Versetzungs-/Standardtempovergleiche sind exakt.

Große oder dicht belegte Felder benötigen verständliche eigene Punktnamen; automatische kollisionsfreie Beschriftung ist nicht Bestandteil dieses Schrittes. Ein musikalisch ungeeigneter oder aufgrund aktueller Instrumentengrenzen unspielbarer gebundener Bestandteil wird nicht durch beliebige fremde Musik ersetzt. Der Klang externer Patches und die musikalische Hörabnahme bleiben beim Anwender. Plattformqualifikation und Windows-Testbuild folgen erst an einem ausdrücklich beauftragten gemeinsamen Meilenstein.
