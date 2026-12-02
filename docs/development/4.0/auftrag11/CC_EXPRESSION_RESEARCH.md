# Auftrag 11 – Gemessene Forschungsgrundlage zur CC-Ausdrucksgestaltung

Stand: 2. Dezember 2026. Unveränderte Pluginreferenz `74e7db5` (Dokumentationsstand
`1dea57b`). Diese Ergänzung enthält Quellenprüfung, reproduzierbare MIDI-Messungen
und daraus begründete Modellanforderungen. **Noch keine Änderung der Ausdrucksautomatik.**
Der vollständige ursprüngliche Auftrag 11 liegt in diesem Arbeitsstand nicht vor;
seine übrigen Anforderungen dürfen nicht durch Annahmen ersetzt werden.

> Nachtrag: Dies ist der unveränderte Forschungsbefund des gesicherten
> Forschungscommits `5fbb591`. Inzwischen liegt [REQUEST.md](REQUEST.md) vollständig
> vor; Runtime-Umsetzung und neue Nachweise stehen in [README.md](README.md)
> und im Abschlussbericht `../IMPLEMENTATION_11.md`. Die folgenden Angaben
> „noch keine Änderung“ beschreiben ausschließlich den Forschungszeitpunkt.

## 1. Quellen und Verfügbarkeit

- [Sonuscore: Demos & MIDI Files](https://www.sonuscore.com/demos-and-midifiles/):
  neun unmittelbar herunterladbare Standard-MIDI-Dateien. Autoren laut dieser Seite:
  Benny Oschmann, Robin Hoffmann, Tilman Sillescu, Jochen Flach und Guillaume
  Cochard-Lemoine; Scheherazade ist ein Rimsky-Korsakov-Mockup von Tilman Sillescu.
- [LUX Orchestral Strings, Handbuch 1.1.0](https://manuals.sonuscore.com/lux-orchestral-strings.html),
  insbesondere Main Page, Subarticulation/Volume Curve und Ensemble Instrument:
  Herstellerbelegung CC1 = Dynamik/Modwheel, CC11 = Expression/Lautstärke.
  Modwheel kann außerdem Artikulationsmischungen beeinflussen; die eingestellte
  Volume Curve und Dynamikschichtbegrenzung verändern die Reaktion auf dieselben Werte.
- [LUX Orchestral Strings Elements](https://manuals.sonuscore.com/lux-orchestral-strings-elements.html)
  bestätigt diese Grundzuordnung für Agitato Feroce.
- [LUX Orchestral Brass, Handbuch 1.0](https://manuals.sonuscore.com/lux-orchestral-brass.html),
  Modulation and Expression: CC1 steuert Dynamik und Lautstärke, CC11 zusätzlich
  Lautstärke. Individuelle Modulations-/Artikulationseinstellungen bleiben möglich.
- [Spitfire Academy](https://www.spitfireaudio.com/pages/academy) führt über den
  MIDI-Link zur [Beginner’s Guide-Seite](https://www.spitfireaudio.com/pages/beginners-guide-to-composing).
  Dort ist das tatsächliche Archiv `back_to_school_getting_started_2023.mid.zip`
  frei verlinkt. Eine zusätzliche MIDI-Datei wurde daraus geprüft; Autor/konkrete
  Patchzustände sind durch diese Datei nicht gesichert. Nicht als angebliche
  Paul-Thomson-/Homay-Session ausgeben.
- [Spitfire: Dynamics, Vibrato, Expression](https://support.spitfireaudio.com/en/articles/11816091-what-is-the-difference-between-dynamics-vibrato-and-expression)
  bestätigt als Standard CC1 für Dynamikschichten und CC11 für Lautstärke;
  [Dynamics nach Artikulation](https://support.spitfireaudio.com/en/articles/11816104-how-to-control-dynamics-with-spitfire-audio-libraries)
  unterscheidet lange Artikulationen über Dynamik von standardmäßig velocity-gesteuerten
  kurzen Artikulationen. Ein externer Patch kann abweichend konfiguriert sein.
- [Sound on Sound, The Sampled Orchestra: Part 2](https://www.soundonsound.com/techniques/sampled-orchestra-part2)
  war als HTML lesbar. Die Trennung von dynamischer Klangfarbe und bloßer Lautstärke
  sowie handgeformte Bewegungen sind fachliche Bestätigung, **keine Zahlenquelle**.
- [Angegebenes YouTube-Video](https://www.youtube.com/watch?v=7Vxj4ghJHtY):
  hier weder Video noch verlässliche Transkription abrufbar; oEmbed-Zugriff blockiert.
  Daraus wurden keinerlei Werte, Kurven oder angeblich gesehene Aussagen abgeleitet.

Die Zuordnung ist damit **als Herstellerstandard** verifiziert. Konkrete NKI-/Plugin-
Zustände, benutzerdefinierte MIDI-Learn-Zuordnungen, DAW-Mixerautomation und Audio-
Renderings fehlen. Fremde Libraries in gemischten Arrangements erhalten ausdrücklich
keine geratene Zuordnung. Belegte LUX-Spuren und das zusätzliche Spitfire-Lernbeispiel
werden für konkrete Schlussfolgerungen getrennt betrachtet.

Die Original-MIDIs verbleiben im lokalen Analysecache, nicht im öffentlichen Git-
Repository. [Manifest](research/SOURCE_MIDI_MANIFEST.json) enthält URL, Dateiname,
Größe und SHA-256; die Spitfire-ZIP-Mitgliedsdatei ist ausdrücklich ausgewiesen.
Kein Import der fremden Kompositionen in das musikalische STROMSCORE-Vokabular.

## 2. Messverfahren und Grenzen

Werkzeug: [`analyze_cc_references.py`](../../../../scripts/analyze_cc_references.py),
`mido 1.3.3`. Tatsächlich gelesen: **10 Dateien, 226 Spur-/Kanal-Ziele, 18.492
Note-ons, 215.672 CC1- und 62.824 CC11-Ereignisse**. Auch reine Controller-/Notations-
Spuren sind im Rohinventar enthalten; Ready the Troops enthält beispielsweise
Notation und zusätzliche LUX-Ausführungsspuren. Deshalb keine pauschale Notendichte-
oder Qualitätsaussage aus den Gesamtzahlen.

1. Zielidentität ist **Datei + Spur + Kanal**, nicht nur Kanalnummer. Zahlreiche
   getrennte Instrumentenspuren verwenden jeweils Kanal 1.
2. Originale PPQ und vollständige globale Tempokarte werden verwendet. Sekunden
   werden integriert, nicht mit einem einzigen angenommenen Tempo berechnet.
3. MIDI-Controller sind zwischen Ereignissen gehaltene Werte (Zero-order Hold).
   Keine erfundene lineare Quellinterpolation; vor dem ersten Ereignis **unbekannt**.
   Fehlendes CC11 bleibt fehlend, auch wenn ein bestimmter Patch vermutlich 127
   initialisiert hätte. Eventhäufigkeit und tatsächliche Wertänderungen sind getrennt.
4. Quantile werden sowohl ereignisgewichtet als auch zeitgewichtet ermittelt;
   für Vergleiche vorrangig zeitgewichtet während belegter Notengates. Dicht
   exportierte Duplikate dürfen keinen vermeintlich typischen Dynamikwert erzeugen.
5. Für Noten-/Gatebezüge werden konservativ Tonhöhen unter MIDI 36 ausgeklammert.
   Das entfernt den auffälligen LUX-Keyswitchbereich, ist aber **keine vollständige
   Patch-Erkennung** und kann tiefe Nutznoten ausschließen. Rohzahlen und
   Ausschlusszahlen sind je Ziel erhalten. 17.227 Notenpaare verbleiben; keine
   verwaisten Note-offs oder offenen analysierten Notenpaare gefunden.
6. Gemessen sind MIDI-Gates, nicht akustische Klangdauern. CC64, Release-Samples,
   Lookahead, Patch-Latenz und Hall verlängern/verschieben den Klang möglicherweise.
   Insbesondere keine automatische CC64-Sustain-Interpretation fremder Patches.
7. Zusammenhangsgruppen entstehen mit maximal 0,5 Viertelnoten Gatepause; 0,25/0,5/1
   werden zusätzlich verglichen. Das sind **Analysegruppen, keine annotierten
   musikalischen Phrasen**. Überlappungen mit zwei geeigneten Noten sind Legato-
   Kandidaten, keine sichere Stimm-/Artikulationserkennung in polyphoner Musik.
8. Monotone Controllerläufe ab vier Einheiten werden mit Dauer, Amplitude und
   Gatebelegung protokolliert. Ein Lauf über Stille ist kein durchgehender Bogen
   eines klingenden Instruments. `gate_supported_fraction` verhindert diese Verwechslung.
9. CC1/CC11-Levelkorrelation ist zeitgewichtet über gemeinsame Gatebelegung.
   Zusätzlich wird die Änderungskorrelation auf einem 1/16-Viertelnoten-Raster
   für ±1 Viertelnote untersucht. Das Raster ist ausschließlich Analyseeinstellung;
   Korrelationsspitzen beweisen weder Kausalität noch eine feste expressive Verzögerung.

Wichtige Datenbereinigung: Scheherazade und A Hollywood Dream besitzen nach rund
71 bzw. 41 Sekunden Notenspanne noch etwa 1.915 bzw. 1.414 Sekunden leere Container-
Nachlaufzeit. Diese wurde **nicht** als musikalische Dauer ausgewertet. Das
Spitfire-Beispiel hat rund 42 Sekunden solchen Nachlauf. CC-Messungen während
Notengates bleiben davon unabhängig.

## 3. Tatsächlicher Dateibestand

| MIDI | Notenspanne in Sekunden¹ | CC1-Ereignisse | CC11-Ereignisse |
|---|---:|---:|---:|
| Defiance | 64,35 | 11.578 | 23.846 |
| Festive Spirit Strings | 96,95 | 46.673 | 22.771 |
| Starlight Over Riverbend | 142,85 | 10.251 | 6.859 |
| Dungeon Hunt | 65,97 | 1.717 | **0** |
| Scheherazade | 70,95 | 1.778 | **0** |
| Into the Light | 145,43 | 106.590 | 9.229 |
| Ready the Troops | 59,74 | 34.313 | **0** |
| Spitfire Getting Started | 46,85 | 859 | 119 |
| A Hollywood Dream | 41,20 | 1.833 | **0** |
| Agitato Feroce | 54,19 | 80 | **0** |

¹ Erste bis letzte analysierte Nutznotengrenze, einschließlich innerer Pausen.
Die Zahlen sind keine isolierten Audiolängen und nicht nach Stille bereinigte Summen.

## 4. Konkrete dynamische Unterschiede

Die folgenden Bereiche/Mediane beziehen sich auf CC während analysierter
Notengates, **nicht** auf einen Anteil an der akustischen Lautstärke.

| Datei / Spur | CC1 Min–Median–Max | CC11 Min–Median–Max | Befund |
|---|---|---|---|
| Into the Light / 5 LUX Violin 1 | 1–46–108 | 21–127–127 | großer Dynamikbogen; Expression oft oben |
| Into the Light / 12 LUX Double Bass A | 0–66–88 | 50–127–127 | eigenständige Bassentwicklung, kein pauschal starrer CC-Bass |
| Starlight / 71 LUX Violins 1 LONG | 0–52–127 | 0–77–127 | beide Controller gestalten deutlich |
| Starlight / 79 LUX Celli LONG | 0–16–27 | 3–75–116 | dunklere/sanftere Dynamikschicht bei erheblicher Expression-Bewegung |
| Defiance / 1 LUX Brass Horns a2 | 75–103–104 | 41–96–105 | kräftige, relativ stabile Dynamik; zusätzliche Lautstärkegestaltung |
| Defiance / 14 LUX Strings Basses | 31–85–107 | 127–127–127 | CC11 im Gate konstant, CC1 entwickelt sich |
| Spitfire / 1 Epic WW Long | 66–84–99 | 124–124–124 | wirklich vorhandenes konstantes CC11 |
| Spitfire / 7 Epic Strings Long 8ve | 18–89–127 | 48–122–127 | anderes Rollenverhalten innerhalb derselben Datei |

Damit ist weder „CC11 muss ständig schwanken“ noch „CC11 bleibt immer nahezu 127“
belegt. Die Funktionen sind trennbar und werden kontextabhängig kombiniert.
CC1=16 in einer LUX-Spur bedeutet keine universell definierte Pianissimo-Lautstärke.
Auch CC7, Velocity und Patch-Kurven können an der tatsächlichen Wirkung beteiligt sein.

### Start, Ziel, Ende und Übergänge

- Into the Light, Violin 1: CC1 vor Note-on im Median **57**, während des Gates
  zeitgewichtet **46**; CC11 vor Note-on im Median **127**. Ein musikalischer Einstieg
  muss nicht erst mit beiden Controllern von unten hochgefahren werden.
- Starlight, Violin 1 LONG: CC1 vor Note-on im Median **73,5**, CC11 **91,5**.
  Die anschließenden Bögen können steigen oder fallen; ein gemeinsames starres
  Attack-/Release-Schema pro Note erklärt die Datei nicht.
- Defiance, Celli: CC1 **nicht vorhanden**, CC11 während der analysierten Gates
  tatsächlich **127**. Das darf nicht als gemessene CC1-Stasis ergänzt werden.
- A Hollywood Dream: CC11 in der gesamten Datei **nicht vorhanden**. CC1 bei den
  Bässen bewegt sich während Gates zwischen **1 und 106**; eine Basstonrolle ist
  nicht automatisch ein Ausdrucks-Drone.

Konkrete beobachtete CC1-Läufe in Into the Light / Violin 1:
**0→47** von Viertelposition **18,81875 bis 27,90208** (10,693 s), anschließend
**47→17** bis **35,88542** (8,482 s); später **55→96** zwischen **57,46458 und
59,88542** (2,580 s). Das sind beobachtete monotone Teilverläufe, keine frei
gewählten Modellkurven. Gates und eventuelle innere Stille sind in den vollständigen
Diagrammen und der Unterstützungsspalte der CSV sichtbar.

### Geschwindigkeit, Notenlänge und Legato

Into the Light / Violin 1 besitzt bei aufeinanderfolgenden geänderten CC1-Werten
Median **16,12 Einheiten/s**, beim Bass **5,68**. Die Maxima enthalten auch schnelle
Grenz-/Rücksetzbewegungen; daraus folgt **kein allgemeines neues Geschwindigkeitslimit**.
`continuous_gate_change_units_per_second` trennt vollständig gatebelegte Übergänge.

Über den gesamten heterogenen Korpus liegt die aus fünf tatsächlichen Haltewerten
pro Note bestimmte CC1-Spannweite im Median bei **0** für Noten unter 0,5 Vierteln,
**1** für 0,5–2 Viertel, **12** für 2–8 und **39** für mindestens 8 Viertel.
Das ist beschreibend, kein erforderliches Minimum: lange Töne dürfen statisch und
kurze Töne akzentuiert sein. Keine erzwungene Controllerbewegung pro Note.

Into the Light / Violin 1 enthält **109 kurze paarweise Überlappungskandidaten**
bei 120 analysierten Noten; Starlight / Violin 1 LONG **48 bei 54**. Der Kurvenverlauf
setzt sich über viele Übergänge fort. Ein neuer überlappender Note-on ist keine
allgemeine Anweisung, CC11 abzusetzen und wieder anzufahren.

### Verhältnis CC1/CC11

Gategewichtete Levelkorrelation: Starlight / Violin 1 **0,859**, Into the Light /
Violin 1 **0,344**, Defiance / Horns a2 **0,119**. Die Änderungskorrelation ist
bei Starlight am stärksten ohne Verschiebung (**0,778**); bei Into the Light bleibt
sie trotz Lagsuche schwach (Maximum rund **0,122**). Bei konstantem CC11 ist die
Korrelation **undefiniert**, nicht null. Keine allgemeine Phasenverschiebung und
keine obligatorische Kopie von CC1 nach CC11 ableiten.

## 5. Abgleich mit der bestehenden Ausdrucksautomatik

Relevanter Code: `Source/MusicalExpression.h`, `ExpressionGesture::attack/target`,
`ExpressionChannel::approach`; `Source/ScoreEngine.h`, `noteOn`, `dynamicsCc`,
`freePhraseStep` und die getrennte CC-Abtastung im Dispatcher.

Bereits richtig: getrennte Controller, echte Noten-/Motiv-/Phrasenbezüge,
Ausgabekanalaggregation, Wertebereiche, unabhängige CC-Zeitpunkte, Szenenblende,
Abschaltreset und keine frei laufende periodische Welle. Diese Fähigkeiten erhalten.

Konkrete Einschränkungen des aktuellen mathematischen Modells:

- CC1 verwendet `0.66 + 0.18*velocityTerm + 0.045*energy` plus positiven Bogen/Farbe.
  Ohne spezielle Szenen-/Resetfälle beginnt der Zielbereich damit bereits bei
  etwa **84/127**. Die eigentliche Energie beeinflusst die Basis nur wenig.
  Das ist eine feste musikalische Modellannahme, nicht durch die Quellen belegt.
- CC11 liegt ohne Szenenblende für kurze Noten bei rund **116**, für normale lange
  Gesten ungefähr **113–120**, für melodische Gesten ungefähr **116–124**.
  Diese Werte gelten für 0–127-Ausgabebereiche; Szenenblenden und der einmalige
  Abschaltreset sind davon ausdrücklich ausgenommen.
- Die konkrete unveränderte Neutral-Ausgabe (40 Takte, XYZ .45/.8/.65, CC-Bereiche
  0–127, 100 BPM) liefert LF: CC1 **99–113**, CC11 **113–120**; GS: CC1 **101–123**,
  CC11 **116–124**. Das ist eine einzelne Enginefassung, kein vollständiger
  profilübergreifender oder niedrigintensiver Messnachweis.
- Ein positives Gate-Bogenprofil pro Akkord ist für gehaltene Harmonie nicht
  automatisch eine musikalische Phrase. `attack()` kann bei Verlängerungen die
  normierte Phase nachträglich verändern. Bereits feststehende Motiv-/Linienenden
  sind eine bessere Referenz; unbekannte neue Enden dürfen keinen erzwungenen
  Neubeginn auslösen. Hörbare Auswirkungen müssen später A/B geprüft werden.
- LB wird zunächst allein aufgrund des Ausgangs als `staticTone` behandelt.
  Die Daten zeigen dagegen auch lange Bassnoten mit eigenständigen großen Bögen.
  Ein echtes unabhängiges Pedal und eine entwickelte Bassphrase unterscheiden.

Das sind Ansatzpunkte innerhalb des bestehenden Ausdruckspfads; kein Anlass für
neue Harmonie-, Rollen-, Scheduler- oder Profilarchitektur.

## 6. Abgeleitetes mathematisches Modell – Vorschlag, noch keine Konstantenfreigabe

**Gemessen** sind die vorstehenden Quellenwerte. Die folgende Zerlegung ist eine
**eigene Modellableitung** und nicht als aus MIDI-Dateien identifizierte Formel auszugeben:

```text
D_r(t) = clamp( B_r(Energie, musikalische Absicht)
             + P_r(t; Phrasenziel)
             + A_r(t; Artikulation), 0, 1 )
E_r(t) = clamp( V_r(musikalischer Kontext)
             + Q_r(t; Phrasierung)
             + R_r(t; Artikulation), 0, 1 )
CC1  = L1  + (H1  - L1)  * D_r(t)
CC11 = L11 + (H11 - L11) * E_r(t)
```

- **Grunddynamik B:** ursprüngliche musikalische Energie, Rollenabsicht und Stilkontext;
  nicht DICHTE, nicht nur Note-on-Velocity, nicht eine neue globale Untergrenze von
  rund zwei Dritteln des Bereichs. Velocity langer Orchesterpatches steuert oft
  andere Details; bestehende Notenvelocity nicht ändern.
- **Phrase P/Q:** wenige begründete Stützpunkte an Einführung, Zielbewegung,
  Fortführung und Abschluss des tatsächlich geplanten Gedankens. Plateaus,
  einseitige Crescendi, ruhige Weiterführung und unterschiedlich große Bögen zulassen.
  Kein Bogen pro Akkord, keine identische Form und kein Zufallswackeln für alle Rollen.
- **Artikulation A/R:** kleinere, begrenzte Details, passend zum Instrumentmodell.
  Bei kurzen Figuren gegebenenfalls nur ein Kontextwert; kein erzwungener Mini-Swell.
  Bei Legato über den Note-on hinweg weiterführen; Abschluss nicht mit jedem Note-off.
- **Bereich:** Benutzer-L/H bleiben die verfügbare Hüllfläche. Stützpunktwerte dürfen
  deutlich unterschiedliche Teilbereiche nutzen. Nicht jede Phrase erreicht L oder H;
  weder globaler 127-Zwang noch pauschaler Verzicht auf kräftige hohe Werte.
- **CC11:** kann über eine Phrase konstant bleiben, eine eigenständige Lautstärkekorrektur
  ausführen oder eine ausdrücklich geplante Blende tragen. Kein automatisch
  phasenverschobenes CC1-Abbild. Szenenaufbau/-ende bleiben gesonderte vorhandene Absichten.

Weiche Interpolation zwischen Stützpunkten `(t_i,v_i)` beispielsweise durch eine
begrenzte kubische Hermite-Kurve mit `u=(t-t_i)/(t_{i+1}-t_i)`:

```text
v(u) = (2u³-3u²+1) v_i + (u³-2u²+u) Δt m_i
     + (-2u³+3u²) v_{i+1} + (u³-u²) Δt m_{i+1}
```

Tangenten bei Richtungswechseln begrenzen und Überschwingen vermeiden. Bestehenden
Wert und gegebenenfalls Steigung beim Übergang übernehmen. Nullsteigungen nur dort,
wo Plateau oder musikalische Zäsur beabsichtigt sind. Diese mathematische Form ist
**ein Implementierungsvorschlag**, kein angeblich in den Dateien gespeicherter Kurventyp.
MIDI selbst enthält nur die gemessenen 7-Bit-Stützereignisse.

Neue Amplituden-, Energie- und Geschwindigkeitskonstanten erst im Zusammenhang mit
Auftrag 11 festlegen, anhand vollständiger gerenderter Kurven prüfen und als eigene
Defaults kenntlich machen. Weder Quellen-Min/Max noch Ereignisrate blind übernehmen.
Unveränderte Harmonie, Noten, Notenlängen, Velocity, Dichte, Rollenkoordination,
Instrumentengrenzen und individuelle Controllerzuordnungen sind die Vergleichsbasis.

## 7. Prüfbasis für die anschließende Umsetzung

- CC1/CC11 jeweils vollständig über ruhige, kräftige, lange, kurze, statische und
  überlappende Gedanken darstellen; Quelle und Enginekurve nicht nur durch Min/Max
  oder Zahl gesendeter CCs bewerten.
- Tiefe/hohe Energie bei jeweils geringer/hoher DICHTE; Dynamik nicht unabsichtlich
  aus der Ereignisdichte ableiten. Begrenzte Benutzerbereiche und getrennte/gleiche
  Ausgabekanäle sowie individuelle Controller-Abschaltung prüfen.
- Keine Note-on-getriebene Wiederholung derselben Fadeform; bei Legato und
  Akkordbindung keine unbeabsichtigten Einbrüche. Bewusst statische Pedale zulassen.
- Note-/Harmonie-/Rollenregression bei CC an/aus, konsistente Live-/Export-CCs,
  Blockgrößen, Seek/Loop, gestoppter Transport und einmaliger Abschaltreset erhalten.
- Keine neue GUI, keine neue Kompositionsfunktion und kein separater Testbuild.
  Musikalische Güte bleibt ohne zugehörige externe Patches/Audiowiedergabe vorläufig.

## 8. Ergebnisse, Nachweise und Reproduktion

- [Vollständige Kurven als PDF](research/REFERENCE_CC_CURVES.pdf): zehn tatsächliche
  Referenzspuren plus unveränderte Engineausgabe. SVGs liegen einzeln daneben;
  identische CC-Wiederholungen sind nur für die Zeichnung verlustfrei zusammengefasst.
- [Korpusmessungen](research/CORPUS_ANALYSIS.json),
  [ausgewählte Rollen inklusive Zeitversatzanalyse](research/SELECTED_TRACKS.json),
  [konkrete gemessene Gate-/CC-Beispiele](research/MEASURED_EXAMPLES.json),
  [Notenlängenvergleich](research/NOTE_LENGTH_BINS.json),
  [Controllerereignisse ausgewählter Spuren](research/SELECTED_CC.csv.gz),
  [monotone Läufe](research/MONOTONE_RUNS.csv), [Gategruppen](research/GATE_GROUPS.csv).
- [Sieben gezielte Analysetests](research/ANALYZER_TESTS.txt) bestanden: unbekannte
  Werte/fehlendes CC11, unabhängige Ziele trotz gleichen Kanals, Tempowechsel und
  Note-on Velocity 0, Reihenfolge am gleichen Tick, Container-Nachlauf,
  Überlappungs-/Keyswitchfilter und gemessene Änderungsraten.
- Die Untersuchung verändert `Source/`, Kataloge, GUI und musikalisches Verhalten
  nicht. Kein Pluginbuild, kein Windows-/Sanitizer-Zyklus für diese Ergänzung.

```sh
python3 -m pip install --target /tmp/ccstudy-tools mido==1.3.3
# Originaldateien anhand SOURCE_MIDI_MANIFEST.json in einen lokalen Ordner laden.
PYTHONPATH=/tmp/ccstudy-tools python3 Tests/CcReferenceAnalysisTests.py
PYTHONPATH=/tmp/ccstudy-tools python3 scripts/analyze_cc_references.py --input /pfad/zu/midis --output /tmp/ccstudy-results
# Matplotlib 3.10.8 für die vorliegenden Abbildungen; anderes Ausgabeziel möglich.
MPLCONFIGDIR=/tmp/ccstudy-mpl PYTHONPATH=/tmp/ccstudy-tools python3 scripts/plot_cc_reference_study.py --analysis /tmp/ccstudy-results --output /tmp/ccstudy-figures
```

Der aus 09/10 erhaltene Engine-Probeaufruf `expression09_probe 512 1 0 0` lieferte
zusätzlich die dargestellte unveränderte Neutral-Referenz. Keine Fremd-MIDI-Noten
in den Generator übernommen. Der vollständige ursprüngliche Auftrag 11 muss vor
seinem Gesamtabschluss ergänzt werden; diese Forschungsgrundlage ersetzt ihn nicht.
