# P2 – Konkreter Implementierungsplan

## Verbindlicher Umfang dieses Auftrags

Vorbereitung auf P1-Runtime **852703c**, kein Produktumbau. Patchprüfung und Plan sind jetzt freigegeben; automatische Ausgabe erst nach erfolgreicher praktischer Prüfung. Keine neue Engine, keine Änderung der aktuellen Kanal-/Instrumentenzuweisungen, keine neue Zeitverwaltung, keine neue musikalische Auswahl oder zusätzliche allgemeine Latenz. P1 und die unabhängige 4.x-Linie bleiben erhalten.

Die [Architekturstudie](../../../research/orchestral-colours/ARCHITEKTUR.md) wird durch den [aktuellen Codeabgleich](CODE_ABGLEICH.md) konkretisiert. Ihre Empfehlung „getrennte Gruppen mit festen Artikulationen zuerst, flexible Träger später“ ist in P1 bereits umgesetzt. Eine erneute Layoutmigration oder ein allgemeiner Plugin-Host ist für P2 nicht erforderlich.

## 1. Musikalische Absicht und Patchvertrag

Der musikalische Plan beschreibt **was eine Stimme tun soll**; das Instrumentenprofil beschreibt **wie ein konkreter externer Patch diese Absicht darstellen kann**. Libraryname, Kanal, Tastennummer und technische Schaltzeit gehören nicht in Harmoniekatalog, Motifidentität oder Stil-Policy.

| Abstrakte Funktion | Musikalische Bedeutung | Keine automatische Gleichsetzung |
|---|---|---|
| Long / gehalten | tragende, weiterklingende harmonische oder melodische Stimme | nicht automatisch aufgenommenes Legato |
| Kurz / Staccato | abgesetzte, klar begrenzte Figur | nicht jede kurze Note verlangt dieselbe Sampletechnik |
| Sehr kurz / Staccatissimo | prägnanter sehr kurzer Impuls | nicht bloß Staccato mit anderer Velocity |
| Marcato | hervorgehobene, gezeichnete Attacke | nicht pauschal hohe XY-Intensität oder maximale Lautstärke |
| Sforzando | betonter Anfang mit eigenem zeitlichen Verlauf | keine frei erfundene Long-plus-CC-Ersatzkurve |
| Tenuto | getragener, klar angesetzter Ton mit Gewicht | nicht automatisch gleich Long oder Staccato |
| Swell / anschwellend | beabsichtigte Entwicklung über eine konkrete Dauer | aufgenommenes Swell und Long mit bestehendem CC-Bogen sind verschiedene technische Mittel |

Tremolo, Pizzicato, Con Sordino und Legato werden als spätere Fähigkeiten berücksichtigt, noch nicht aktiviert. Con Sordino ist zusätzlich eine Klangfarbenbedingung, Legato ein Übergangs-/Polyphonievertrag. Ein späterer Satz „Long + Con Sordino“ darf nicht durch einen einzigen exklusiven Techniknamen unmöglich werden. Für die erste begrenzte Implementierung genügt eine kleine Funktion plus explizite optionale Klang-/Verbindungsanforderung; keine beliebig kombinierbare Technikenplattform.

Das aktuelle `PlayingStyle { sustained, detached }` ist eine grobe vorhandene Fähigkeit, keine fertige Artikulationsauswahl. Vorschlag: kleine benannte `ArticulationIntent` am bestehenden Blech-Gedanken, bei Bedarf mit lokaler Eventausprägung. Sie referenziert weiterhin dieselbe Quelle, musikalische Zeit, Stimme und Dauer. **Kein separater Artikulations-Zufallswurf.**

Ein vorbereitetes Instrumentenprofil enthält: Profilversion/eigene ID und Name, bestätigter Patch/Version als Information, verfügbare Funktionen, feste Funktion oder Auto, je Funktion absolute technische Taste/Velocity/Trigger-Modus/Off-Verhalten, bestätigten Vorlauf und Timing-Toleranz, Gate-/Polyphonie-/Mischartikulationsfähigkeit, gegebenenfalls tatsächlich bestätigten Technikumfang. Nicht bekannte Angaben bleiben unbekannt. „Fester Modus“ sendet keinen Schalter und bedeutet: Patch in der DAW manuell passend laden.

Ausweichmöglichkeiten sind explizite musikalische Kompatibilitäten. Fehlendes Staccato wird nicht automatisch als Staccatissimo, fehlendes SFZ nicht automatisch als Marcato ausgegeben. Ein schon in P1 passender fester Träger bleibt zulässig. Keine stillschweigende Herstellererkennung oder unbestätigten vorgefüllten Keynummern. ARO und BBC benutzen dieselbe Datenstruktur, keine Sonderpfade im Kompositionskern.

Neben manueller Eingabe und MIDI-Lernen sind später **geprüfte mitgelieferte Instrumentenprofile** vorgesehen. Priorität: Foundations Horns, Foundations Trumpets, Foundations Low Brass, Thematic Horns, Thematic Trumpets, Grand Brass; perspektivisch weitere ARO-Instrumente und BBC Pro. Alle vorbelegten Zuordnungen bleiben individuell änderbar und als eigenes Profil speicherbar. Verfügbare Artikulationen und geprüfte Umschalteigenschaften gehören zum selben Profil. Tatsächliche Zuordnungen liefert der Anwender nach; bis dahin keine geratenen Werte. Verbindliche Details und Aufnahmeverfahren: [INSTRUMENTENPROFILE.md](INSTRUMENTENPROFILE.md).

## 2. Erste musikalische Anbindung nach Patchfreigabe

Zunächst die drei neuen Blechgruppen, keine automatische Streicher-/Bass-/Piano-Umschaltung. Verfügbarkeit einzelner abstrakter Funktionen bedeutet keine Verpflichtung, alle sofort auf allen Patches einzusetzen.

| Bestehender Gedanke | Nachvollziehbare P2-Verwendung / Grenze |
|---|---|
| OC-B01 Hornchoral und OC-B08 Choral | Long und tatsächliche Bindungen erhalten; kein periodischer Technikwechsel zur bloßen Demonstration |
| OC-B02 lyrischer Hornruf, Quelle AM-R34 | Musikalische Folge kurz–kurz–lang als erster begrenzter Horns-Vergleich. Eine ausdrücklich annotierte passende Kurz-/Tenuto-Absicht gegen den getragenen Ruf prüfen. Das ist ein P2-Ausgestaltungsvorschlag, keine in der Quelle belegte Pflicht zu Staccatissimo. Tonhöhen, Rhythmus, Pausen und Vordergrundfenster erhalten. |
| OC-B03 punktierte Trompetengeste | Vorhandene kurze akzentuierte Attacken gegen passende bestätigte Marcato-/Kurztechnik ausführen; Hornhaltewerte weiter Long. Die P1-Verkürzung auf 480 Ticks nicht heimlich zurücknehmen. Eine spätere neue Long-Trompetenfassung braucht eigenen vollständigen Quellen-/Vertragsnachweis. |
| OC-B04 rhythmischer Low-Brass-Teilakkord | Bestätigte abgesetzte Low-Brass-Technik für diese bereits rhythmische Aufgabe gegen festen P1-Long-Patch vergleichen; keine Aktivitätserhöhung oder neue Bassfigur |
| OC-B05 tiefer Block / OC-B06 getrennte Dissonanzkomponenten | Bisherige Stimmführung, Komponenten, autorisierte Töne, Dauern und Besitz bewahren. Erst eigene begründete Akzentabsicht rechtfertigt andere Technik; UNRUHE allein tut das nicht. |

XY, Dramaturgie und Textur bestimmen wie bisher den musikalischen Gedanken. **Daraus** folgt die Artikulationsabsicht. Eine höhere Y-Koordinate kann eine andere akzentuierte Figur begünstigen, darf aber nicht sämtliche noch gehaltenen Noten auf Marcato umschalten. UNRUHE bleibt unabhängig und darf keine technischen Tasten verändern. Rückkehr zu ruhigen Gedanken kann Long bedeuten; keine starre Wechselhäufigkeit oder neue Rollenquote.

Gültige historische Motive und ganze rhythmische Zellen bleiben intakt. Technische Unspielbarkeit einer neuen Absicht wird **vor** einer Bass-/Flächenübernahme erkannt. Es darf nicht erst die bisherige Rolle unterdrückt und danach festgestellt werden, dass der neue Patch nicht rechtzeitig schalten kann. Vorhandene sichere P1-Aufführung bzw. reguläre Träger behalten dann ihre Aufgabe; kein zusätzlicher musikalischer Pausenzwang.

## 3. Technische Ereignisse und physischer Besitz

1. `Event` erhält eine ausdrücklich technische Identität für KS-On/Off samt Ziel-/Konfigurationsgeneration. Bestehende Musik- und Expressiontypen bleiben erkennbar. Alle Konsumenten gemeinsam prüfen: Generator, Prozessor, Preview, MIDI-Merge, Notenbeobachtung und **beide** Exportzweige. Ein weiterer Zahlenwert ohne Umstellung der truthy-type-CC-Verzweigung wäre falsch.
2. Der bestehende musikalische 64-Bit-Tick-/Dispatcherpfad bleibt maßgeblich. Technische Vorlaufpositionen werden von der **tatsächlich ausgeführten** Note einschließlich ihres bereits angewandten Swing abgeleitet. Technischen Vorlauf nicht nochmals swingen; Harmonie-/Phrasengrenzen bleiben nominal. Keine zusätzliche periodische Schritt-Abfrage.
3. Artikulationszustand gehört zum tatsächlichen Ziel/Empfangskanal der konfigurierten Patchinstanz, nicht ausschließlich zum Rollenlabel. Kleine feste Tabelle für maximal 16 Kanäle in diesem MIDI-Strom: gewünschte/bestätigte Technik, unbekannter Zustand, eigene gehaltene technische Taste, Revision und geplantes Ende. Kein globaler Zustand zwischen Plugininstanzen. „Bestätigt“ bedeutet intern ausgesendet; MIDI bestätigt den externen Klang nicht.
4. Technische Tasten durchlaufen **keine** Harmonieprüfung, Transposition, Benutzeroktave, Tonumfangsanpassung, Dichtefilter, Motivaufnahme, RISS-/UNRUHE-Änderung oder Preview-Synthese. Sie erzeugen keine musikalische Aktivitätslampe und keinen gehörten Materialeintrag. Ihre begrenzte Off-Verwaltung benötigt gleichwohl eigene eindeutige Claims.
5. Physische Eigentümerschaft am bestehenden gemeinsamen Ausgang berücksichtigen. Keine unverbundene zweite Note-on/off-Liste und keine roh als Musik durch `DrumMidiMerge` laufenden KS-Noten. Typ/Provenienz bis zur finalen Zusammenführung erhalten; Musik/Keyswitch/Drums/Keyboard/Audition dort gemeinsam auf Kollision prüfen. Eingestellte KS-Tasten dürfen keine spielbaren Musiknoten des Ziels sein. Unbegrenztes Register 0–127 ist kein bestätigter Patchumfang; für Auto braucht es eine ausdrücklich bestätigte, kollisionsfreie Spiel-/Schalterzuordnung.
6. Zwei Claims gleicher Kanal/Taste mit verschiedenen Artikulationswünschen sind keine zwei unabhängig adressierbaren MIDI-Noten. Nicht unbemerkt länger halten, neu anschlagen oder den alten Besitzer abschneiden. Unvereinbare gleichzeitige Wünsche nicht auf eine einzelne Patchinstanz zwingen. P1-Bindungen und Pedale behalten ihren Besitz.

### Reihenfolge gleicher Zeitpunkte

Am gleichen Sample: (a) fällige eigene technische und musikalische Note-offs, ohne gültige musikalische Claims zu löschen; (b) notwendige technische KS-/spätere CC-Zustandsherstellung in stabiler Zielreihenfolge; (c) musikalische Note-ons. Absichtlich gehaltener temporärer KS bleibt bis zum bestätigten Releasezeitpunkt aktiv. Ein Zero-Length-Puls ist kein Standard. Eine technische Off/On-Kollision wird pro physischem Ziel aufgelöst, nicht beliebig nach Out-ID sortiert.

T04 des Prüf-MIDIs untersucht bewusst eine **abweichende verschachtelte** Onset-Reihenfolge, um Patchgrenzen offenzulegen. Daraus wird keine Freigabe zur Produktion zweier gleichzeitiger widersprüchlicher Patchzustände abgeleitet. Im Produkt muss ein Zielzeitpunkt musikalisch/technisch gemeinsam erfüllbar sein.

Das bestehende Eventlimit 2048 und Claimlimit 192 nicht vorsorglich vergrößern. Für jedes zugelassene Umschaltpaket Platz für nötige On/Offs reservieren. Wenn kein vollständiger sicherer technischer Lebenszyklus zulässig ist, Auto für diesen neuen optionalen Gedanken nicht aufnehmen; bestehende musikalische Besitzer nicht nachträglich verlieren lassen. Overflow-/Worst-Case-Tests einschließlich Stop erforderlich.

## 4. Vorlauf ohne allgemeine Latenz

| Situation | Vorgehen |
|---|---|
| Bestätigt zuverlässige Umschaltung am selben Sample | KS vor Musik serialisieren; sowohl Live als auch Export/Hostimport auf diese Reihenfolge prüfen |
| Positiver Vorlauf, nächste Note bereits sicher geplant | Vorlauf aus bestätigten Millisekunden und tatsächlichem Tempo/Samplebezug ableiten, bestehenden Dispatcher verwenden; Gültigkeit vor Ausführung erneut prüfen |
| Projektanfang oder spontaner XY-Wechsel, Vorlaufzeit bereits vergangen | Keine Musik allgemein nach hinten verschieben. Passenden festen/aktuell kompatiblen Träger behalten. Eine neue Technik mit nicht erfüllbarem Vorlauf ist für diesen Einsatz nicht zugelassen. |
| Patchfähigkeit/Vorlauf unbekannt | Fester P1-Modus bleibt Standard; keine spekulativen negativen Ereignisse |

Ein Patch, der nur mit zwingendem positivem Vorlauf korrekt anspricht, kann nicht gleichzeitig einen unvorhersehbaren ersten Einsatz ohne Vorlauf und ohne Notenverzögerung garantieren. Diesen physikalischen Konflikt offen melden. Vorwahl während Host-STOP kann helfen, ist aber keine Voraussetzung: Nicht jeder Host verarbeitet im Stillstand zuverlässig weiter. Keine neue Haltesperre bis zur nächsten Phrase und keine Pauschalwartezeit als Reparatur.

Tempoänderungen invalidieren noch nicht ausgeführte technische Vorläufe mit falschem Zeitbezug. Technische Sample-Offsets sind eine Ausführungsableitung derselben Zeitbasis, keine neue dauerhafte zweite Musikuhr. Die Profilvorlaufwerte sind Messdaten, keine aus Legato-Aufnahmen übernommenen 75/125-ms-Konstanten.

## 5. Patch-Gleichzeitigkeit und geteilte Kanäle

Prüfergebnis je Patch trennen: **unbekannt**, Umschalten verändert alte Stimmen, oder alte Stimmen behalten nach Note-on ihre Technik. Selbst der letzte Fall beweist noch keine unabhängige Wiederholung gleicher Tonhöhen oder frei gemischte Artikulationen in einem Akkord.

Die erste Auto-Stufe verwendet vorzugsweise die bereits getrennten drei Blechkanäle und genau einen konfigurierten Patchträger je Kanal. Gemeinsame Kanäle mit weiteren STROMSCORE-Gruppen/Drums dürfen Auto nur zulassen, wenn dieselbe technische Zielkonfiguration und alle gleichzeitig gültigen Absichten ausdrücklich gemeinsam erfüllbar sind. Andernfalls eindeutiger Konfigurationskonflikt, fester bisheriger Modus bleibt verfügbar. Keine automatische Kanalumleitung und keine zusätzlichen MIDI-Ausgänge. Externe weitere Plugins/andere STROMSCORE-Instanzen auf demselben DAW-Ziel kann STROMSCORE nicht zuverlässig erkennen; Anwenderhinweis erforderlich.

Wenn ein Patch gehaltene Stimmen bei Umschaltung verändert, sind technisch konfliktfreie freie Stellen möglich; aber keine Verlängerung des Benutzer-Wechselrasters oder absichtliche Notenabbrüche zum Ermöglichen einer Kurztechnik. Echte gleichzeitige Long-/Short-Träger sind gegebenenfalls eine separate spätere Routingentscheidung, keine versteckte Voraussetzung für P2.

## 6. Transport, Benutzerentscheidungen und Daten

| Fall | Konkreter P2-Vertrag |
|---|---|
| STOP / Bypass / Paletten-AUS | Eigene gehaltene technische Tasten auf ihrem alten Kanal freigeben, geplante KS-Onsets verwerfen. Musikalische Planung wie P1 fortsetzen; kein Motiv-/Szenenreset durch Artikulation. Ein nach Off weiterhin gelatchter Patchzustand wird als unbekannt behandelt. |
| PLAY gleicher Position / Vorhören → Host | Benötigten aktuellen Patchzustand vor neuem eigenem Musik-On herstellen; keine alten Befehlsfolgen wiederholen. Keine Garantie eines bereits extern geladenen Zustands allein aus internem „letzter Wert“. |
| Seek / Projektanfang / Loop | Bestehende P1-Aufführung rekonstruieren, daraus benötigte Technik ableiten. Alte Zukunftsevents und temporäre Claims stornieren; minimale Zielinitialisierung statt Replay historischer KS. Cold-Seek-Grenzen musikalischer Vorgeschichte bleiben benannt. |
| Mute/Solo | Nur zugelassene hörbare eigene neue Aufgaben schalten. Bei Mute eigene gehaltene technische Tasten sicher freigeben; andere physische Musikbesitzer nicht panisch löschen. Beim Wiederzulassen Zustand neu herstellen. |
| Kanal-/Profil-/Mappingwechsel | Altbesitz zuerst auf altem Kanal lösen, Konfigurationsgeneration ändern, Zielzustand unbekannt. Keine Offs für alte Tasten auf dem neuen Kanal. Stilwechsel darf ein Patchprofil nicht überschreiben. |
| Projektladung / mehrere Instanzen | Konkrete Zuordnung projektbezogen versioniert speichern, ungültige Zuordnung klar melden/Auto deaktivieren, P1-Festmodus erhalten. Keine gemeinsame mutable Patchstate-Singleton. |
| MERKEN / CUSTOM / ALTERNATIVE / ZURÜCK | Musikalisch wesentliche Funktion mit tatsächlicher Quelle/Dauer/Identität erhalten, technische Keynummern/Kanäle/Profile nicht als kompositorische Identität speichern. Gespeicherte Musik mit neuer Instrumentierung wiedergeben können. Technische Tasten nie aufnehmen. |
| LIVE | Bestehende musikalische Schnittstelle behalten. Optionalen Status „gewünscht/ausgesendet/fest/nicht verfügbar“ ergänzen, keine Audiothread-JSON-/Netzwerkarbeit. Remote-XYZ ändert keine Keynummern. Patchdateien nicht ungeprüft über Performance-Kommandos laden. |
| MIDI-Export | Gemeinsamen Performer einschließlich technischem Vorlauf und Offs benutzen, technische/ musikalische Events bewusst auf dasselbe tatsächliche Kanalziel serialisieren. Keine zusätzliche livefremde Vorrollverschiebung. Live/SMF einschließlich gleicher Ticks und Stop-Enden vergleichen. |

Keyswitches werden als normale MIDI-Tasten zum externen Instrument übertragen, die interne technische Identität ist im SMF nicht automatisch portabel. Exportmarker/Spurname können informieren, dürfen aber keinen anderen Ausgangskanal erzwingen. Umschalttasten bleiben beim späteren Transponieren eines kompletten DAW-Parts besonders zu beachten; das externe Hostformat macht sie nicht von selbst transpositionsfest.

## 7. CC und Lernen

Die ersten bestätigten Zuordnungen sind notenbasiert. Perspektivisch CC mit exakter Nummer und festen Werten/Bereichen pro Technik vorsehen. Keine erfundenen UACC-/CC32-Standards. Gegen die **tatsächlich** eingestellten Dynamik-/Expression-IDs sowie XYZ-MIDI-Eingangszuordnungen und benutzerdefiniertes Routing prüfen. Bei gleicher Ausgangs-Controller-ID auf einem Kanal dürfen Expression und Artikulation nicht abwechselnd denselben Wert überschreiben. Konflikt sichtbar ablehnen statt Bereiche musikalisch umzudeuten.

Eine gleiche Controller-Nummer am MIDI-Eingang und -Ausgang allein ist noch kein Konflikt. Erst eine tatsächliche Rückführung/konkurrierende Zuständigkeit ist relevant; keine pauschale Sperre bestehender Eingangszuordnungen einführen.

Artikulations-CCs sind von globalem Dynamik-/Expression-AUS, dessen Reset 127 und dessen Min/Max vollständig getrennt. CC1/11 bleiben ohne besondere Patchzuordnung ausschließlich bisherige musikalische Expression. Aufgenommene Swells nicht zusätzlich pauschal mit einer zweiten Standardwelle modulieren.

MIDI-Lernen übernimmt das P1-Bedienprinzip mit atomarer Übergabe, aber genau **eine absolute Taste** pro gewählter Artikulationszeile. Exklusiver Lernzweck, konkurrierendes Umfang-/Stich-Lernen beenden, keine Oktav-/Bereichskorrektur. Einfangen und optionales Thru der technischen Taste bewusst unterscheiden; beim Abbruch/Dialogschließen kein Keyswitch-Claim liegen lassen. Keine GUI-Listener oder Profil-Dateioperationen im Audiothread.

## 8. Kleine zusammenhängende Implementierungsschritte nach Hörprüfung

1. **Bestätigten Patchvertrag übernehmen.** Anwenderdaten aus Horns-Test auswerten, Unknown-Felder erhalten. Dieselbe Methodik für verwendete Trumpets/Low Brass; keine Übertragung allein wegen Libraryfamilie. Kleinste Zielmenge: feste Betriebsart plus bestätigtes Long/Kurz und gegebenenfalls vorhandenes Marcato. Geprüfte mitgelieferte Profile in der dokumentierten Priorität vorbereiten, ohne auf die spätere Vollabdeckung aller sechs Patches zu warten oder ungeprüfte Angaben zu ergänzen.
2. **Technische Identität, Besitz, Transport und Export gemeinsam.** Eventtyp, sicherer Ausgangskoordinator, begrenzter Zustand, Fallunterscheidung Vorlauf und Live-/Exportpfad sind eng gekoppelt. Eine halbe Migration, die KS als Musik oder CC exportiert, ist kein brauchbarer Zwischenstand. Synthetischer Patchadapter mit dokumentiertem Verhalten testet dies ohne Sample-Library.
3. **Kleine quellbezogene Blech-Anbindung und Konfiguration.** Vorhandene B01/B02/B03/B04-Kontraste, GUI-Dialog, versionierte Projekt-/Profilspeicherung und eine erste echte Patch-Hörabnahme zusammenführen. Keine übrigen Rollen oder Komponisten-Policies umstellen. Auto AUS muss exakt P1 liefern.
4. **Erst nach positiver Abnahme ausweiten.** Weitere tatsächlich verfügbare Funktionen/technische CCs, Streicher und Bass separat. Tremolo/Pizzicato/Con Sordino/Legato bleiben in dieser ersten Stufe nicht aktiviert. Keine vollständige Import-/Routingplattform im Voraus.

### Gezielte technische Abnahme der späteren Runtime

- Auto/Fest AUS: exakte ungefilterte MIDI-/CC-Regression gegen P1 852703c für elf Stile und CUSTOM, inklusive bereits akzeptierter Morphing-/RISS-/Wiedereinstiegskorrekturen.
- Auto EIN: vollständige Quellenzellen, Töne/Dauern/Velocity/CC unverändert, soweit keine separat begründete musikalische Artikulationsausgestaltung beauftragt ist. Zwölf Tonarten: nur Musik transponiert, KS bleibt dieselbe absolute Taste.
- KS außerhalb Musikregister, Mute/Solo, geteilte Kanäle, Keyboard/Drums, identische Tonhöhen, simultane Technikabsichten, Event-/Claimgrenzen und sichere Offs. Keine KS-Preview/-Motive/-Aktivitätsnoten.
- STOP/PLAY/Bypass/Seek/Loop/Projektladung/Mapping- und Kanalwechsel, Live-/SMF-Gleichheit einschließlich Swing und technischer Gleichzeitigkeit, mehrere unabhängige Plugininstanzen.
- 64/128 Samples, 44,1/48 kHz, statisch und schnelle XYZ-Fahrten; keine neuen Callback-Allokationen, Dateioperationen, Locks oder wiederholten Vollprüfungen. Vorbereitete unveränderliche Zuordnung mit vollständigem Gültigkeitsschlüssel.
- Tatsächliche Patch-Hörprüfung bewertet alte gehaltene Stimmen, Technikidentität und musikalische Ausgewogenheit; ein synthetischer MIDI-Test allein ist keine akustische Abnahme.

Umfassende Plattform-/Sanitizer-/Windows-Build-Prüfungen an einem später beauftragten zusammenhängenden Implementierungsmeilenstein, **nicht** für diesen vorbereitenden Auftrag.
