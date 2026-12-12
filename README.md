# STROMSCORE – Audio Drama Underscore Inspirator

**Version 4.2.** Elf Stilprofile und CUSTOM mit dem bewährten Basisorchester, Musical Morphing, erweitertem MIDI-Export, Performance-Mitschnitt und **STROMSCORE RADIO**. [Release-Hinweise und Installation](docs/releases/4.2.md) · [Prüfung und Grenzen](docs/PRUEFUNG-4.2.md).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/logo-dunkel.png">
  <img src="docs/logo-hell.png" alt="Stromschlag Audio" height="64">
</picture>

VST3-Instrument für Hörspiel-Produktion. STROMSCORE ist als Inspiration gedacht: Es liefert einen Ausgangspunkt, den du auf deinen
eigenen Instrumenten weiter bearbeitest und veredelst. Es erzeugt Musik zur Untermalung mit fünf bisherigen Ebenen und einer optionalen Melodiespur und gibt sie als **MIDI** aus:
Fläche, Bass, Arp, Akzent und Gegenstimme sowie eine zuschaltbare Melodie, auf neun frei zuordenbaren MIDI-Ausgabegruppen. Fläche und Bass trennen lange und kurze
Töne, damit Orchester-Libraries für jede Spielweise das passende Patch bekommen. Die Stimmung steuerst du über ein **Stimmungsfeld** mit drei Achsen: Färbung (dunkel bis hell),
Intensität (ruhig bis aufgewühlt) und Unruhe (sauber bis kratzig). Alle drei lassen sich automatisieren oder mit einem Fader-Controller
live fahren. So folgt die Musik der Szene, vom Lauern über die Panik bis zur Erlösung.

Es läuft im Takt des Projekts, auch in 3/4, 6/8 und ungeraden Takten. Bewegst du die Stimmung, reagiert die Musik schon am nächsten
Schlag. Mit dem Start der Wiedergabe beginnt eine **Szene**: Sie setzt mit einer Ebene ein, etwa einem leisen Flächenakkord, einem
Bass-Schlag oder einem Puls, baut sich über einige Takte auf und endet auf Wunsch hart, ausklingend oder offen. Eine **Fahrt** führt die
Musik selbst von einer Stimmung zur nächsten und bereitet das Ziel vor. Gleicher Szenenstart, Wurf, Einstellungen und Steuerungsverlauf ergeben dieselben Noten. Eine fertige Fassung lässt sich als MIDI festhalten. Wer feste Harmonien braucht, gibt eine **eigene Akkordfolge** vor.

**Es verwendet keine KI.** STROMSCORE arbeitet mit festen Regeln, nicht mit trainierten Modellen und nicht mit fremdem Material. Die
Grundlage ist der Stil, den ich über Jahre für meine Hörspiele entwickelt habe, geprägt von großen Filmkomponisten und der Musik
klassischer Hörspiele. Daraus ist ein Vorrat an Wendungen entstanden: Akkordfolgen, Figuren und Rhythmen, je nach Stimmung gezogen.
Melodien bekannter Stücke werden nicht nachgebaut. Das Ziel: Szenen so zu untermalen, wie ich es selbst tun würde, und das einfacher
zu machen.

**Stand:** Version 4.2 auf Basis des praktisch abgenommenen Produktstands 38851cb. Die musikalische Engine bleibt gegenüber dem abgenommenen 4.1-Stand erhalten; RADIO bedient vorhandene Parameter. Bekannte Echtzeitgrenzen sind im Prüfbericht dokumentiert.

**⬇ Download (Windows · VST3):** https://github.com/StromschlagProductions/Stromscore-vst/releases/latest

*STROMSCORE soll das eigene Komponieren nicht ersetzen. Es macht Spaß und ist lehrreich, Flächen, Bässe und Figuren selbst zu
schreiben und zu hören, wie Harmonie, Rhythmus und Dichte zusammenwirken. Ich bin dankbar, dass ich diesen Weg selbst gegangen
bin, auch wenn er manchmal umständlich war. STROMSCORE soll nur die technische Umsetzung im Alltag einfacher machen.*

– Lars Eickstädt, Stromschlag Audio

## MIDI und RADIO

MIDI-Export für 1–4096 Takte wird im Hintergrund vorbereitet und per Drag-and-drop übernommen. **REC** zeichnet die tatsächliche endgültige MIDI-/CC-Ausgabe auf; fertige Takes lassen sich exportieren oder ohne Neuberechnung über die MIDI-Ausgänge abspielen. Die Aufnahme verändert weder Oktaven noch Instrumenteneinstellungen.

**RADIO** erkundet das vorhandene Instrument selbstständig über XYZ und optional über automatische Stilwechsel. Geschwindigkeit, Verweildauer, maximale Intensität, maximale UNRUHE und Stilwechselhäufigkeit sind getrennt einstellbar. Manuelles Eingreifen übernimmt sofort. Die Einstellungen werden im Projekt gespeichert, RADIO startet nach dem Laden nicht automatisch. [RADIO-Anleitung](docs/development/4.2/radio/BEDIENUNG.md).

## Oberfläche

| Dunkel (Standard) | Hell |
|---|---|
| ![Dunkle Oberfläche](docs/oberflaeche-dunkel.png) | ![Helle Oberfläche](docs/oberflaeche-hell.png) |

Die Bilder zeigen eine laufende Szene in Takt 6: Einstieg mit Bass-Schlag, Aufbau über 8 Takte und eine Fahrt von A nach B. Der kleine
Punkt im Stimmungsfeld zeigt, wo die Musik gerade ist; dort zappelt die Unruhe.

Über **Bearbeiten** legst du die eigene Akkordfolge fest:

![Eigene Akkordfolge](docs/oberflaeche-akkordfolge.png)

Über **Umfang** unten in jedem Ebenen-Kasten begrenzt du die Ebene auf den spielbaren Bereich deines Instruments:

![Tonumfang](docs/oberflaeche-tonumfang.png)

Beim Stich wählst du im selben Fenster, ob er fest auf einer Taste spielt oder dem Akkord folgt:

![Stich](docs/oberflaeche-stich.png)

Der Umschalter oben rechts wechselt den Look, die Wahl wird mit dem Projekt gespeichert. Der **?**-Knopf öffnet die Hilfe, über
jedem Regler erscheint beim Darüberfahren ein kurzer Hinweis. Die Oberfläche lässt sich am rechten unteren Fensterrand stufenlos
von 50 % bis 300 % vergrößern oder verkleinern.

## Einrichten in Studio One

1. Eine Instrumentenspur mit **Stromscore** anlegen.
2. Für jede Ebene, die du hören willst, eine eigene Instrumentenspur mit deinem Instrument anlegen.
3. Bei jeder dieser Spuren als Eingang Stromscore wählen und den MIDI-Kanal einstellen. Vorgabe: Fläche lang 1, Fläche kurz 2,
   Bass lang 3, Bass kurz 4, Arp 5, Akzent Tupfer 6, Akzent Stich 7, Gegenstimme 8. Die Kanäle lassen sich in jedem Ebenen-Kasten ändern.
4. Spuren auf Monitor schalten, Wiedergabe starten.

Zum Weiterarbeiten nimmst du die Ausgabe auf diesen Spuren als MIDI auf. Ohne eigene Instrumente hilft **VORHÖREN**: ein einfacher
Testklang direkt aus dem Plugin, auch ohne die Wiedergabe zu starten.

## Das Stimmungsfeld

| Achse | Bedienung | Was sie macht |
|---|---|---|
| Färbung | Punkt waagerecht ziehen · CC 11 | Links dunkel (Bedrohung, Trauer, Lauern), rechts hell (Wärme, Staunen, Triumph). Bestimmt, welche Wendungen gezogen werden, und die Lage der Stimmen. |
| Intensität | Punkt senkrecht ziehen · CC 1 | Unten ruhig und dünn, oben aufgewühlt und dicht. Ebenen setzen ein, Bass und Arp werden schneller, die Fläche voller. |
| Unruhe | Mausrad über dem Feld · CC 74 | Reibung, Halbtöne, Dissonanz, verschobene Betonungen. Bei wenig Intensität einzelne fremde Töne, bei viel Intensität kratzt der ganze Satz. Ab 80 % kommt der Riss dazu. Sichtbar als Ring um den Punkt, ab mittlerer Unruhe mit einem zweiten, vibrierenden Ring. |

Unten in der Mitte liegt **Ruhe**, der neutrale Ausgangspunkt. Ganz unten (Intensität unter etwa 10 %) bleibt der Akkord stehen, auch bei Unruhe; erst nach oben läuft die Akkordfolge weiter; die Ecken heißen Angst, Triumph, Lauern und Wärme. Färbung,
Intensität und Unruhe stehen rechts in der Akkord-Anzeige laufend in Prozent. Die drei Balken dort lassen sich auch mit der Maus ziehen,
der Punkt im Feld folgt; so lässt sich besonders die Unruhe genau einstellen. Eine Wendung dauert acht Takte; die Anzeige rechts oben zeigt den klingenden
Akkord, die Wendung und ihre Akkorde.

**Der Riss:** Ab 80 % Unruhe kommen kurze, harte Stöße aus zwei Tönen im Halbtonabstand hoch über dem Satz dazu, wie die kreischenden
Streicher in Bernard Herrmanns *Psycho*. Sie gehen auf den Kanal der kurzen Fläche, wo am besten Staccato- oder Spiccato-Streicher liegen.
Bei 80 % kommt der Riss selten und leiser, bis 100 % immer häufiger, lauter und doppelt, ganz oben mit einem dritten Reibungston. Er hängt
nur an der Unruhe, so kann auch eine leise Szene einmal wehtun. Im Feld wird der zappelnde Unruhe-Ring dann rot und noch wilder, im Balken
ist der Teil ab 80 % rot.

**Wechsel:** Bewegst du den Punkt deutlich, setzt die neue Wendung am nächsten Wechselpunkt mit ihrem ersten Akkord ein: am nächsten
Schlag (Vorgabe), am nächsten Takt, alle 2 oder alle 4 Takte. Gehaltene Töne der alten Stimmung enden genau dort, der Arp läuft im Takt
weiter. Kleine Bewegungen lösen keinen Wechsel aus, solange die laufende Wendung noch passt.

**Neutraler Score-Grundvorrat:** 48 Wendungen, von Lauern, Trauer, Unruhigem Schlaf und Grusel über Verfolgung, Sog, Achse, Ermittlung, Geheimnis,
Wurmloch, Fremde Orte, Synth-Nächte und Funk bis zu Schneelinien, Gleiten, Offenen Quinten, Sehnsucht, Romantik, Terrassen,
Erhabenem, Heiterkeit, Western, Abenteuer, Erhebung, Fanfare und Triumph. Welche Wendungen an der aktuellen Stelle in Frage kommen,
zeigt die Akkord-Anzeige unter „Hier“. Fährst du mit der Maus über das Feld, erscheinen klein die Wendungen, die dort am nächsten
liegen; rechts oben in der Akkord-Anzeige stehen der nächste Akkord und eine Leiste bis zum Wechsel.

**Genre:** Zwei Knöpfe neben STIMMUNG wählen das Vokabular. **Score** enthält die Wendungen für Filmmusik. **80er Pop-Rock**
enthält 39 eigene Wendungen mit Powerchord-Riffs, Hi-NRG- und Galopp-Bass, SID-Arpeggios, gehackten Flächen, dunklen Synth-Nächten und
Hymnen, dazu Disco-Funk und Fernsehmusik um 1980: Septakkorde über Oktav-Bass, Quintfall-Sequenzen in Moll wie bei einem Teufelsgeiger,
sehnsüchtige Balladen und eine italienische Serenade. Die neun neuen Studien ergänzen Wang Chungs Album-Pop (auch Dance Hall Days, Everybody Have Fun Tonight, Hypnotize Me und Let’s Go als stilistische Bezüge), Billy Idol/Steve Stevens, Frankie Goes to Hollywood/Trevor Horn sowie Men at Work/Colin Hay. Sie bringen eigene Zweitakt-Hooks mit Pausen und unterschiedlichen Konturen mit. Alle anderen Funktionen bleiben gleich, auch die
eigene Folge, die dann den Pop-Rock-Stil leiht.

**Controller:** Stromscore hört auf seinem MIDI-Eingang auf CC 11, CC 1 und CC 74, passend zu einem Fader-Controller für
Orchester-Instrumente. Der Stromscore-Spur den Controller als Eingang geben und die Fader-Bewegungen als MIDI-Part aufnehmen. Über den
CC-Knopf lässt sich die Zuordnung ändern oder abschalten.

## Wendungsinfo und volle Akkordfarben

**Wendungsinfo** neben der Akkordanzeige erklärt die Wendungen und ihre Akkordfolgen: die tatsächliche Akkordfolge in deiner Tonart, bevorzugte Muster, Instrumentierung und stilistische Bezüge. Im Fenster kannst du den ganzen Vorrat durchsehen. Die Zuordnungen sind eigene Deutungen des gelieferten Katalogs, keine Transkriptionen oder behaupteten Original-Akkordfolgen der genannten Künstler. Der aktuelle Vorrat steht in der Wendungsinfo im Plugin. Die [Wendungsübersicht](docs/WENDUNGEN.md) dokumentiert den ursprünglichen Grundvorrat; die zusätzlichen Stilprofile sind im [3.0-Abschnitt](#stil-30) beschrieben.

![Wendungsinfo](docs/oberflaeche-wendungsinfo.png)

**Auch leise bleiben die Akkordfarben erhalten:** geringe Intensität entfernt keine Septimen oder Nonen mehr. Das gilt auch für den schüchternen Flächeneinstieg und ausdrücklich **bei ausgeschalteter CC-Ausgabe**: Die Farbnoten sind normale MIDI-Noten. Die Intensität steuert Dichte, Spielweise und Anschlagstärke. Ihre Hörbarkeit hängt außerdem vom Patch, dessen Tonumfang, Anschlagsempfindlichkeit und der Abmischung ab. Ein sehr enger Tonumfang kann mehrere Akkordtöne auf dieselbe Note falten. Explizite Mollsept-/Nonenqualitäten werden durch Unruhe nicht in andere Septakkorde umgeschrieben.

Terz-Treppe nutzt jetzt die Dur-Akkorde der Katalogidee, Septakkord-Paare tatsächliche Mollseptakkorde und Offene Quinten terzlose Quintklänge. Vorhandene Projekte können dadurch in diesen Wendungen anders klingen.

## CC-Bereiche je Instrument/Kanal

Oben im Menü **MIDI / CC → Ausgang: CC-Bereiche …** öffnest du den gemeinsamen Dialog. Jeder Kanal nennt seine zugeordneten Ausgänge, etwa Fläche lang, Fläche kurz oder Akzent Stich. Wähle dort den Kanal und setze getrennt **Dynamik von–bis** und **Ausdruck von–bis**. Die Werte werden mit dem Projekt gespeichert und lassen sich automatisieren. Alle Ausgänge auf demselben MIDI-Kanal teilen den Bereich.

![CC-Bereiche](docs/oberflaeche-ccbereich.png)

Beispiel: Dynamik **100–127** hält die ganze aktive Dynamikkurve in diesem Bereich; Ausdruck **60–127** regelt den Lautstärkeverlauf separat. Neue Bereiche starten bei 60–127. Gleiche Grenzen erzeugen einen festen Wert; vertauschte Grenzen werden nach Größe geordnet. Die Ausgabe ist weiterhin standardmäßig ausgeschaltet. Der Schalter **CC-Ausgabe für alle Kanäle** im Dialog oder im oberen CC-Menü aktiviert sämtliche Ausgänge; dort stehen auch die Controller-Nummern.

CC1 ist laut MIDI-Standard Modulation und wird von vielen, aber nicht allen Orchesterbibliotheken für Dynamik verwendet. CC11 ist Ausdruck. Die Zuordnung muss zum geladenen Patch passen. Bei gleicher Controller-Nummer hat Ausdruck Vorrang; Kanalmodus-Controller 120–127 werden nicht als Dynamik/Ausdruck gesendet.

**Weiche gehaltene Töne benötigen Ausdruck:** Ein-/Ausblendungen laufen über dessen Hüllkurve bis 0, bewusst auch unterhalb des aktiven Arbeitsbereichs. Der eingestellte Dynamikbereich bleibt hoch. Ohne CC-Ausgabe bekommen die Noten eine moderate Anschlagabsenkung; ein bereits gehaltener Ton kann allein über Velocity nicht nachträglich anschwellen. Die vollständigen Akkordnoten werden trotzdem gespielt.

Teilen sich mehrere Ebenen einen Kanal, richtet sich dessen Intensität/Hüllkurve nach dem stärksten noch aktiven Anteil. Eine ausblendende Ebene regelt dadurch keine gleichzeitig weiterlaufende Ebene herunter. Für unabhängige Lautstärkebögen getrennte Kanäle verwenden.

MIDI-Eingangscontroller wirken an ihrer tatsächlichen Sampleposition. Die Anzeige und Host-Parameter werden vom GUI-Timer nachgeführt, damit der Audiopfad dafür keine Host-Benachrichtigungen ausführen muss.

## Szene und Fahrt

Die Leiste unter der oberen Karte steuert den Verlauf einer Szene. Die Szene beginnt mit dem Start der Wiedergabe. Ein Sprung nach vorn
oder ein Loop, der nicht vor den Start zurückspringt, setzt sie fort; Stopp und neuer Start beginnen eine neue. Die herausgezogene
MIDI-Datei beginnt immer mit einer Szene.

| Regler | Was er macht |
|---|---|
| AUFBAU · ganze Takte | Zuerst spielt nur die Ebene des Einstiegs, die anderen folgen nacheinander auf Taktgrenzen, bis nach der eingestellten Zahl von Takten alles da ist. Dabei wird die Musik von dünn zu dicht. Aus: alle Ebenen setzen gleich ein. |
| EINSTIEG | Fläche, schüchtern (ein leiser, vollständig gefärbter Akkord), Bass-Schlag, Puls (kurze Viertel auf dem Grundton, wie ein Ticken), Arpeggio, Akzent (ein Stich oder Tupfer in der Stille), Gegenstimme oder alles zugleich. Danach folgen die verwandten Ebenen, beim Bass zum Beispiel Arpeggio, Fläche, Akzent und Gegenstimme. **Auto** würfelt den Einstieg passend zu Genre und Stimmung, nur aus Ebenen, die gerade spielen können. |
| NEU WÜRFELN | Ein anderer Einstieg bei Auto und ein anderes Motiv der Gegenstimme für den nächsten Szenenstart. Während einer laufenden Szene wird der neue Wurf vorgemerkt. Derselbe Wurf ergibt immer dasselbe und wird mit dem Projekt gespeichert. |
| HÄRTE | Wie die Ebenen einsetzen: unter 50 % weich eingeblendet (ganz links über zwei Takte), über 50 % mit kräftigem ersten Anschlag. Gilt auch, wenn eine Ebene mit steigender Intensität dazukommt. |
| LÄNGE | Unbegrenzt (0) oder 1 bis 4096 ganze Takte ab Szenenbeginn. |
| SZENE BEENDEN | Automatisierbarer Endauslöser, auch bei unbegrenzter Länge. Wirkt am nächsten Sechzehntelraster; ausklingend startet eine zweitäktige Schlussphase. Zurücksetzen allein startet nicht neu. Vor neuem Wiedergabestart ausschalten. |
| ENDE | **Hart:** alle Ebenen bis zum Schluss, im letzten Takt zieht sich der Bass zurück und ein Stich kündigt an, dann ein kurzer, kräftiger Schlag und Stille. **Ausklingend:** die Ebenen gehen nacheinander, was zuletzt kam, zuerst; die Ebene des Einstiegs klingt bis zum Ende. **Offen:** zum Schluss noch dichter, dann Abbruch ohne Schlussschlag. |
| FAHRT | Die Musik wandert selbst vom Punkt im Feld (A) zu einem Ziel (B), das als Ring im Stimmungsfeld erscheint und sich dort ziehen lässt. Mit der **rechten Maustaste** setzt du das Ziel vorab, ohne dass die Fahrt startet; ein Linksklick ins Feld springt wie bisher sofort mit A dorthin. **Start** ab einem frei eingebbaren ganzen Takt (1–4096), **Dauer** 1 bis 4096 ganze Takte, **Kurve** gleichmäßig, erst langsam, in vier Stufen oder hin und zurück. Führt die Fahrt nach oben, zieht sich im Takt vor dem Ziel der Bass zurück, ein Stich kündigt an, und am Ziel setzen Fläche und Bass kräftig neu ein. Kommt die Fahrt bei B an, wird B zum neuen A und die Fahrt schaltet sich aus; schaltest du sie unterwegs aus, wird die Stelle, an der die Musik gerade ist, zu A. Eine während der Wiedergabe eingeschaltete Fahrt startet mit dem nächsten Takt vom Punkt aus; **Start** gilt nur, wenn die Wiedergabe mit eingeschalteter Fahrt beginnt. |

**Bedienung ab 2.0:** Linke Maustaste setzt/zieht immer **A**, rechte Maustaste immer **B**, unabhängig davon, welcher Punkt näher liegt. Links übernimmt sofort manuell und beendet eine laufende Fahrt; ebenso die Färbungs-/Intensitätsbalken. Das Mausrad verändert nur Unruhe. Ziel B bleibt auch ohne Fahrt, nach Schließen der Oberfläche und im gespeicherten Projekt sichtbar. Fallen A und B zusammen, steht dort **A/B**. **Rechts-Doppelklick irgendwo ins Feld** blendet B bei ausgeschalteter Fahrt aus; das vorherige Ziel bleibt gespeichert. Ein einzelner Rechtsklick setzt B wieder an die angeklickte Stelle. Fahrt einschalten zeigt das gespeicherte Ziel wieder an. Auch die ausgeblendete Sichtbarkeit wird im Projekt gespeichert.

Während der Hinfahrt kannst du B rechts versetzen: Die Fahrt bleibt am aktuellen Punkt und verteilt den restlichen Weg auf die verbleibende Zeit. Sehr späte große Änderungen können daher schneller verlaufen. Bei **hin und zurück** bleibt während der Rückfahrt das ursprüngliche A das Ziel; ein neu gesetztes B wird für die nächste Fahrt gespeichert. Nach einem DAW-Sprung wird die Kurve mit den aktuellen Parametern an der Zielposition rekonstruiert; die vorherigen manuellen Zieländerungen sind keine aufgezeichnete Automation. Für reproduzierbare Änderungen über mehrere Exporte die Zielparameter in der DAW automatisieren. Der MIDI-Export beginnt wie bisher eine neue Szene mit den aktuellen Einstellungen.

Die Statuszeile unterscheidet Ziel bereit, Fahrt wartet, laufende Fahrt/Rückfahrt, Ankunft und manuelle Übernahme. Bei „hin und zurück“ wird am Ende wieder A übernommen.

Rechts in der Leiste steht während der Wiedergabe der Stand: Takt, Einstieg, Aufbau, Fahrt und die Takte bis zum Ende.

**Trägheit:** Wackelt der Punkt an der Schwelle einer Ebene, geht sie nicht ständig an und aus. Ebenen schalten nur auf Taktanfängen,
gehen erst einige Prozent unter ihrer Schwelle wieder aus und bleiben mindestens zwei Takte. Mute und Solo wirken sofort.

## Weitere Regler

| Regler | Was er macht |
|---|---|
| TONART | Grundton der Tonart. |
| TAKT | Vom Projekt übernehmen oder fest: 4/4, 3/4, 6/8, 5/4, 7/8, 5/8, 12/8. Ungerade Takte bekommen eigene Betonungsgruppen (z. B. 3+3+2+2 im 5/4). |
| SPIELART / ALTERNATIVE / ZURÜCK | Die Engine entwickelt passendes Material automatisch aus Stimmung, Stil und gehörtem Verlauf. ALTERNATIVE sucht eine passende andere Ausgestaltung; ZURÜCK ruft eine weiterhin zulässige vorherige Idee auf. SPIELART zeigt den Status. |
| DICHTE | Umfang der musikalischen Ausgestaltung: 100 % entspricht der vollständigen Spielart, 0 % einer sparsamen Begleitung. Ganze Figuren und passende Freiräume statt geringerer Intensität oder Lautstärke. Manuelle Spielweisen und Solo haben Vorrang. |
| SWING | Verschiebt die Zwischen-Achtel nach hinten, bis zum Triolen-Gefühl. |
| WECHSEL | Wann eine neue Wendung einsetzt: nächster Schlag, nächster Takt, alle 2 oder alle 4 Takte. |
| EIGENE FOLGE | Spielt deine Akkorde statt der Wendungen. Über **Bearbeiten** bis zu acht Akkorde mit Grundton, Art (Dur, Moll, maj7, m7, 7, sus4, sus2, add9, m6, m(maj7), m7b5, dim7, +, m(maj9), Quarten, m9, 7b9, offene Quinte) und Länge in Takten. Vorgabe: F – C – B – G mit je 2 Takten. Die Akkorde bleiben fest; die Färbung leiht den Stil der Wendung am Punkt im Feld (Figuren, Bass-Muster, Rhythmus der Fläche), Intensität und Unruhe wirken wie sonst. Die Lage der Fläche entsteht aus dem musikalischen Kontext. |
| HARMONIE HALTEN | Hält die tatsächlich gewählte Akkordfolge mit ihren Farben fest. Die Folge läuft weiter; XYZ verändert Rollen, Rhythmik und Ausdruck. Ein Tonartwechsel transponiert Katalogfolgen; eigene Akkordgrundtöne bleiben wie bisher absolut. Stilwechsel oder Bearbeitung einer eigenen Folge bindet deren neues Material. Beim Lösen setzt die reguläre Harmonieentwicklung an ihren musikalischen Grenzen wieder ein. |
| VORHÖREN | Einfacher Testklang im Plugin. Spielt auch bei stehender DAW mit eigener Uhr im Projekttempo, dann nur als Testklang ohne MIDI an die Spuren. |
| MIDI | Auf die DAW ziehen: eine neue Szene ab Takt 1 mit 8, 16 oder 32 Takten als MIDI-Datei, eine Spur je eingestelltem MIDI-Kanal, mit allen aktuellen Einstellungen. Klick wechselt die Länge. Mit Solo ziehst du einzelne Ebenen heraus. |
| Dynamik per CC | Im Menü des CC-Knopfs unter „Ausgabe an die Spuren“: jeder benutzte Kanal bekommt CC 1 (Dynamik) und CC 11 (Ausdruck) für Orchester-Libraries, mit atmenden Bögen nach der Intensität. Nummern änderbar, abschaltbar. Getrennt von den Controllern am Eingang. |

Harmonische Durchgänge entstehen in 4.0 DEV automatisch nur in geeigneten funktionalen Zusammenhängen. Geschützte Farbakkorde, Slash-Bass-Vorgaben und festgehaltene Harmonien erhalten keine zusätzlichen Durchgangsakkorde. VARIATION, ABWECHSLUNG und DURCHGÄNGE sind keine Bedienparameter mehr.

### MIDI-Export

Der Export beginnt eine neue Szene ab Takt 1 mit den aktuellen Einstellungen. Er zeichnet weder vergangene Fahrten noch zukünftige DAW-Automation nach. Für eine vollständige Automationsfassung die MIDI-Ausgänge in der DAW aufnehmen. Am harten Szenenende enthält die Datei jetzt den Schlussakkord mit positiver Notenlänge; dafür kommt eine Viertelnote Reserve hinzu, falls das Szenenende in der gewählten Länge liegt. Exportdateien erhalten eindeutige temporäre Namen.

## Die fünf Ebenen

Oben in jedem Kasten stehen der Name, **Mute** und **Solo** in der Reihenfolge von Studio One und die Lampe, die bei jedem Ton leuchtet
(bei Fläche, Bass und Akzent eine je Kanal). Die Beschreibung jeder Ebene steht im Tooltip über ihrem Kasten. Fläche und Bass spielen
immer, die anderen Ebenen setzen mit der Intensität ein; mit **Aufbau** kommen alle am Anfang einer Szene nacheinander dazu. Der Regler **Intensität** in jedem Kasten verschiebt die Intensität nur für
diese Ebene: weniger macht sie dünner (beim Bass bis zu langen Tönen), mehr macht sie dichter (beim Bass bis zu durchgehenden Achteln),
und sie setzt dann auch bei ruhiger Stimmung ein. Ab wann eine Ebene gerade einsetzt, steht im Regler hinter dem Wert: die Intensität im Stimmungsfeld, unter der sie schweigt (beim Akzent zwei Werte, erst Tupfer, dann Stich, etwa „ab 25 / 50 %“). Die Ebenen sind
für tongebende Instrumente gedacht; nur der Stich kann auf Wunsch fest auf einer Taste ein perkussives Sample spielen. Bei Fläche, Bass und Arp bestimmt ein Schalter, ob die Ebene
**den Akkorden folgt** oder **auf dem Grundakkord bleibt**, etwa für einen durchlaufenden Arp über wechselnden Flächen oder einen Bass auf
dem Grundton. Auf Auto folgt das Muster der Wendung. Jede Ebene hat außerdem ihre eigene **Oktavlage** (zwei Oktaven tiefer bis zwei
Oktaven höher).

**MIDI-Kanäle:** Jede Ebene hat ein Auswahlfeld für ihren Kanal (1 bis 16). Mehrere Ebenen dürfen sich einen Kanal teilen: Steht überall
Kanal 1, spielt alles auf einem einzigen Instrument, etwa einem Klavier. Treffen dabei zwei Ebenen denselben Ton, schneidet keine die
andere ab. Fläche und Bass haben je zwei Kanäle, **Lang** und **Kurz**: gehaltene Akkorde, gehaltener Bass, Halbe und Orgelpunkt gehen auf
„Lang“, Schläge, Puls, Staccato, Gated, Achtel, Funk und alle anderen kurzen Muster auf „Kurz“. So spielt ein Sustain-Patch die langen
Töne und ein Staccato- oder Spiccato-Patch die kurzen. Mit demselben Kanal bei beiden spielt alles auf einem Instrument.

**Akzent:** Er wirft nur ab und zu etwas ein und bleibt nie stehen. Der **Tupfer** spielt einzelne kurze, hohe Töne auf Zwischenzeiten,
für Celesta, Glocken, Harfe oder Pizzicato. Der **Stich** ist ein einzelner kurzer Schlag an Akkordwechseln, am Ende der Phrase
und als Antwort kurz nach einem Tupfer; er kündigt auch das harte Ende und das Ziel einer Fahrt an und setzt den Schlussschlag. Bei wenig
Intensität spielt nur der Tupfer, ab 50 % kommt der Stich dazu, bei viel Intensität schlagen am Phrasenende beide zugleich. Beide haben
eigenen Kanal und lassen sich auch gemeinsam auf ein Instrument legen. Bei Unruhe kommt ein fremder, reibender Ton in der Mitte des
Akkords dazu.

Der Stich spielt immer nur einen Ton und kennt zwei Arten. **Fest** (Vorgabe): immer dieselbe Taste, unabhängig von Akkord, Oktave und
Tonumfang, für ein perkussives Sample wie Pauke oder große Trommel, das in der Library auf genau einer Taste liegt. Die Taste wählst du aus
der Liste oder lernst sie mit einem Tastendruck an, **Hören** schlägt sie einmal an. **Akkord**: der Grundton des aktuellen Akkords in
tiefer Mittellage, für Klavier, Synth-Stab oder Pizzicato-Bass, mit eigenem Tonumfang. Im Knopf steht, was gilt, etwa „Fest: C1“.

**Gegenstimme:** die einzige lange Linie, in mittlerer Lage zwischen Tupfer und Stich. Mit **Legato** überlappen die Töne um eine Sechzehntelnote,
damit Legato-Patches gebunden spielen; ohne setzen sie kurz vor dem nächsten Ton ab. Mit **Motiv** merkt sich der Score-Modus eine tatsächlich gespielte kurze Figur. Nach einer vollständigen Zwischenphrase ohne Gegenstimme kehrt sie aus dem Speicher zurück. Danach wechseln Pause und Wiederkehr. Rhythmus und Intervallziele bleiben erhalten; die Töne passen sich Harmonie und Umfang an. Bei jeder zweiten Wiederkehr wird die längste Note gezielt verkürzt; Einsatzzeiten und Tonfolge bleiben erhalten. Die andere Wiederkehr bleibt unverändert. Ein Szenenneustart leert das Gedächtnis. Im Pop-Rock bleibt die Hook-Linie erhalten.

**Frage–Antwort (Score):** Mit Motiv, Arp-Figur **Zelle**, ausgeschaltetem Aufbau, beiden aktiven Ebenen und einer mindestens viertaktigen 4/4-Phrase stellt die Gegenstimme ihre Figur in den ersten zwei Takten vor. Der Arp pausiert und antwortet in den folgenden zwei Takten mit den ersten bis zu drei gespeicherten Tönen. Dabei pausiert die Gegenstimme. Außerhalb dieses Kontexts bleibt das bisherige Verhalten erhalten.

**Tonumfang:** Orchesterinstrumente spielen nur einen bestimmten Bereich, ein Synth spielt alles. Über **Umfang** neben der Oktave
(beim Akzent je eine eigene Zeile für Tupfer und Stich) begrenzt du jede Ebene auf den tiefsten und höchsten Ton deines Instruments. Vorlagen
gibt es für übliche Instrumente von Violine bis Klavier; genauer geht es mit **Anlernen**: die tiefste und die höchste spielbare Taste
deines Patches auf dem Keyboard drücken. Mit **Keyboard durchleiten** gehen deine Tasten, solange das Fenster offen ist, auf den Kanal
der Ebene: So hörst du dein eigenes Instrument und findest den Bereich oder die Taste eines Samples direkt am Patch. Beim Schließen hört das
Durchleiten auf, gehaltene Töne enden; sonst reicht Stromscore eingehende Noten nie weiter. Dabei fällt kein Ton weg. Akkorde rücken als Ganzes in den Bereich, einzelne Töne außerhalb
wandern um Oktaven nach innen, Arpeggios kehren an den Grenzen um und die Gegenstimme sucht ihre Linie im Bereich. Die Oktavlage wirkt
zuerst, der Tonumfang ist die feste Grenze. Auch die herausgezogene MIDI-Datei hält sich daran. Das mittlere C heißt wie in Studio One C3.

| Ebene | Kanal (Vorgabe) | Muster | Auto setzt ein |
|---|---|---|---|
| Fläche | 1 lang · 2 kurz | Gehalten, Schläge (kurze Akkorde auf der Zwischenzeit), Puls, Staccato, Gated (gehackte Achtel); weit gesetzt wie im Orchester | immer |
| Bass | 3 lang · 4 kurz | Gehalten, Halbe, Viertel, Achtel, Puls (Sechzehntel auf einem Ton), Funk, Pendel, Walking, Wechselbass, Herzschlag, Arpeggio, Orgelpunkt, Hi-NRG (Grundton und Oberoktave), Galopp | immer |
| Arp | 5 | Aufwärts, Abwärts, Kreisend, Zelle, Riff, Glitzern, Sprünge, Kaskade, Oktatonisch, Quarten, SID (Dreiklang in Sechzehnteln) · Tempo Viertel, Achtel, Sechzehntel | ab 25 % Intensität |
| Akzent | 6 Tupfer · 7 Stich | Tupfer: einzelne kurze hohe Töne; Stich: ein einzelner Schlag an den Nahtstellen der Musik, fest auf einer Taste oder auf dem Grundton; bei Unruhe ein fremder, reibender Ton | Tupfer ab 25 %, Stich ab 50 % Intensität, oder bei Unruhe |
| Gegenstimme | 8 | Die einzige lange Linie, schrittweise von Akkord zu Akkord, bewegter mit mehr Intensität, bei Unruhe mit Vorhalten, Legato und Motiv schaltbar; im Pop-Rock eine durchgehende Hook-Linie | ab 15 % Intensität |

## Installation (Windows)

ZIP entpacken, DAW schließen und den vollständigen Ordner `Stromscore.vst3` nach `C:\Program Files\Common Files\VST3` kopieren.
Danach in der DAW die Plugins neu einlesen.

## Versionen

- **3.0** – Abgeschlossene, musikalisch abgenommene Produktionsversion mit gemeinsamem Kompositionskern, sieben Stilprofilen, optionaler Melodie und Drum-Sequencer. Die Auswahl heißt **Stil**. [Release-Hinweise](docs/releases/3.0.md) · [Prüfung und Grenzen](docs/PRUEFUNG-3.0.md).

- **2.1** – Wegpunkte, Kurvenbahnen, freie Takte, Endschalter und Wurf für nächsten Start. [Release-Hinweise](docs/releases/2.1.md).

- **1.9** – Vollständige Akkordfarben auch leise und ohne CC, CC-Bereiche je Kanal, echte Legato-Überlappung, neun neue Pop-Rock-Wendungen und Wendungsinfo, MIDI-/Export-/Bedienungsfehler behoben. [Release-Hinweise](docs/releases/1.9.md) · [Prüfung und Grenzen](docs/PRUEFUNG-1.9.md).

- **1.8** – Ziel B per Rechtsklick im Stimmungsfeld vorab setzen, ohne dass die Fahrt startet; ein Linksklick springt weiter sofort mit A.
- **1.7** – Fahrt: Bei der Ankunft wird B zum neuen A und die Fahrt schaltet sich aus; unterwegs ausgeschaltet bleibt die Musik, wo sie gerade ist; eine neu eingeschaltete Fahrt startet mit dem nächsten Takt vom Punkt aus. Akkord- und Tonnamen international mit ♯ und ♭ (B statt H, B♭ statt B).
- **1.6** – Ruhezone: Ganz unten im Feld (Intensität unter etwa 10 %) bleibt der Akkord stehen, auch bei Unruhe; erst nach oben läuft die Akkordfolge weiter.
- **1.5** – Stimmungsfeld wieder schlicht (einfarbig, ohne Spur und Lichter); ab 80 % Unruhe wird der zappelnde Ring im Feld und der Balken in der Akkord-Anzeige rot; Stich-Fenster schaltet zwischen Fest und Akkord jetzt richtig um; Kasten „Akzente“.
- **1.4** – Stich als einzelner Schlag, fest auf einer Taste (für perkussive Samples) oder auf dem Grundton des Akkords; Riss ab 80 % Unruhe mit harten Halbton-Stößen hoch über dem Satz; Keyboard durchleiten und Hören beim Einstellen von Tonumfang und Stich; ziehbare Balken für Färbung, Intensität und Unruhe; Stimmungsfeld mit Farbzonen, Spur, Lichtern der Ebenen und vibrierendem Außenring, die Unruhe wandert bei einer Fahrt mit; größere Tooltips.
- **1.3** – Szene ab Wiedergabebeginn: Einstieg mit einer Ebene (sieben Arten oder gewürfelt), gestaffelter Aufbau über 4, 8 oder 16 Takte, Härte des Einsatzes, Szenenlänge mit hartem, ausklingendem oder offenem Ende; Fahrt von A nach B mit Vorbereitung des Ziels; Motiv der Gegenstimme; Trägheit gegen Flackern an den Schwellen.
- **1.2** – Akzent-Kasten mit eigener Zeile für den Tonumfang von Tupfer und Stich; Tupfer und Stich zeigen ihren Einsatz getrennt („ab 25 / 50 %“).
- **1.1** – MIDI-Kanal je Ebene frei wählbar, Fläche und Bass mit getrennten Kanälen für lange und kurze Töne, Farbe wird zum Akzent mit Tupfer und Stich, Gegenstimme als einzige lange Linie mit Legato-Schalter, getrennte Lagen für Akzent und Gegenstimme, aufgeräumte Ebenen-Kästen mit Mute und Solo wie in Studio One, größere Tooltip-Schrift, breiteres Fenster.
- **1.0** – Tonumfang je Ebene für Orchesterinstrumente, mit Vorlagen und Anlernen per Keyboard, ohne dass ein Ton wegfällt. Sieben neue Pop-Rock-Wendungen im Stil der Fernsehmusik um 1980 (27 insgesamt).
- **0.9** – Beschreibung der Gegenstimme gekürzt, damit sie unter Windows vollständig in den Kasten passt.
- **0.8** – Genre-Schalter Score / 80er Pop-Rock mit 20 eigenen Wendungen und neuen Mustern (Hi-NRG, Galopp, SID, Gated, Hook-Linie), Dynamik per CC für Orchester-Libraries, Legato der Gegenstimme, MIDI zum Herausziehen, nächster Akkord mit Leiste, Feld-Karte beim Überfahren.
- **0.7** – Ebene 5 wird zur Gegenstimme, eigene Folge leiht den Stil der Wendung am Punkt im Feld, VARIATION wählt bei eigener Folge die Lage der Fläche, Durchgangsakkorde zuschaltbar, Anzeige, ab wann jede Ebene einsetzt.
- **0.6** – 13 neue Wendungen (48 insgesamt), neue Figuren (Kaskade, Oktatonisch, Quarten) und Bass Orgelpunkt, Akkorde mit eigenem Basston, weiter Satz der Fläche, Solo und Mute je Ebene, Intensität je Ebene, ABWECHSLUNG und Anzeige der passenden Wendungen.
- **0.5** – Wechsel schon am nächsten Schlag (wahlweise Takt, 2 oder 4 Takte) mit sauberem Übergang, eigene Akkordfolge mit bis zu acht Akkorden, Oktavlage je Ebene, Fläche und Bass eine Oktave höher, 13 neue Wendungen (35 insgesamt), neue Muster (Staccato, Walking, Wechselbass, Herzschlag, Arpeggio, Sprünge), Oktaven-Bass entfernt, Vorhören auch ohne Wiedergabe, Stimmungsfeld mit „Ruhe“ als Ausgangspunkt, kompaktere Oberfläche.
- **0.4** – Stimmungsfeld mit Färbung, Intensität und Unruhe (ersetzt VERLAUF und MODUS), Steuerung per CC 11 / 1 / 74, Vorrat an 22 Wendungen aus Filmmusik und klassischer Hörspielmusik, Muster für Fläche, Bass und Arp, Taktarten inklusive ungerader Takte, Swing, Akkord- und Wendungsanzeige.
- **0.3** – Ebenen einzeln ein- und ausschaltbar (Aus / Auto / An), Fläche, Bass und Arp wahlweise den Akkorden folgend oder auf dem Grundakkord bleibend. Hängende Töne nach Stopp behoben. Neuer Untertitel „Underscore Inspirator“.
- **0.2** – Hinweis zur Herkunft der Musik (keine KI, feste Regeln, Grundlage ist mein eigener Stil) in Hilfe und README.
- **0.1** – erster Test: Noten-Generator mit fünf MIDI-Kanälen.

Alle Release-Hinweise: `docs/releases/`.

## Aufbau

- `Source/ScoreEngine.h`: Noten-Generator mit dem Vorrat an Wendungen, reines C++ ohne JUCE. Die Ausgabe hängt nur vom Start der Szene, der Projektposition und den Einstellungen ab.
- `Source/PluginProcessor.*`: Plugin-Hülle, MIDI-Ausgabe, Parameter, Controller-Eingang.
- `Source/PluginEditor.*`: Oberfläche mit Stimmungsfeld und Hilfe.
- `Tests/`: Tests für Engine und Plugin. `tools/screenshot.cpp`: erzeugt die Oberflächenbilder aus der echten Oberfläche.

## Qualität und Prüfung

Bei jeder Änderung baut GitHub das Plugin unter Windows, führt die Regressionstests aus und prüft es mit pluginval (Strictness 8).
Die Noten-Engine läuft zusätzlich unter Linux mit Speicher- und Fehlerprüfern. Die Tests prüfen unter anderem, dass über das ganze
Stimmungsfeld, alle Taktarten und alle Muster keine Note hängen bleibt oder doppelt angeschlagen wird und dass das Ergebnis nicht von
der Puffergröße abhängt, außerdem jeden Einstieg mit der Reihenfolge des Aufbaus, die drei Enden, die Fahrt mit allen Kurven, das Motiv,
die Trägheit, den Stich in beiden Arten, den Riss sowie Durchleiten und Hören. Siehe `docs/CI.md`.

## Hinweis

Stromscore wird ohne Gewähr bereitgestellt. Es ist ein Werkzeug für meine eigene Hörspielproduktion unter Windows mit Studio One. Das
MIDI-Routing hängt vom Host ab; andere Hosts sind nicht getestet. Bei Problemen hilft ein Issue mit kurzer Beschreibung.

## Bedienung ab 2.1

- Bis zu vier zusätzliche Wegpunkte zwischen A und B. Alt-Klick auf die Bahn fügt einen Punkt ein, Alt-Ziehen verschiebt ihn. Alt-Rechtsklick auf einen Wegpunkt öffnet „Wegpunkt entfernen“.
- Bei gedrücktem Alt erscheinen nahe der Bahn seitlich erreichbare Kurvengriffe. Ziehen biegt die Verbindung. Neue Punkte erhalten die vorhandene Kurvenform beim Einfügen.
- Routenbearbeitung bei ausgeschalteter Fahrt; die gewohnte A/B-Bedienung und das Ausblenden von B bleiben erhalten. Die Dauer verteilt sich automatisch nach der Bogenlänge der Route. Keine eigene Ankunftszeit pro Wegpunkt in dieser Version.
- Aufbau, Szenenlänge, Fahrtstart und Fahrtdauer direkt als ganze Takte eingeben (bis 4096). Vorgaben bleiben als schnelle Auswahl. Szenenlänge 0 bedeutet unbegrenzt, Fahrtstart 1 bedeutet erster Takt. Frühere Projektzuordnungen werden auf ausdrücklichen Wunsch nicht migriert.
- Automatisierbarer Schalter „Szene beenden“ direkt vor der Endart: Hart setzt den Schlussschlag; Offen beendet ohne Schlussschlag; Ausklingend beginnt eine zweitäktige Schlussphase. Auslösung auf dem nächsten musikalischen Sechzehntelraster. Danach bleibt die Szene auch bei zurückgesetztem Schalter still; vor erneutem Wiedergabestart den Schalter ausschalten.
- Neu würfeln bereitet den nächsten Szenenstart vor. Der laufende Aufbau und sein Motiv behalten den aktiven Wurf. Die Statuszeile zeigt einen vorgemerkten neuen Wurf.

MIDI-Export beginnt weiterhin eine neue Szene mit dem aktuellen Wurf und den aktuellen Routen-/Längeneinstellungen. Der Endschalter aus der Live-Wiedergabe wird für diesen Export zurückgesetzt; die zeitliche DAW-Automation wird nicht nachträglich rekonstruiert. Für einen automatisierten Live-Abschluss den MIDI-Ausgang in der DAW aufnehmen.

Keine Homepage-Karte und keine Aufnahme ins Gesamtbundle. Download ausschließlich über die GitHub-Release-Seite.

## Historische Funktionsbeschreibung ab 3.0

Die folgenden Abschnitte dokumentieren den damaligen Stand. In 4.1 erfolgt die Auswahl über elf Stilprofile und CUSTOM; frühere getrennte SCORE-/POP-ROCK-Bedienschalter sind entfallen. Aktueller Umfang und bekannte Grenzen: [4.1](docs/releases/4.1.md).

### Optionale Melodie (3.0)

Die Gruppe **MELODIE** ist standardmäßig aus. **Aktiv** schaltet in SCORE und POP/ROCK eine
monophone Vordergrundstimme auf dem neunten Standardziel (Kanal 9) zu. Tonumfang, Oktave,
Intensität, Mute/Solo und Kanal sind unabhängig einstellbar. Sie verwendet die gemeinsamen
Motivfunktionen mit eigenem aufgezeichnetem Material, Zwischenphrasen, Wiederkehr und rhythmischer Variante.
Während tatsächlich geplanter melodischer Vordergrundfenster pausiert die Gegenstimme; der bisherige
Gegenstimme–Arp-Dialog läuft nicht zusätzlich. Bass, Fläche und Arp bleiben Begleitung.
Melodie aus erhält die jeweilige Begleit- und Gegenstimmenstrategie. In POP/ROCK sind rhythmische Hooks und phrasenbezogene melodische Einsätze möglich; Melodie und Gegenstimme werden koordiniert. Die Stilwahl erzeugt dort kein zusätzliches Künstlerprofil.
Zum Ausprobieren der Wiederkehr mindestens 32 Takte ab der Einführung spielen lassen; der tatsächliche Abstand hängt von Harmonie, Motiv und Spielbarkeit ab.

Die Melodie besitzt eigene Schalter **Legato** und **Motiv**, unabhängig von der Gegenstimme.
Legato verbindet die Noten bis zum nächsten Einsatz, ohne die monophone Fähigkeit zu
überschreiten; ausgeschaltet bleiben die Noten nach Möglichkeit eine Sechzehntel getrennt.
Pausen und Harmoniegrenzen bleiben erhalten. Motiv aus erzeugt harmonische Linien ohne
gezielte Motivwiederkehr. Aktiv aus erzeugt keine Melodienoten. Beide Schalter sind
standardmäßig an und werden mit dem Projekt gespeichert.


Bei aktiver Melodie und eingeschaltetem **Motiv** in Melodie und Gegenstimme kann
die Gegenstimme sparsam eine Schlussfigur übernehmen: zwei bis drei Töne nach einer
Pause, höchstens in jeder vierten Zwischenphrase. Zunächst nur im Score-Modus, 4/4,
ohne Aufbau und mit mindestens viertaktigen Phrasen. Die gesamte Antwort muss mit
ihren Originalintervallen in eine Harmonie und den Gegenstimmenumfang passen; sonst
bleibt sie aus. Die Melodie führt währenddessen nicht. Zum gezielten Ausprobieren:
eigene Folge aus zweimal vier Takten Cmaj7, Intensität etwa 70 %, beide Motivschalter an,
Melodie aktiv, Aufbau aus. Bei 120 BPM beginnt die erste mögliche Antwort nach 18 Sekunden.

### Stil (3.0)

Über **STIL** oberhalb von TONART wählst du **Neutral**, **John Williams**, **John Barry**, **Jerry Goldsmith**, **Bernard Herrmann**, **Ennio Morricone** oder **Dark Synth**. Die Profile verwenden einen gemeinsamen Kompositionskern mit eigenem Vokabular und aufeinander abgestimmten Rollen. Ein Profilwechsel beginnt eine neue musikalische Planung. Die Wahl wird mit dem Projekt gespeichert; vorhandene Automationen bleiben zugeordnet.

Die Stilprofile wirken im Genre **Score**. **Pop-Rock** behält sein eigenes Mischvokabular. Eigene Akkorde und manuell gewählte Spielweisen bleiben erhalten; die automatische Begleitung richtet sich nach dem gewählten Stil. Instrumente und MIDI-Ziele sind frei wählbar.

### Optionaler Drum-Sequencer (3.0)

**DRUM SEQ** oben öffnet den Drum-Editor; **DRUMS EIN/AUS** darin aktiviert die Ausgabe. Das Modul startet ausgeschaltet mit leerem Pattern und MIDI-Kanal 10. Ansicht und Aktivierung sind getrennt: Der orange Titelknopf zeigt eingeschaltete Drum-Ausgabe an.

Zwölf Spuren haben eigene Namen, MIDI-Noten, Velocity und Mute. Linksklick schaltet einen Step, Rechtsklick setzt beziehungsweise entfernt dessen Akzent. 16 Steps umfassen vier Viertel, 32 Steps acht Viertel; beim Verkürzen bleibt die zweite Hälfte gespeichert. Die fünf Basispatterns sind editierbare Ausgangspunkte. Der Sequencer folgt der Host-Position. Für Drums eine eigene Instrumentenspur mit passendem MIDI-Eingang und Drum-Patch einrichten.

In der Hauptansicht regeln **DRUMS M/S** die Abhörmischung. Musik-Solo unterdrückt Drums, Drum-Solo unterdrückt die Musik; gemeinsame Solos lassen die ausgewählten Gruppen zusammen erklingen. Die MIDI-Lampe zeigt tatsächliche Drum-Note-ons. Ein ausgeschaltetes Modul wird durch Solo nicht aktiviert. Pattern und Zuordnungen werden im Projekt gespeichert; der MIDI-Export berücksichtigt die Abhörmischung.

Ausführliche Bedienung und Grenzen: [Drum-Sequencer](docs/development/DRUM_SEQUENCER_V1.md) und [Drum-Abhörsteuerung](docs/development/DRUM_MONITORING_V1.md). Die dortigen Entwicklungsstände bleiben als Historie erhalten; die musikalische Gesamtabnahme gilt für 3.0.

## Abgeschlossener Entwicklungsstand

STROMSCORE 3.0 enthält den abgenommenen Funktionsumfang. Es werden keine weiteren Funktionen oder Stilphasen ergänzt. Forschungsunterlagen und frühere Entwicklungspläne dokumentieren die Entstehung. Die [Projektausrichtung](docs/MUSICAL_DIRECTION.md) bleibt die Grundlage; aktuelle Installation, Prüfungen und bekannte technische Grenzen stehen in den [Release-Hinweisen 3.0](docs/releases/3.0.md) und im [Prüfbericht](docs/PRUEFUNG-3.0.md).
