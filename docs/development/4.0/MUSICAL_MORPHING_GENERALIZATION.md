# Musical Morphing: gemeinsame Architektur und Entwicklungsplan

5. Dezember 2026. **Analyse und Planung**, keine neue Produktimplementierung. Quellbasis `3c1ced0`, Dokumentationsstand `109c052`. Die [positive praktische Hörabnahme](ACCEPTED_REFERENCE_3c1ced0.md) wird uneingeschränkt als musikalische Referenz übernommen. V9 und Cachefix bleiben Grundlage, V11 ausgeschlossen. Das offizielle Release 4.0 bleibt unverändert.

## Empfehlung

Den vorhandenen gemeinsamen Performer beibehalten und **musikalische Übergangsfamilien als kleine validierte Datenbeschreibung** ergänzen. Materialfakten und räumliche Nachbarschaften lassen sich weitgehend ableiten. Die musikalische Bedeutung einer Zwischenfarbe, eines neuen Basseinsatzes oder einer weitergeführten Sequenz muss dagegen entweder durch eine bereits geprüfte Familie oder eine ausdrückliche Quellenangabe gedeckt sein.

Aus der derzeitigen `BarryMorph`-Projektion wird schrittweise eine datengetriebene gemeinsame Interpretation. Kein zweiter Generator, kein allgemeines Morphing-Framework, keine Mischung fertiger MIDI-Ströme, keine neue Zeitbasis und kein zusätzlicher Regler. Die vorhandenen Harmonien, Figuren und Stilpräferenzen bleiben die musikalische Substanz. Unterschiedliche Stile brauchen unterschiedliche Daten und Präferenzen, keine eigenen Übergangsengines.

Die erste Umsetzung soll **die bereits abgenommenen Beziehungen ohne hörbare Änderung aus den ID-Verzweigungen herauslösen**, danach ihre XY-Erreichbarkeit von UNRUHE unabhängig machen. Erst anschließend weitere Barry-Familien und strukturell andere Stile hinzufügen.

## 1. Was der tatsächliche Code bereits leistet

| Vorhandener Mechanismus | Wiederverwenden | Grenze der jetzigen Umsetzung |
|---|---|---|
| `BarryMorphAdapter.h`: `updateBarryMorph`, `morphVoicing`, `morphBassStep` | Eine gemeinsame wirksame Harmonie, gehörte Lage, Farbtonbewegung, Bass-Eintritt und dieselben physischen Besitzer | Drei ID-Paare, fixe Projektionsfarben/-rhythmen, 4/4-/Barry-Zugang, Z-abhängige Korridorauswahl. Noch keine allgemeine Materialbeschreibung. |
| `HarmonyTypes.h`, `HarmonyRuntime.h`, `data/harmony/` | Stabile IDs, exakte Akkordintervalle, Bass, Dauern, Herkunft, tonaler Kontext, explizite Lagen und gehaltene Stimmen; vorhandene Profil-Overrides | `Wendung` allein enthält nicht alle Komponenten-, Sequenz- und Quellenabsichten. Der Originalkatalog allein enthält nicht die wirksamen V9-Profilkoordinaten. |
| `CompositionCore.h::planHarmony/leadEntry/harmonicFieldEntry`, `VoiceLeading.h::lead/VoiceBinding` | Lage, gemeinsame physische Töne, Register, harmonisch begründeter Eintritt statt Slotkopie | Eine günstige Stimmführung ist noch keine Erlaubnis für einen zusätzlichen Akkord oder eine beabsichtigte Fremdtonlinie. |
| `ScoreEngine.h::prepareAt/nextOnset/noteOn/removeActive` | Vorhandener Wechseltermin, 960-PPQ-Dispatcher, Notenfreigabe, Ownership und tatsächliche Ausgabe | Keine weitere Planung erst bei einem zufällig passenden Anschlag. Alte Claims erst bei spielbarer Übernahme versetzen oder beenden. |
| `SequencePlan.h::SequenceUse`, `MusicalTransition.h::transitionOrigin`, `SequenceAdapter.h::sequenceFits/selectSequence` | Vollständige Ton-/Rhythmuszyklen, eigenständige Phase, geeigneter Eintritt, Register-/Kontextprüfung | `transitionBoundary(..., urgent=false)` kann bis zu zwei Takte Zellende abwarten. Das darf nicht unbesehen zum Zeitgeber aktiver XY-Eingriffe bei „nächster Schlag“ werden. |
| `LayerPlan.h`, `LayerAdapter.h::layerFits/layerOwns/layerGroupAllows` | Komponenten, Pedale, Gruppen, Quellenfunktionen A/T/V/F/U, aktuelle Rollenverantwortung | Der Prototyp überspringt Layer-/Pedalbesitzer bei seiner generischen Vordergrundanpassung. Diese Grenze darf beim Übertragen nicht durch eine globale Akkordtonkorrektur ersetzt werden. |
| `CustomIdentity`, `CustomIdentityAdapter`, `CustomStyleLibrary` | Tatsächlich gespeicherte Harmonie, Motive, Quellenreferenzen, portable Identität, Feldgeometrie, Veröffentlichung außerhalb des Audiothreads | `nearest()` wählt derzeit einen Favoriten. Der neue isolierte Taktbass ist noch nicht als vollständige portable Figurenquelle beschrieben. Ein Quellen-ID-Verweis allein konserviert eine Zwischeninterpretation nicht vollständig. |

**AUTO ist der Normalpfad.** Für Fläche, Bass und AR wird jeweils der bereits zuständige Verbraucher benutzt. Der Übergangsplan darf eine wirksame Eigenschaft anfordern, nicht neben dem bestehenden Verbraucher einen zweiten Notenproduzenten starten. Die vorhandenen manuellen Muster/Tempi, Follow, Mute/Solo, Instrumentenbereiche, DICHTE sowie ALTERNATIVE/ZURÜCK/HARMONIE HALTEN behalten Vorrang und Bedeutung. Keine neue Geschwindigkeits-, Velocity-, CC- oder Aktivitätsquote als Ersatz für musikalische Entwicklung.

## 2. Tatsächlicher Datenbefund und Übertragbarkeit

Eine reproduzierbare [statische Prüfung](morph-generalization/analyze.py) untersucht alle acht aktuellen Profilansichten mit ihren tatsächlichen Overrides. Grundlage sind **403 Katalogdefinitionen und 66 Akkordtypen**. Sie berechnet zusätzlich auf das Einheitsquadrat beschnittene XY-Voronoi-Nachbarschaften mit der bestehenden relativen XY-Achsengewichtung. Gleiche XY-Anker werden nur geometrisch gruppiert; ihre unterschiedlichen musikalischen Materialien bleiben getrennt.

| Profil | Vorlagen im Auswahlpool | Verschiedene XY-Orte | Geometrische Nachbarkanten | Deklarierte Harmonieperioden in Takten |
|---|---:|---:|---:|---|
| Neutral | 48 | 43 | 110 | 8 |
| Barry | 46 | 45 | 111 | 8 |
| Herrmann | 54 | 43 | 101 | 8 |
| Williams | 49 | 43 | 107 | 8 |
| Morricone | 14 | 13 | 26 | 8 |
| Dark Synth | 94 | 67 | 173 | 3, 8, 12, 14, 16, 20, 24, 32 |
| Goldsmith | 63 | 48 | 122 | 2, 4, 5, 6, 8, 10 |
| 80s Pop-Rock | 39 | 39 | 98 | 8 |

Diese Geometrie ist eine **Analyse von Kandidaten, keine implementierte neue Auswahl**. Alle geometrischen Orte sind verbunden; daraus folgt keine musikalische Morphbarkeit jeder Kante. Kanten zwischen Ortsgruppen können mehrere Materialpaare enthalten. Daher sind Kanten- und Materialpaarzahlen nicht austauschbar.

Die konservative Zusatzprüfung gleicher Perioden und deckungsgleicher Grundton-/Bassfelder findet unter den geometrischen Nachbarn nur vier einfache Ein-Farbstimmen-Kandidaten: zwei bei Barry, einen bei Herrmann und einen bei Dark Synth. Das ist **keine Obergrenze des Verfahrens** und keine Freigabe: Die Prüfung verwendet definierte Grundakkorde bei Z=0, noch keine vollständigen Layer-/Figurenkontexte. Für andere Verläufe sind lokale Feldzuordnung, Rhythmus, Register und regulärer Übergang geeigneter als eine ganze achtaktige Farbkurve.

### Drei entscheidende Gegenbeispiele

1. **Die abgenommene Beziehung H02↔H07 ist kein unmittelbares XY-Voronoi-Nachbarpaar** des gesamten Barry-Pools. Auch H10↔H26 ist dort keine direkte Kante. Eine reine Voronoi-/Nearest-Neighbor-Lösung würde den praktischen Erfolg nicht erhalten. Benötigt werden geometrisch vorgeschlagene Nachbarschaften **plus musikalisch freigegebene Familienbeziehungen**, die über mehrere Zellen reichen dürfen. Keine harte geometrische Ausschlussliste. Die vorhandene CUSTOM-Geometrie benutzt heute ungewichtete XY-Abstände; persönliche Feldadressen werden nicht beiläufig auf die 0.7-Y-Metrik der Stilprüfung umgestellt. Die gemeinsame Übergangsfamilie kann die jeweils vorhandene Feldgeometrie verwenden. H22 muss an seinem eigenen Anker weiterhin erreichbar bleiben; eine Familienroute darf kein neues Beibehaltungsrecht gegen deutliche Benutzereingriffe erhalten.
2. **Herrmann 70051 und 70053 besitzen denselben unteren Mollakkord, aber verschiedene obere Komponenten.** Die tatsächlichen Bindungen enthalten einmal Oberwurzel 6 mit Tönen 78/81/85, einmal Oberwurzel 11 mit 71/74/78. Sie als „dieselbe Harmonie“ zu behandeln wäre falsch. Komponenten, Register und Synchronität gehören zur Materialbeschreibung.
3. **Dark Synth 60017 und 60018 besitzen dieselben Tonklassen, aber unterschiedliche ausdrücklich gehaltene Lagen.** `[-12,-9,-5]` und `[-12,-5,3]` sind keine identische musikalische Identität. Eine reine PC-Maske genügt weder für Lagenübergänge noch für Hypnose/Sequenzidentität.

Vollständige Fakten und Gegenbeispiele: [vollständige JSON-Prüfung im ZIP](morph-generalization/STRUCTURAL_AUDIT.zip) und [lesbare Zusammenfassung](morph-generalization/STRUCTURAL_SUMMARY.json). Die Hypothesen sind dort ausdrücklich nicht musikalisch freigegeben. Keine MIDI-Neurenderings oder Engine-Tests werden aus dieser Datenanalyse behauptet.

## 3. Automatisch ableitbar – und was eine kompositorische Angabe braucht

| Automatisch aus wirksamen Daten ableitbar | Ergänzende Angabe tatsächlich erforderlich |
|---|---|
| Tonklassen, Grund-/Slash-Bass, zeitliche Akkordfelder, Gesamtperiode, gemeinsame/verschiedene Töne und mögliche Halbtonwege | Ob eine Zwischenfarbe musikalisch beabsichtigt ist; erlaubter Zwischenklang und Richtung/Auflösung. Ein rechnerischer Halbtonmittelwert ist keine Akkorddefinition. |
| Explizite Tonlage, gehaltene Töne und deren gültige Zeitbereiche; aktuelle Komponenten/Pedale aus den Bindungen | Ob eine Linie verpflichtend exakt, nur bevorzugt gemeinsam oder unabhängig weitergeführt werden soll, soweit dies nicht schon in der Quelle steht. Keine globale neue Schutzschicht. |
| Rhythmus-Einsätze, Dauern, Pausen, metrische Akzente und vollständiger Ton-/Rhythmuszyklus einer Quelle | Zugehörigkeit zu einer geordneten Artikulationsfamilie, falls nicht eindeutig vorhanden; geeignete Eintrittsartikulation; ob Phase, Kontur oder exakte Gestalt identitätsprägend ist. |
| Stock-Rezepte und tatsächlich benutzte Layer-/Sequenz-/Motivreferenzen | Ein Rezept mit zwei Bassnamen definiert noch keine sinnvolle mittlere Figur. „Gehalten → Taktakzent → Halbe“ ist eine geprüfte Familie, keine allgemeine Sortierung nach Notenzahl. |
| Bestehender Tonvorrat, Quellenfunktionen A/T/V/F/U, explizite Auflösung und Freigabe | Fehlende Fremdton-/Pedalabsicht oder uneindeutiger Modus. Aus einer Aufnahme oder einer PC-Vereinigung darf keine pauschale Dissonanzautorisierung entstehen. |
| Geometrische Nachbarn, gleiche XY-Orte, Profilansichten, Herkunft und Inhaltsfingerabdrücke | Freigegebene nichtlokale Familienbeziehungen und stilistische Präferenzen. Ein hoher Auswahlwert beweist keinen kompositorischen Übergang. |

Zur Laufzeit bleiben tatsächliche Benutzerregister, Polyphonie, Notenbesitz und verfügbarer Restzeitraum zu prüfen. Statische Ableitung kann das nicht ersetzen. Ein unverändert gehaltener Ton ist nur dann ein tatsächlicher gemeinsamer Ton, wenn seine **gespielte MIDI-Höhe**, nicht nur seine Tonklasse, passen kann.

Ein importierter MIDI-Satz liefert Tonhöhen, Zeiten und häufig Stimmenzugehörigkeit. Er liefert nicht zuverlässig Akkordfunktionen, beabsichtigte Dissonanzen, tonales Zentrum oder eine eindeutige Segment-/Phrasenstruktur. Mehrdeutiges wird als Vorschlag markiert. Normale Wiedergabe und regulärer Übergang bleiben möglich, auch wenn keine zusätzliche Morphingabsicht belegt ist.

## 4. Kleine gemeinsame Datenarchitektur

Es reichen drei Bausteine; Namen sind Arbeitstitel, keine neue Plattform:

1. **Abgeleitete Materialfakten.** Eine unveränderliche Sicht auf vorhandene Quellen: tatsächliche Harmonie einschließlich Komponenten, lokale Lagen/Bindungen, Perioden, Rolle/Figur und Quellenabsichten. Referenzen statt kopierter Zweitkataloge. Für Kataloge zur Erstellungszeit generieren; für CUSTOM beim bestehenden Nicht-Audio-Publizieren des Feldes aufbauen.
2. **Übergangsfamilie.** Ein kleiner deklarativer Datensatz: musikalische Voraussetzungen, erlaubte Ziel-/Zwischenzustände, betroffene AUTO-Eigenschaften, geeigneter Eintritt und konkrete Quellenherkunft. Die Daten dürfen IDs referenzieren; der C++-Algorithmus darf daraus keine Kette individueller `if (id == ...)` machen. Familien können über relative Akkord-/Bass-/Figurbeziehungen mehrere Materialien erfassen. Explizite Beziehungen ergänzen den automatisch ermittelten Kandidatenbestand.
3. **Die vorhandene wirksame Projektion.** `BarryMorph` schrittweise ersetzen, nicht daneben stehen lassen. Ein Familienverweis, aktuelle räumliche Absicht und die bereits benötigten rollenbezogenen Eintrittsangaben genügen. Gemeinsame Harmonie und bestehende Performer bleiben maßgeblich. Keine neue Szene, zweite Aufführungsuhr, globale Zellwarteschlange oder zweite Ownership-Tabelle.

Ein möglicher erster Datenort ist `data/harmony/transitions.json` mit einer Erweiterung des vorhandenen Validierungs-/Generierungspfads. **In diesem Auftrag noch nicht angelegt.** Der Datensatz enthält Familien, Anwendungen und Herkunft; der erzeugte Laufzeitindex enthält nur vorgeprüfte Referenzen. Keine Dateioperation, JSON-Auswertung, unbeschränkte Paarbildung oder Heap-Allokation im Audiothread. Laufzeitbedarf aus den tatsächlich erzeugten Nachbarschaften dimensionieren, nicht durch eine neue willkürliche Kataloghöchstzahl begrenzen.

### Wiederverwendbare Übergangstypen

| Typ | Zulässige musikalische Operation | Bereits geeignete Grundlage |
|---|---|---|
| Geführte Farbstimme | Autorisierte Akkordzustände mit gleichbleibendem harmonischem Feld; gemeinsame Töne halten, einzelne Stimme gerichtet führen | Abgenommen H01/MinMaj7 → Min7 → H02/Min6. Relative Intervalle, keine fest programmierten D-Tonhöhen. |
| Artikulationsentwicklung | Vollständige geeignete Bass-/Begleitfiguren schrittweise übernehmen; passender erster Anschlag am Termin | Abgenommen H02↔H07; vorhandene metrische Figuren und Eintrittslogik. Kein nachträgliches Ausdünnen einer melodischen Basszelle. |
| Lage/Register/Bindung | Tatsächlich gemeinsame Höhen erhalten, übrige Stimmen führen; charakteristische Zielintervalle respektieren | `voiceleading::lead`, `VoiceBinding`, vorhandene Morricone-Übergangsgrammatik. Nicht jede weitere Öffnung ist eine Qualitätssteigerung. |
| Figuren-/Texturübergabe | Neue vollständige Figur oder Rollenfunktion in derselben Harmonie übernehmen, kompatible Phase fortführen | `SequenceUse`, Layer-Gruppen, vorhandene Motiv-/AR-Fenster und Materialübergaben. Keine automatische Sperre bei bereits aktivem Bass/KF. |
| Regulärer harmonischer Übergang | Bisherigen guten Zielwechsel mit gemeinsamem Kontext ausführen | Abgenommen H10↔H26. Auch künftig ein vollwertiges Ergebnis, keine gescheiterte Morphingprüfung. |

Die Familien dürfen als koordiniertes Ergebnis mehrere Eigenschaften ändern, jedoch auf **einer** gültigen harmonischen Grundlage. Beispielsweise erst Bewegung im Bass übernehmen und später den vollständigen Zielverlauf, wie bereits gehört. Keine voneinander unabhängigen Farb-, Bass- und Texturwürfe.

### Definition der ersten beiden Familien

* Farbtonfamilie: stabiler Moll-Dreiklang, gleicher Bass; erlaubte Farben durch relative Intervalle 11 → 10 → 9. Die Zwischenfarbe ist ausdrücklich gedeckt. Der Rhythmus des harmonischen Feldes bleibt erhalten; Umkehr derselben Familie ist möglich. Der konkrete Anwendungsfall H01/H02 und die H26-Herkunft gehören in Daten/Provenienz, nicht in unterschiedliche Renderer.
* Artikulationsfamilie: geeigneter konstanter Bassbezug; gehalten → geprüfter Taktakzent → geprüfte Halbe, mit den bereits abgenommenen relativen Stufen. Eintritt gegebenenfalls als zulässiger Teil bis zum nächsten metrischen Puls, anschließend die vollständige Figur. Zunächst die geprüfte 4/4-Fassung übernehmen; 3/8, 5/8 und 7/8 brauchen ausdrücklich musikalisch passende Familien statt einer numerischen Umbenennung von „Halbe“ in „halber Takt“.
* Die Beziehung der H02-Stasis zum ersten tonikalen Feld und späteren Verlauf von H07 ist eine deklarierte harmonische Zuordnung. Daraus keine allgemeine Übernahme des alten Slotindexes oder beliebige Normalisierung ungleich langer Wendungen ableiten.

## 5. UNRUHE unabhängig halten

Der Prototyp prüft die Segmententfernung mit `xy + .64*ez²` und vergleicht sie anschließend mit anderen 3-D-Ankern. Es gibt keinen simplen Schalter „Z muss positiv sein“, aber eine **indirekte räumliche Z-Abhängigkeit**. Diese lässt Teile der Brücke bei Z=0 verschwinden. Vorhandene Karte, nur X/Y 0–50 %, je 2.601 Punkte:

| UNRUHE | Farbkorridor | Basskorridor | Reguläre Auswahl |
|---:|---:|---:|---:|
| 0 % | 328 | 31 | 2.242 |
| 20 % | 406 | 465 | 1.730 |
| 30 % | 414 | 636 | 1.551 |
| 60 % | 0 | 0 | 2.601 |
| 100 % | 0 | 0 | 2.601 |

Das sind **Zugangspunkte des Prototyps, keine klingenden Noten oder Qualitätsquoten**. Die positive Hörabnahme bleibt gültig. Die Zahlen begründen aber, weshalb ein bloßes Übertragen derselben Korridorformel auf alle Stile das neue Ziel nicht erfüllen würde.

Für die Verallgemeinerung trennen:

- **XY-Richtung und räumliche Annäherung** bestimmen die Nachbarschaft und den Anteil einer zulässigen musikalischen Eigenschaft. Erreichbarkeit einer geeigneten Brücke benötigt keinen positiven Z-Wert und keine Nähe zum Z-Anker eines anderen Materials.
- **UNRUHE** gestaltet weiterhin ihre vorhandenen Parameter, Quellenpräferenzen, harmonischen Farben, Dissonanz-/Figurentscheidungen. Die vorhandene XYZ-Materialwahl wird nicht pauschal in reine XY-Wahl umgeschrieben. Ein wirklich oktatonisches Objekt oder eine ausdrücklich gebundene Dissonanz bleibt inhaltlich zu prüfen.
- **Harmonische Eignung** wird anhand der tatsächlich bei diesem Z wirksamen Akkorde, Tonvorräte und Komponenten geprüft. Beispielsweise kann flexible Färbung `Min` ab Z=.45 zu `MinMaj7` und ab .75 zu `MinMaj9` machen. Eine nur für den Rohdreiklang geprüfte Zuordnung darf das nicht ignorieren.
- Ist eine konkrete Farbzwischenstufe bei einem Kontext ungeeignet, bleibt eine andere passende Eigenschaft oder der vorhandene reguläre Übergang verfügbar. **Kein pauschales Abschalten organischer XY-Reaktion bei Z=0 oder Z=100.** Keine pauschale Entschärfung sämtlicher Profile als Gegenmaßnahme.

Nicht nur den Korridor prüfen: `SequenceAdapter.h::selectSequence()` behandelt `source.domains` und für Y/Z zusätzlich `rhythmDomains` heute als harte Auswahlbedingungen. Einzelne vorhandene Sequenzen haben dort positive Z-Untergrenzen. Ein gemeinsamer Morphingadapter allein macht diese Quellen daher noch nicht bei Z=0 erreichbar. Bei der jeweiligen Figurenanbindung unterscheiden: tatsächliche musikalische Eignung (Harmonie, Quellenfunktionen, vollständige Figur, Register) bleibt verbindlich; eine lediglich stilistische UNRUHE-Präferenz darf keine allgemeine Voraussetzung für organische XY-Entwicklung werden. Dafür die vorhandenen Quellen gezielt klassifizieren, nicht sämtliche Domains pauschal entfernen.

Für Z=0 entsteht damit keine neue „Ruhepflicht“ und keine Dichtequote. Organische Wirkung kann durch gemeinsame Töne, Register, eine passende Bassartikulation und Textur entstehen, ohne Rauheit oder hohe Ereignisdichte zu verlangen. Nicht jede Pixelbewegung muss einen neuen Ton erzeugen; der gewählte musikalisch relevante Weg muss innerhalb des Wechselrasters tatsächlich gestaltbar sein.

## 6. Ausführung ohne neue Verzögerungen oder Aussetzer

1. Am bestehenden Wechseltermin die **letzte aktuelle Absicht** und wirksame Quellen erfassen. Keine neue Hysterese, kein Richtungs-Geschwindigkeitsschwellwert und kein nachlaufender Überblendtimer. Dieselbe Positionsfunktion erlaubt langsam Zwischenzustände; ein Sprung über sie hinweg erreicht direkt das Ziel.
2. Passende Familie, Zielharmonie und AUTO-Ausgestaltung gemeinsam bestimmen. Aktive Benutzersteuerung darf nicht hinter der `.5`-Beibehaltungsprüfung für ganze Wendungen verschwinden, wenn nur die Ausgestaltung wechselt. Autonome Entwicklung bleibt ein eigener bestehender Anlass; keine neue Beibehaltungssperre bis zum Ende einer Familie.
3. Konkrete Noten/Figuren und rollenbezogene Eintrittspositionen mit den bestehenden Registern, Restzeiten, Gruppenzusammenhängen, Pedalen und Vordergrundfenstern prüfen. Eine **geplante** oder nur mögliche Quelle reserviert keine stumme Rolle.
4. Passende physische gemeinsame Claims weiterführen. Wirklich ersetzte Claims erst mit der spielbaren Übernahme beenden; kurze notierte Pausen als solche erfassen. Unabhängige Pedale und beabsichtigte F/U-Töne nicht in nächste Akkordtöne umdeuten. Fehlende passende Registerlage ist kein Anlass, sämtliche anderen Rollen abzustellen.
5. Vorhandenen `render`-/Sequenz-/Layer-Verbraucher und Dispatcher benutzen. Bei neuem Rhythmus einen geeigneten Eintritt am Termin wählen; unveränderte Figuren behalten ihre Phase. Nicht auf das kleinste gemeinsame Vielfache mehrerer Zyklen warten und keine unabhängigen Zyklen taktweise zurücksetzen.
6. UI, MIDI-Export, Vorhören und LIVE erhalten dieselbe wirksame Interpretation. Die Ausdrucksautomatik folgt den tatsächlichen Gesten; keine zweite konkurrierende CC-Kurve als „Crossfade“.

Die Ablehnung einer einzelnen Farbstufe darf nicht den gesamten Benutzereingriff verwerfen. Ein begründetes neues Nachbarziel wird dann mit der vorhandenen harmonischen Eintrittslogik tatsächlich umgesetzt; eine erneute Auswahlprüfung mit anschließendem pauschalem Beibehalten wäre keine Lösung. Bei gleichbleibendem harmonischem Material müssen die zulässigen AUTO-Eigenschaften die neue Absicht tragen können. Daraus folgt kein Zufallswechsel für jede minimale Pixelbewegung.

**Kein zusätzlicher Sicherheits- oder Kompensationsapparat:** normale gemeinsame Stimmführung und regulärer Materialwechsel sind die vorhandenen Alternativen. Wo eine neue Familie keinen nachweisbaren musikalischen Vorteil besitzt, wird sie nicht aktiviert.

## 7. Konkrete weitere Barry-Nachbarschaften

Diese Auswahl bezeichnet **künftige Hörversuche**, keine jetzt freigegebenen neuen Beziehungen. Alle Fakten beziehen sich auf die tatsächlichen Akkorde und V9-Koordinaten, nicht auf die Vorlagennamen allein.

| Beziehung | Konkreter Befund | Kleinster sinnvoller Versuch |
|---|---|---|
| H10/30010 ↔ H36/30036 | Gleicher Bass-/Grundtonverlauf `i(4)–iv(2)–i(2)`; letzte zwei Takte Moll gegen Dur, `0/3/7 ↔ 0/4/7`. Keine direkte geometrische Kante. | Bereits passende Stimmführung plus ausdrücklich zugelassene Terzumfärbung im Schlussfeld; vorherige Felder erhalten. Nicht bei jeder Bewegung vorzeitig die Schlussterz über die ganze Wendung legen. |
| H03/30003 ↔ H04/30004 | Statische Tonika mit gleichem Bass; Dur-add9 `[0,2,4,7]` gegen Maj7 `[0,4,7,11]`. Tatsächliche XY-Nachbarn. | D/Gemeinsamtöne halten; Wechsel None↔Septime musikalisch prüfen. Eine zweckfreie numerische Halbtonleiter oder ein Sept-/None-Cluster wird nicht automatisch ergänzt. |
| H04/30004 ↔ H42/30042 | Gleiche statische Dur-Tonika; Maj7 gegen Maj7♯11, zusätzliche PC6. Tatsächliche Nachbarn. | Vorhandene ♯11 als gezielte Farb-/Registerausgestaltung prüfen. Diese Erweiterung ist eine harmonische Farbe, keine bloße größere Akkordweite. |
| H07/30007 ↔ H34/30034 | Gemeinsamer Anfang, dann anderer harmonischer Rhythmus und andere Folge. | Zunächst regulärer Eintritt plus geeignete Artikulations-/Texturentwicklung. Nur bei hörbarem Gewinn eine explizite Feldzuordnung ergänzen; keinen Slotindex kopieren. |
| H29/30029 ↔ H30/30030 | Zweites Feld: H29 ♭VII-Dur mit Bass10, H30 weiter Molltonika mit Slash-Bass10. Drittes Feld Maj gegenüber Maj7. | Bass kann eine Beziehung anbieten, Harmonie benötigt trotzdem eine eigene Entscheidung. Gleicher Bass beweist keine identische Harmonie und erlaubt keine blinde Tonklassenmischung. |
| H18/30018 ↔ vollständiger Mollklang | H18 ist ausdrücklich Quintklang `0/7`. | Keine automatische Terz als vermeintliche allgemeine Zwischenfarbe. Ein bewusst gewählter neuer Moll-Zielklang darf regulär eintreten; der Quintklang wird nicht stillschweigend neu definiert. |

Zunächst diese wenigen wiederverwendbaren Typen hören, dann deren **begründete Anwendungen** über das ganze Barry-Feld erfassen. Ruhige, helle und dramatische Bereiche sowie UNRUHE 0 ausdrücklich einschließen. Nicht hunderte Paarrezepte ohne gemeinsamen musikalischen Inhalt erstellen.

## 8. Strukturell unterschiedliche Stile und CUSTOM

| Bereich | Übertragbare Fähigkeit | Zusätzlicher tatsächlicher Kontext |
|---|---|---|
| Neutral / 80s Pop-Rock | Reguläre Eintritte, gemeinsame Lage, passende AUTO-Artikulation | Pop-Hook/Ostinato-Identität und Bass-/AR-Verzahnung schützen; kontinuierliche Figuren nicht mit Score-Pflichtpausen versehen. Die rein globale Farbstimmenprüfung findet dort keine vollständige einfache Familie, nicht „keine Fähigkeit“. |
| Morricone, z.B. 50004/50005/50009 | Liegende Stimmen und Funktionswechsel, add9-Farbe, sanfte Bassbewegung | Konkrete gehaltene Höhen sind slot-/zeitabhängig. Ein einmal gemeinsamer Ton ist nicht über alle späteren Akkorde autorisiert; vorhandene Übergangsgrammatik weiterverwenden. |
| Williams, z.B. 40001/40010 | Artikulation, Rollenbewegung und gezielte Lage statt nur Akkordumschaltung | Motive, oktatonischer Kontext, Pedale und akzeptierte Arpeggiophrasierung. Vorhandene melodische Auflösungen und Vordergrundfenster gemeinsam prüfen. |
| Dark Synth | Sequenzphase, vollständige Zellen, Bass-/AR-/GS-Schichtung | Harmonieperioden bis 32 Takte und unabhängige Ton-/Rhythmuszyklen. Nicht auf eine achtaktige Schablone pressen, keine hypnotischen Sequenzen unnötig neu starten. Explizit gebundene Lagen und Quellenfunktionen berücksichtigen. |
| Goldsmith | Koordinierte Kurzfläche/Bassbewegung, vorhandene Schicht-/Sequenzübergaben | Perioden von 2 bis 10 Takten, gebundene Quellenabsichten und LF/KF/LB/KB-Verantwortung. Keine zweite Stock-Bassfigur in eine bereits übernommene Rolle stellen. |
| Herrmann, z.B. 70051/70053 | Komponentenweise Register-/Figurübergabe, kontrollierte harmonische Neuorientierung | Getrennte obere/untere Objekte, unabhängige Pedale, beabsichtigte Dissonanz, Verschmelzungsstufen. **Keine Vereinigung zu einem einfachen „ähnlichen“ Akkord.** |
| Persönliches CUSTOM | Dieselben Familien auf die **tatsächlich gespeicherten** Favoriten und ihre Feldorte anwenden | Aktuelle Snapshot-Akkorde verwenden, nicht nur den ursprünglichen Katalogtyp. Materialadresse, Quellidentität und Aufführungsphase getrennt halten. Figuren außerhalb des Audio-Pfads vorbereiten/publizieren. |

Im CUSTOM kann beispielsweise ein gespeichertes H01-Moll7-Zwischenmaterial nicht durch erneutes Nachschlagen des ursprünglichen H01/MinMaj7 ersetzt werden. Auch die besondere Taktartikulation muss als vollständige musikalische Figurenreferenz festhaltbar werden, bevor ihre Wiederherstellung versprochen wird.

`HarmonyLockState.h` enthält dafür heute eine konkrete H01/Min7-Ausnahme. Bei der Datenumstellung soll sie durch die **validierte Autorisierung der Übergangsfamilie** abgelöst werden. Ein knapper Familien-/Inhaltsnachweis im bestehenden Snapshot ist sinnvoller als ein zweites Speicherformat oder eine globale Lockerung aller Harmonieprüfungen. Namen und GUI-Koordinaten sind keine Autorisierungsnachweise.

### GARWINDEL und CALVARIA

In den aktuell untersuchten `Source`-/`data`-Beständen liegt dazu kein konkretes Importmaterial vor. Es werden daher keine harmonischen Eigenschaften, Vorlagen oder Profile unterstellt.

Späterer Import soll dieselben Quellenbegriffe liefern: stabile Identität mit Herkunft, tatsächliche Stimmen, Tonhöhen/Zeitpunkte/Dauern, Harmonieabschnitte bzw. gekennzeichnete Unsicherheit, Basston-/Pedalabsicht, Tonvorrat und Funktionen soweit bekannt sowie vollständige Figurenperioden. Gemeinsame Töne und mögliche Nachbarn ableiten; besondere Farbtonlinie, fremdes Pedal oder Parallelstruktur bei Bedarf ergänzen. Benutzerinstrumentierung und MIDI-Kanalnummern sind keine Kompositionsidentität. Feinere harmonische Zeitwerte als das heute verwendete ganzzahlige `Chord.bars` oder bislang nicht unterstützte Quellverträge werden als technische Voraussetzung benannt; ein Import darf sie nicht unbemerkt auf ganze Takte runden.

Die gemeinsame Datenbeschreibung ermöglicht die Anwendung freigegebener Familien ohne `if (GARWINDEL)`/`if (CALVARIA)` im Kern. Fehlende Analyseinformationen verhindern nur die unbewiesene **zusätzliche** Zwischeninterpretation, nicht die Wiedergabe des gültigen Materials und einen normalen musikalischen Übergang. Keine heutige Importplattform auf Vorrat bauen.

## 9. Überschaubare nächste Umsetzungsschritte

| Schritt | Inhalt und Begrenzung | Musikalische/technische Abnahme |
|---|---|---|
| **M0 – jetzt abgeschlossen** | Positive Hörabnahme, Code-/Datenbäume, bestehendes Windows-ZIP, MIDI und Nachweise als Referenz sichern; Architektur-/Datenprüfung. | Quell-/Daten-/GUI-Verhalten unverändert. Archivprüfsummen und reproduzierbare Analyse. Kein Build. |
| **M1 – kleinster nächster Implementierungsauftrag** | Die zwei abgenommenen Familien und den regulären H10/H26-Weg in den vorhandenen validierten Datenpfad überführen. Gemeinsamer Interpreter ersetzt die ID-Verzweigungen einschließlich Snapshot-Sonderfall. Räumliche Formel zunächst gleich lassen. | Bytegleiche Note-/CC-Renderings aller Referenzeingaben gegen `3c1ced0`; reale AUTO-Ausgabe, gespeicherter Zwischenklang, Original-ID/Provenienz, zwölf Transpositionen. Keine neue Morphingfunktion für andere Materialien aktivieren. |
| **M2 – UNRUHE-unabhängiger XY-Zugang** | Nachbarschaft/Annäherung und Z-Ausgestaltung trennen; die abgenommenen Familien bleiben Referenz. Keine bloße Entfernung einer Distanzkomponente ohne Prüfung der Konkurrenz und des wirksamen Harmoniematerials. | Dieselben langsamen, umgekehrten und schnellen Wege bei Z=0 und weiteren Z-Werten. Beide Grundprinzipien bei Z=0 tatsächlich im Plugin hörbar. Bestehende Z-Gestaltung bleibt wirksam; keine neue tote Region durch Familienkonkurrenz. Abgenommene Referenzwege dürfen sich nicht verschlechtern. |
| **M3 – repräsentative Barry-Erweiterung** | Schluss-Terzumfärbung H10/H36, heller H03/H04/H42-Bereich und eine harmonisch anders strukturierte Übergabe prüfen. Gute reguläre Wechsel bewusst behalten. Danach verbleibende Barry-Regionen mit denselben Familien bearbeiten. | Nichtstun-/Eingriffspaare, kleine/große Bewegungen, gleicher Seed/Uhr, vier Wechselraster; tatsächliche Töne, Bass-Eintritte, klingende Rollen und Wiederaufnahmezeiten. Hörabnahme vor weiterer Breitenaktivierung. |
| **M4 – zwei strukturelle Gegenproben** | Kleine Auswahl Morricone (verbindliche Lage/Funktionswechsel) und Dark Synth (unabhängige vollständige Zyklen). Vorhandene Verbraucher erweitern, keine parallelen Renderer. | Keine verlorenen Bindungen/Pedale, keine unerwünschten Sequenzneustarts oder abgeschnittenen Tonzyklen; Beginn neuer Bewegung spätestens am gewählten Termin. Unterschiedliche tatsächliche Perioden, statisches XY und lange Wiedergabe. |
| **M5 – Komponenten und übrige Stile** | Begrenzte Goldsmith-/Herrmann-Fälle mit vollständiger Komponenten-/Rollenbeschreibung; Williams-/Neutral-/Pop-Anwendungen der inzwischen geprüften Familien. | Quellenbezogene Dissonanzen und Komponenten erhalten, Arpeggiophrasierung/Motivik unverletzt, ohne HM/GS ebenso brauchbar, keine Layer-/Stock-Doppelzuständigkeit. Vergleich mit dem jeweiligen bisherigen Stil. |
| **M6 – persönliche CUSTOM-Felder** | Dieselben Fakten/Familien aus realen Snapshots beim vorhandenen Publishing vorbereiten; Favoriten, gespeicherte Zwischenklänge und rhythmische Identität vollständig wiederherstellen. Keine neuen Builder-Regler. | Reale gemischte Paletten, identische Quell-ID mit verschiedenen gespeicherten Farben, doppelte XY-Orte, verschobene Punkte, Merken, Speichern/Laden, Hold/Alternative/Zurück. Kein Rückfall auf Originalkatalog oder erstes Material. |
| **M7 – eigenes Importmaterial** | Erst anhand konkreter GARWINDEL-/CALVARIA-Quellen den gleichen Fakten-/Familienweg anbinden und tatsächlich fehlende Annotationen ergänzen. | Gleiche Quelle transponiert, vollständige Figuren und Dissonanzabsichten, unklare Harmonie als unklar; keine künstliche Vereinfachung zur Erhöhung einer Importzahl. |

M4 und M5 bedeuten zunächst jeweils ein bis zwei musikalische Beziehungen pro Gegenprobe, keine sofortige Profil-Vollumstellung. Ein anspruchsvoller Komponentenfall wird separat hörbar geprüft, bevor derselbe Typ breiter eingesetzt wird.

M1 und M2 sind getrennt überprüfbare interne Schritte und können zu einem gemeinsamen nächsten Hörpaket gehören. Dadurch bleibt die Erhaltung des akzeptierten Spielgefühls von der beabsichtigten Erweiterung des Z=0-Zugangs unterscheidbar. Nicht nach jedem Datenbaustein einen Windows-Build erzeugen; gezielte lokale Prüfungen, sichere Zwischenstände und gemeinsame Hör-/Windows-Meilensteine gemäß aktuellem Entwicklungsrhythmus.

### Gemeinsame Prüfkriterien

- **Zeit und Steuerung:** relevante Absicht am eingestellten Wechseltermin wirksam; keine zusätzliche Wartephrase, kein Zellende nach dem Termin als neue Latenz, keine Zwangs-Zwischenstufe bei Sprüngen. Letzte Eingabe gewinnt; Umkehr läuft nicht erst vorwärts zu Ende.
- **Musikalische Kontinuität:** tatsächliche gemeinsame Höhen, vollständige rhythmische Gestalten und autorisierte Farben; konkurrierende Stimmen und ungewollte Stille getrennt erfassen. Physisch gehaltene LF-Note ist kein Beweis, dass Bass/KF/AR weiterhin sinnvoll spielen.
- **Aktiv versus autonom:** identische Zeitabläufe mit und ohne Eingriff; Quelle, wirkliche Akkorde/Lagen, Bassfigur, letzte/nächste Artikulation und Rollenwiederaufnahme dokumentieren. Keine Zielquote für Slot-0, Note-ons oder gemeinsame Anschläge.
- **Bedienung:** AUTO zuerst; manuelle Vorgaben, Follow EIN/AUS, Register/Oktaven, Mute/Solo, DICHTE, Hold, Alternative/Zurück/Würfeln. Keine zusätzlichen Kreativregler.
- **Sicherheit:** deterministische Ausführung, Blockgrößen, zwölf Tonarten, Stop/Fortsetzen/Projektanfang/Seek/Loop, Vorhören und tatsächlicher Live-/Export-Vergleich; keine fremden neuen Töne, hängenden Claims oder neuen Allokationen im Audiothread. Stilfremde Wege bleiben bis zur gezielten Aktivierung unverändert.
- **Qualität:** Referenz und neuer Stand mit denselben Instrumenten in Studio One hören. Organische Wirkung und Spielbarkeit entscheiden; weder Notenmenge noch maximale Übergangszahl sind ein Abnahmeziel.

## 10. Offene musikalische Entscheidungen

Welche neuen Farb-/Artikulationsfamilien tatsächlich überzeugen, ist noch zu hören. Die Hypothese „gleicher Grundton/Bass und wenige veränderte PCs“ reicht für eine Vorschlagsliste, nicht für eine automatische kompositorische Freigabe. Ebenso sind konkrete Übergänge zwischen Polychordkomponenten und eigenständigen Sequenztonvorräten noch nicht musikalisch abgenommen.

Die genaue Konkurrenz mehrerer zulässiger Familien an einem Feldpunkt soll zunächst an Barry hörbar entschieden werden. Dafür vorhandene Affinitäten und konkrete musikalische Eignung nutzen; nicht vorsorglich eine zweite Auswahlmaschine mit eigenen dauerhaften Beibehaltungsregeln einführen. Geometrisch gleiche Orte und widersprüchliche Quellenabsichten benötigen nachvollziehbare Auflösung, keine zufällige Mischharmonie.

Für die ganze Fläche ist anschließend eine Erreichbarkeitsprüfung bei Z=0 erforderlich. „Überall ein Graphpfad“ allein genügt nicht; ebenso wenig „ein unveränderter Ton klingt noch“. Es muss innerhalb sinnvoller Bewegungswege tatsächlich eine charakteristische musikalische Eigenschaft gestaltbar werden. Genau dieses praktische Ergebnis des Prototyps ist die verbindliche Referenz.

## Fortschreibung nach musikalischer M3-Abnahme: M4/M6

M3 `67fa5c1` ist praktisch positiv abgenommen; [Referenz](ACCEPTED_REFERENCE_67fa5c1.md). M4 überträgt die gemeinsame datenbasierte Interpretation begrenzt auf Morricone und Dark Synth/Carpenter; deren eigene Bindungen, Quellenabsichten und unabhängigen Zyklen bleiben maßgeblich. Eine separate CUSTOM-Komfortkorrektur übernimmt nach MERKEN die tatsächlich gespeicherte eindeutige ID als Builderauswahl.

**Verbindliche M6-Entscheidung:** Persönliche Felder dürfen vorberechnet analysiert werden, etwa beim Speichern oder durch einen bewussten manuellen Berechnungsauftrag. Beziehungen und Übergangsinformationen können mit dem Feld gespeichert und bei Änderungen gezielt aktualisiert werden. Auch 20/30/50 oder mehr Spielarten berücksichtigen. Keine verpflichtende permanente Echtzeit-Neuberechnung bei jeder Bearbeitung. Dies ist nur Planung; keine CUSTOM-Morphing-Implementierung in M4, kein Vorgriff auf M5/M6/M7.

## M6 – begrenzter erster Implementierungsstand

Die spätere ausdrückliche M6-Freigabe erlaubt einen manuellen Vorbereitungsbutton im vorhandenen Field Builder. Umgesetzt ist eine erste gemeinsame, aus tatsächlichen gespeicherten Identitäten abgeleitete Stock-Texturvorbereitung für persönliche Mischfelder. Allgemeine harmonische CUSTOM-Interpolation, komplexe Quellenübertragung und Import bleiben offen; M6 wird damit nicht pauschal als vollständige Umsetzung aller langfristigen Tabellenziele bezeichnet. [M6-Bericht, Umfang, Messungen und Höranleitung](MUSICAL_MORPHING_M6.md). Die freigegebenen festen M1–M5-Beziehungen werden nicht auf eine neue geometrische Nachbarschaft reduziert. M7 wurde nicht begonnen.
