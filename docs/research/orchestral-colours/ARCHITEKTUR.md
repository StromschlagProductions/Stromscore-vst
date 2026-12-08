# Rollen-, Instrumenten- und Artikulationsarchitektur

## 1. Tatsächlicher Ausgangsstand

Die folgenden Feststellungen beziehen sich auf 4478f35 mit unveränderter Runtime 600748d; keine neu implementierte Architektur wird beschrieben.

| Komponente | Bestehender Vertrag | Bedeutung für COLOURS |
|---|---|---|
| ScoreEngine.h: kNumLayers/Output | sechs Ebenen, neun Generatorausgänge; LF/KF und LB/KB teilen Ebenen- und Registerbedienung | Eine zusätzliche Kanalnummer erzeugt keine neue planbare Rolle. Piano/Brass benötigen benannte Verbraucher und eigene Instrumentenkapazitäten. |
| LayerPlan.h | neun FigureParts, vollständige Figuren, Tonreferenzen, A/T/V/F/U, Quellenperioden und Bundles | Geeignete Quellen und ihre harmonischen Lizenzen übernehmen; nicht aus finalem MIDI nachträglich Stimmen erraten. |
| CompositionCore.h: PlayingTrack/RoleNeed/OutputDescription | Funktion, Spielweise, Fähigkeit und Ziel bereits getrennt; PlayingStyle kennt nur sustained/detached, validOutputs erwartet neun | Gute Grundlage, aber noch kein Tremolo-/Marcato-/Keyswitchvertrag. externalPatchKnown ist ausdrücklich false; aktuelle Polyphonie ist eine Generatorannahme. |
| LayerAdapter/VoiceLeading | konkrete Quellvoicings, gehörte Lage, harmonische Eintrittshistorie, echte Gemeinsamton-Claims | Eine Quelle und ein Stimmenplan bleiben verbindlich. Neue Farben bekommen Teilaufgaben dieses Plans statt eigene Harmonieauswahl. |
| Interpretation/MusicalState/CustomIdentity | mehrere feste 9er-Rollenfelder, Materialreferenzen, Quellen-/Inhaltshashes; keine Routingdaten in CustomIdentity | Schmale, zusammenhängende Layout-/Formatanpassung nötig, nicht bloß ein GUI-Kästchen. Musikalische Identität und Patchkonfiguration getrennt halten. |
| CompositionDensity.h | Entscheidungen über ganze Materialeinheiten, 9er-Ausgangsfelder | Piano-Handmodul und koordinierte Bläserphrase gemeinsam zulassen/auslassen, keine einzelnen Motivnoten filtern. |
| MidiEvents.h | nur Note und Controller, 2048 Ereignisse; kein technischer Keyswitch-Typ | Neue technische Ereignisidentität vor automatischen Umschaltungen erforderlich. Ein Keyswitch als normale Note würde Aktivitätsanzeige, Vorschau, Ownership und ggf. Motive verunreinigen. |
| ScoreEngine active/removeActive/noteOn | höchstens 192 logische Claims; physische Kanal-/Ton-Reconciliation; Pedal-/Layer-/Carry-Eigentümer | Wiederverwenden und gezielt ergänzen. Ein separater, unverbundener Keyswitch-Notenpuffer wäre bei gleichen Tasten/Stop/Kanalwechsel unsicher. |
| PluginProcessor emit / DrumMidiMerge | gemeinsamer JUCE-MIDI-Strom, neun Aktivitäten; separate Zusammenführung von Musik, Drums, Thru/Audition | Keine Instrumenten-Ports pro Rolle. Technische Umschaltung darf nicht als Musik oder Drum-Claim durchrutschen. |
| MusicalExpression / emitCC | gestützte musikalische Bögen, letzte Werte pro Kanal; Benutzer-CC-Bereiche für 16 Kanäle | Piano-Anschlag und Bläseratem getrennt behandeln. Gemeinsamer Kanal bedeutet gemeinsamen Controllerzustand, keine unabhängigen Lautstärkekurven pro Note. |
| LiveObservation / LiveBridge | feste 9er-Beobachtung, lockfreie Übergabe, Netzwerk auf separater Ebene | Neue Farben müssen beobachtet werden können; keine neue Netzwerkabfrage oder JSON-Arbeit im Audiothread. |

CMakeLists.txt deklariert MIDI-Ein-/Ausgabe, IS_MIDI_EFFECT FALSE; PluginProcessor hat Stereo-Audio für Vorschau und einen verarbeiteten MIDI-Puffer. Es ist kein Host mit eigener Patchinstanzverwaltung. Ein logischer „Ausgang“ ist gegenwärtig eine Rolle plus MIDI-Kanal, kein zusätzlicher VST3-MIDI-Port.

## 2. Vergleich A–D

| Variante | Musikalischer Nutzen | Differenzierung/Spielbarkeit | Technischer Aufwand/Performance | Kanäle/Bedienung | Urteil |
|---|---|---|---|---|---|
| A: BRASS LONG/SHORT | gehaltene und kurze Funktionen können gleichzeitig laufen | Hörner/Trompeten/Low Brass bleiben zusammengefasst; Risiko Full-Orchestra-Eindruck | niedrigster Ausbau, zwei Verbraucher und getrennte Ownership | zwei zusätzliche Kanäle plus Piano; leicht einzurichten | Als kompakte Nutzerkonfiguration brauchbar, als einziges langfristiges Modell zu grob |
| B: HORNS/TRUMPETS/LOW BRASS, fest | echter räumlicher und funktionaler Satz; kein Schaltvorlauf | Choral, Spitze und Fundament differenzierbar; je Patch nur kompatible Gesten | mittlerer, klar begrenzter Rollen-/Layoutausbau; keine zusätzliche Switchverwaltung | drei zusätzliche Blechkanäle plus Piano; feste Patchwahl einmalig | Empfohlener erster hörbarer Ausbau |
| C: drei Gruppen mit Auto-Artikulation | große Vielfalt bei nicht gleichzeitig konkurrierenden Techniken | gut für nacheinander gespielte Long/Short/SFZ; keine Garantie für simultane Techniken/Legatopolyphonie | mittlerer bis hoher Zustands-/Ownership-/Exportaufwand; Ereignismengen klein, Vorlaufkonflikte entscheidend | ggf. drei Kanäle, mehr Prüf-/Mappingarbeit pro Patch | Sinnvolles Folgeziel, nicht ohne Patchverifikation als einfache Einsparung verkaufen |
| D: Funktionen getrennt, flexibel auf Instrumententräger | passende Satzstimmen, alternative/ergänzende Besetzung, gleichzeitige Long/Short bei getrennten Trägern | höchste Flexibilität; auch feste Patches möglich | höher als B, aber keine universelle Orchestrierungsplattform nötig: kleine feste Funktionsfamilie und endliche vorbereitete Routen | abhängig von tatsächlich nötigen gleichzeitigen Patches; einmalige Konfiguration | Empfohlene begrenzte Zielarchitektur mit B als erstem Betriebszustand |

Keyswitches sparen eventuell Instanzen, aber nicht notwendigerweise Samples, Mikrofonpositionen, Disk-Streaming oder Gesamt-CPU. Mehr Spieler im Sample kosten eine MIDI-Note, mehr geladene Patches/Mics können viel RAM/CPU kosten. STROMSCORE-Blockzeit und Instrumentenlast sind getrennt zu messen.

## 3. Gemeinsamer musikalischer Ablauf

1. Die vorhandene Auswahl bestimmt genau **einen** harmonischen Gedanken, gemeinsame Zeitachse und zulässige Quellgruppe. XY/UNRUHE/WECHSEL, HARMONIE HALTEN und autonome Entwicklung behalten ihre bisherigen Bedeutungen.
2. Aus dessen vollständigem Voicing, Bass-/Motiv-/Rhythmusplan werden passende Aufgaben angeboten: z.B. Piano-Wiege mit beiden Händen, ein zweistimmiger Hornmittelbereich, ein Trompetenruf oder ein tiefer Block. Quelle, Phase, harmonische Funktion, Tonabsicht und Pflicht-/Optionstöne bleiben nachvollziehbar.
3. Ein begrenzter gemeinsamer Arrangemententscheid wählt für diesen Gedanken Ergänzung oder Übernahme. Neue optionale Farben sind keine Pflichtbestandteile jeder Gruppe. Unspielbare Farbe auslassen oder geeigneten vorhandenen Träger erhalten – nicht deshalb alle anderen Rollen stummschalten.
4. Erst danach wird anhand vorbereiteter Patchfähigkeiten ein Träger zugeordnet. Ein Gate-/Register-/Polyphoniefehler führt nicht zu einer zweiten Harmonie oder zur pauschalen Korrektur autorisierter Dissonanzen.
5. Vorhandener Dispatcher und Performer führen die geplanten Ereignisse aus. Es gibt keinen zweiten Piano-Timer, keine zweite Phrasenplanung und keinen unabhängig würfelnden Blechgenerator.

Übernahme ist ein musikalischer Plan, keine Lautstärkereduktion nach der Erzeugung. Wenn Piano die Figur führt, können AR oder eine Kurzfläche für **diesen** Gedanken zurücktreten. Manuell gewählte Spielweisen und explizite Soloentscheidungen werden nicht zugunsten automatischer Orchestrierung verworfen. Ganze Zellen ausspielen, physische Gemeinsamtonbindung erhalten; deutliche Feldsprünge bleiben am eingestellten Wechselraster wirksam. Kein neuer globaler Mindestaufenthalt und keine erzwungene mehrtaktige Übergangskette.

### Piano

Ein Modul umfasst gemeinsame Harmonie, Periode, Quellen-ID und linke/rechte Hand mit unabhängigen Notenlebensdauern. Eine Hand darf eine Basslinie tragen, die andere synkopierte Teilakkorde. Beide werden als ein musikalischer Gedanke gewählt und vorab auf Gesamtpolyphonie/Register geprüft. Der gemeinsame MIDI-Kanal ist technisch möglich, solange Konflikte gleicher physischer Tasten eindeutig entschieden werden. Die existierende Harmonie-/Bassstimmführung liefert Zielstimmen; Piano ist kein zusammenkopierter LF+AR-MIDI-Strom.

Keine verpflichtende Bassoktave, kein automatisch angeschaltetes Sustainpedal und keine zweite Vordergrundmelodie. Ein leiser einzelner Ton kann bei Y nahe null tragend sein. Ein melodisches Antwortfragment muss das vorhandene Vordergrund-/Antwortfenster nutzen. Nicht gleichzeitig mit einem unabhängigen Piano-Leitmotiv gegen HM/GS spielen.

### Blech

Aus dem Gesamtvoicing werden musikalisch verschiedene Teilaufgaben bestimmt: Hörner oft Mittelstimmen/Bindung, Trompeten eine Spitze/Ruf/gezielte obere Ergänzung, Low Brass ein tiefes Intervall/Fundament oder Akzent. Das sind Präferenzen, keine festen Lage- oder Y-Verbote. Gegenbewegung nur, wenn der gemeinsame Stimmenplan sie rechtfertigt; keine zufällige chromatische Zusatzstimme.

Charakteristische Septimen/Nonen/Sus-Töne müssen im **Gesamtsatz** vertreten bleiben, soweit der gewählte Klang diese verlangt; nicht jede Sektion muss den kompletten Akkord gleichzeitig spielen. Beschränktes Patchregister rechtfertigt kein stilles Weglassen eines Polychordteils. Gemeinsame Pedale und Oberstimmen brauchen einen fortbestehenden logischen Besitzer, auch wenn ihre harmonische Funktion wechselt. Klanglich bereits oktavierte Patches werden als solche deklariert; keine unreflektierte Bass-/Cellodopplung.

Atempausen sind sinnvoll. Solche Entscheidungen sind eine begrenzte instrumentale Ausgestaltung, keine Erlaubnis, eine bestehende funktionierende Bass-/Streicherbegleitung bei jedem XY-Schritt neu aufzubauen.

## 4. MIDI-Zielarchitektur

Die vorgeschlagene Belegung 1–10 unverändert, Piano 11, Horns 12, Trumpets 13, Low Brass 14 ist sinnvoll als **Voreinstellung** des späteren erweiterten Profils. Tremolo 15 und Glissando 16 nur, wenn diese tatsächlich unabhängige gleichzeitige Träger benötigen. Ein Patchalias wie Grand Brass ersetzt normalerweise einen Hornträger, statt einen zusätzlichen permanenten Kanal zu beanspruchen.

- **Musikalische Aufgaben** können zahlreicher als aktive Instrumententräger sein.
- **Ein Instrumententräger** hat eine konkrete Patchinstanz-/Artikulationsfähigkeit und ein vorbereitetes Routing.
- **Ein MIDI-Kanal** steuert einen gemeinsamen Ton-/CC-/Artikulationszustand. Zwei unabhängige Patches auf demselben Kanal bekommen dieselben Nachrichten, sofern die DAW nicht anders filtert.
- **Externe Instanzen** lädt/routet der Anwender in Studio One. STROMSCORE weiß nicht automatisch, welches Instrument tatsächlich dahintersteht.

9+4 neue Generatorausgänge ergeben zunächst 13 musikalische Generatorziele plus Drums, nicht eine neue sechzehnkanalige Vollorchesterpflicht. Mit den späteren zwei Farben wären 15 Generatorziele plus Drums möglich. Dann sind die 16 Kanäle eines MIDI-Stroms vollständig belegt. Falls gleichzeitig zusätzliche getrennte Long/Short-Patches nötig werden, muss die konkrete Konfiguration Kanäle anders zuordnen oder Farben alternativ nutzen. Eine verlustfreie Zusammenlegung aller LF/KF- und LB/KB-Funktionen ist nicht allgemein möglich. Zusätzliche MIDI-Ports erst bei nachgewiesenem realem Bedarf prüfen, nicht vorsorglich einführen.

## 5. Bibliotheksunabhängige Artikulationskonfiguration

Schmale, vorbereitete Zuordnung je **Patch**, nicht ein globaler Libraryname mit geratenen Noten:

| Musikalische Absicht | Mögliche technische Realisierung | Fallback |
|---|---|---|
| gehalten | festes Long oder bestätigte Long-Umschaltung | geeigneten festen Träger behalten |
| kurz | Staccato/Spiccato/Staccatissimo je tatsächlichem Patch | kompatible vorhandene Kurzartikulation; keine Namen als identisch behandeln |
| akzentuiert | Marcato oder SFZ mit ausdrücklich geeigneter Dauer | normaler vorhandener Akzent, sofern musikalisch zulässig |
| anschwellend | passende aufgezeichnete Swell-Länge oder Long mit CC | Long mit vorhandener musikalischer Expression, keine neue Standardwelle |
| tremolierend | bestätigtes aufgenommenes Tremolo | normales gehaltenes Material oder bewusst keine Farbe |
| melodisch verbunden | monophones Legato mit bekanntem Überlappungs-/Geschwindigkeitsvertrag | Long-Linie; keine Akkorde in ein Mono-Legato zwingen |

Die Konfiguration enthält die verfügbaren Absichten, absolute MIDI-Tasten/CC-Werte, Trigger-Modus/Velocity, notwendige Halte-/Freigaberegel, bestätigten Vorlauf, Register, Polyphonie, Aufnahmedopplungen und Gleichzeitigkeit. Umfangreiche Patchanalysen, Dateilesen und Validierung erfolgen beim Laden/Vorbereiten auf Nicht-Audiothreads. Im Audiothread liegt eine kleine unveränderliche Tabelle vor. Projekte speichern ihre konkrete Zuordnung; wiederverwendbare Instrumentenprofile sind Dateien. Kein globaler veränderlicher Artikulationszustand zwischen Plugininstanzen.

„Keine Steuerung“ bleibt vollständig nutzbar. ARO/BBC-Vorlagen können bekannte Techniknamen und zu prüfende Felder anbieten; **keine vorgetäuschten Factory-Keynummern**. Benutzerdefinierte Konfiguration ist derselbe Vertrag. UACC/CC32 nur, wenn der tatsächliche Patch diesen Modus bestätigt oder der Anwender entsprechende CC-Bereiche explizit eingerichtet hat. Velocitybasierte Artikulationswahl kann Piano-/Akzentvelocity verändern und ist deshalb nicht der neutrale Default.

## 6. Kritische Gleichzeitigkeit und Ereignisreihenfolge

Ein einzelner global umgeschalteter Patch kann nicht beliebig einen gehaltenen Long-Akkord und gleichzeitig einen Short-Ruf mit unabhängiger Artikulation garantieren. Möglich sind je nach Patch: alte Stimmen klingen unverändert aus, alte Stimmen ändern Klang, Techniken layern alle neuen Noten oder ein Schalter stoppt Stimmen. Ohne praktische Prüfung gilt **unbekannt**. Bei echter Gleichzeitigkeit separate vorbereitete Träger/Patchinstanzen verwenden oder eine musikalisch geeignete Übergabe planen – keine vorhandene Note nur zur Platzersparnis vorzeitig abbrechen.

Vorgeschlagene deterministische Reihenfolge für eine bestätigte Umschaltung am selben Sample:

1. Fällige musikalische Freigaben und beendete technische Umschalttasten behandeln; weiterklingende berechtigte Claims nicht pauschal löschen.
2. Patch-/Kanal-/Artikulationszustand herstellen, erforderliche Keyswitch-/CC-Nachrichten in stabiler Reihenfolge senden.
3. Danach neue musikalische Note-ons.
4. Technische Keyswitch-Note-offs zu ihrer vereinbarten Dauer; bei temporärem Modus nicht unmittelbar so freigeben, dass die alte Artikulation noch vor der Musiknote zurückkehrt.

Gleiche Tonhöhe auf gleichem Kanal bleibt ein physischer Konflikt. Weder unterschiedliche Rollenlabels noch verschiedene Artikulationsnamen garantieren unabhängige MIDI-Note-offs. Die vorhandene Claim-Verwaltung muss einen nachweislich korrekten gemeinsamen physischen Besitzer liefern; nötigenfalls getrennte Ziele statt zweiter unverbundener Ownership. Ein Keyswitch darf nicht zufällig dieselbe Taste wie ein spielbarer musikalischer Ton des Ziels verwenden. Unsichere Zuordnung als ungültig melden, nicht still transponieren.

Technische Keyswitch-Ereignisse werden ausdrücklich von Musik/CC-Dynamik/Drums/Thru/Audition getrennt typisiert, am Ausgang aber zu normalem MIDI serialisiert. Keine Harmonie-/Tonarttransposition, kein Motivlernen, kein Register-Clamp, keine Vorschau-Klangerzeugung und keine musikalische Aktivitätslampe für Keyswitches. Auch bei KS außerhalb des Instrumentenbereichs sichere technische Note-offs. ST bleibt fester, nicht transponierter Trigger, DRUMS bleibt eigener Besitzer.

### Vorlauf und spontane Steuerung

Aufgenommene Legatoübergänge von 75/125 ms sind kein belegter Keyswitch-Vorlauf. Eine Library kann trotzdem technischen Vorlauf benötigen; der ist praktisch pro Patch zu messen. Bei vorhersehbarer zukünftiger Artikulation kann der vorhandene Dispatcher die Umschaltung rechtzeitig planen. Am Projektbeginn oder bei einem spontanen XY-Sprung gibt es keine negative Vergangenheit. Dann kompatible schon geladene Technik/festen Träger verwenden oder die fehlende Fähigkeit ehrlich auslassen. **Nicht alle musikalischen Noten pauschal verzögern, keinen zweiten musikalischen Zeitgeber einführen.**

## 7. Zustände, Transport und bestehende Bedienung

| Fall | Zu erhaltender/zu definierender Vertrag |
|---|---|
| STOP/PLAY unveränderte Position | akzeptierte musikalische Planung fortsetzen; physische Noten/technische gehaltene Schalter sicher freigeben, erforderlichen Patchzustand vor neuem Note-on bestätigen |
| Projektanfang/Seek/Loop | dieselbe musikalische Idee/Positionsrekonstruktion wie bisher; Artikulationszustand aus dem geplanten Ziel rekonstruieren, keine Replay-Schlange alter Umschaltbefehle |
| Projektladung/Stilwechsel | Instrumentenkonfiguration gehört zum Projekt, Stilwechsel darf sie nicht durch heimliche Default-Keynummern ersetzen; vorhandene Transportsemantik bewahren |
| Kanal-/Patch-/Profilwechsel | erst eigenen Altbesitz sauber freigeben; Zustand des neuen Ziels herstellen; keine Note-offs auf dem neuen Kanal für alte Tasten |
| Mute/Solo | bestehende sechs Ebenen und ihre neun Ausgänge unverändert. Neue Farben explizit aktivier-/stumm-/solo-konfigurierbar; bei Solo bestehender Rollen keine überraschenden neuen Nebenstimmen. Keine nachträgliche Wiederbelebung absichtlich unterdrückter Motive über eine Farbe. |
| Manuelle Spielweise | unverändert priorisieren; automatische Übernahme darf explizit gewähltes Bass-/Pad-/AR-Verhalten nicht verdeckt ersetzen |
| HARMONIE HALTEN | Harmonie bleibt gehalten; zulässige Textur-/Farbausgestaltung darf reagieren, aber keine neue Akkordfolge oder fremde Töne |
| DICHTE | ganze Piano-/Bläsergedanken beurteilen, nicht Noten aus einer Fanfare streichen; Stilcharakter bei niedriger Dichte erhalten |
| UNRUHE/RISS | vorhandene musikalische Bedeutung erhalten. RISS nicht global auf Blech/Tremolo umleiten; keine Voraussetzung UNRUHE>0 für Farben/Morphing |
| MERKEN/ALTERNATIVE/ZURÜCK | musikalische Quellen-/Hand-/Stimmzuordnung erfassen, wenn sie die Idee verändert; reine Patch-/Routingänderung ist keine neue Komposition |
| CUSTOM/M6.2 | tatsächlich gespeicherte Töne/Dauern/Phasen bleiben Basis. Farbzuordnung darf keinen neuen Katalog-ID-Rückgriff erzeugen. Vorbereitete harmonische Beziehungen wiederverwenden. |
| LIVE | dieselben musikalischen Parameter/Kommandos; Beobachtung tatsächlicher neuer Claims ergänzen, keine Audiothread-Netzwerkoperation und kein verborgenes Patchladen durch Remote-XYZ |
| Export | denselben Dispatcher/Performer einschließlich technischer Vorläufe und Switch-Offs benutzen. Samplegenaue Live-Rohdaten mit exportierten MIDI-/CC-/KS-Sequenzen vergleichen; SMF-Quantisierung gesondert beachten. |

CustomIdentity speichert schon jetzt weder Kanal noch Benutzerregister noch Patchname; Motive sind relativ zur Tonart/Benutzeroktave erfasst. Das ist die richtige Trennung. Seine neun festen Materialplätze sind jedoch noch kein universelles Piano-/Brass-Format. Eine kleine versionierte Ergänzung muss alte Felder erhalten und neue, deaktivierte Farben eindeutig darstellen. Kein vorsorgliches generisches Datenplattformprojekt.

## 8. CC und Studio-One-Sound-Variations

Die globale CC-Funktion steuert derzeit Dynamik/Ausdruck mit frei wählbaren Controller-IDs und Benutzerbereichen. Beim Ausschalten werden diese beiden Zuordnungen einmalig auf 127 zurückgesetzt. **Artikulations-CCs dürfen nicht in diesen Reset geraten**, ebenso wenig durch CC-Min/Max verbogen werden. Kollision mit den tatsächlich eingestellten Dynamik-/Expression-CCs erkennen. Geteilte Kanäle brauchen eine gemeinsame nachvollziehbare Expressionentscheidung; zwei entgegengesetzte CC11-Kurven können nicht unabhängig auf einem Kanal wirken.

Die gelesene offizielle aktuelle Sound-Variations-Dokumentation bestätigt Aktivierungssequenzen aus Note-on/off, CC, Program/Bank sowie das Umwandeln von Keyswitches. Sie sagt zudem: unterschiedliche per-note Variationen auf demselben Akkordzeitpunkt konkurrieren, die oberste Note hat Vorrang. Das ist keine Lösung für beliebige polyphone Mischartikulationen. Die heute gelesene Seite gehört zum Nachfolgehandbuch Fender Studio Pro; die konkrete Studio-One-Pro-8-Kette bleibt separat zu testen.

Empfehlung: entweder STROMSCORE sendet die bestätigte direkte Patchumschaltung oder eine ausdrücklich geprüfte DAW-Map übersetzt seine Trigger. Nicht zwei widersprüchliche Mappings gleichzeitig. Keine behauptete automatische VST3-Abfrage der Studio-One-Sound-Variations oder einer geladenen ARO-Patchliste; dafür existiert im aktuellen Code kein Vertrag. Automatische Host-Map-Steuerung ist kein notwendiger Bestandteil der ersten Ausbaustufe.

## 9. Tremolo und Harfenglissando

Tremolo nutzt gehaltenes harmonisches Material mit sicherem Übergang von/zu normalen Streichern. Aufgenommene Artikulation nicht mit schnellen Note-ons doppeln. Wenn beides gleichzeitig benötigt wird, eigener Träger; sonst Technikwechsel an sicherer Stelle. Nur angemessene Profile/Regionen und vorhandene Phrasenfenster, keine neue feste Ereignisquote oder Standardwelle.

Ein generiertes Harfenglissando benötigt Richtung, Start/Ziel, Dauer, Register und passenden Tonvorrat. Eine klassische Pedalharfe hat sieben diatonische Saitenklassen pro Oktave: ein beliebiger achtklassiger oktatonischer Vorrat ist nicht automatisch als ein einziges physisches Pedalglissando realisierbar. Dann eine ausdrücklich passende Figur/andere Farbe oder Pause, nicht blind alle erlaubten Tonklassen abspielen. BBC Gliss FX ist nur bei bestätigtem Sample-Tonvorrat/Start/Ziel ein harmonisch belastbarer Ersatz. Diese Fähigkeiten sind nach Piano/Blech ein begrenzter Folgeschritt.

## 10. GUI und Echtzeitgrenzen

Keine neue Hauptseite voller kreativer Regler. Ein optionaler Konfigurationsdialog „Orchesterpalette“ enthält Aktivierung, Instrumententräger/Artikulation, Kanal, gelernte absolute Register und bestätigte Umschaltzuordnung. Vorlagen „keine Steuerung“, „ARO – geprüftes eigenes Setup“, „BBC – geprüftes eigenes Setup“ und benutzerdefiniert speichern dieselben Daten. Nicht verfügbare Technik klar benennen. Im Normalbetrieb weiter XY/UNRUHE, DICHTE und bisherige Funktionen spielen; keine zusätzliche tägliche Steuerpflicht.

Aufwendige Analyse von Material, Stimmgruppen und Patchtabellen außerhalb des Audiothreads. Vorbereitete endliche Kandidaten-/Routingdaten und bestehende Timebase/Dispatcher verwenden. Feste Strukturen, Mute-/Solo- und CC-Zustände müssen zusammenhängend migriert werden. Ereigniskapazität 2048 und Claimgrenze 192 am tatsächlichen Worst Case prüfen, nicht blind vergrößern. Mehr Ausgangsfelder allein dürfen keine erneuten vollständigen Harmonie-/Motivprüfungen in jedem 64-Sample-Block auslösen. Bestehende Performance-Caches benötigen korrekte Ziel-/Artikulations-/Register-Gültigkeit, nicht großzügige unsichere Treffer.

## Konkrete Grenzen der Absicherung

Die spätere Zuordnungsvalidierung kann keine falsche Instrumentenbelegung außerhalb des Plugins automatisch erkennen: Wenn der Anwender einen anderen Patch oder ein anderes Routing lädt, kann eine zuvor richtige Umschalttaste dort hörbar werden. Deshalb ist die sichere Grundeinstellung „keine Artikulationssteuerung“ und ein ausdrücklich bestätigtes Patchprofil nötig. Nicht behaupten, MIDI könne die installierte Bibliothek oder ihre aktuelle Presetauswahl zuverlässig selbst erkennen.

Die konkreten überprüften Definitionen sind in [CODE_REFERENZEN.md](CODE_REFERENZEN.md) auf den Runtime-Commit fest verlinkt. Es wurde keine neue Daten-/Artikulationsengine zur Erzeugung dieses Berichts geschrieben.
