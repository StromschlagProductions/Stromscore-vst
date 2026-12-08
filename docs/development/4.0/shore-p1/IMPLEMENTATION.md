# Howard Shore P1 – gemeinsamer erster Hörstand

## Musikalischer Umfang

Die kanonische Phase-2-Bibliothek ist vollständig und unverändert unter `docs/research/howard-shore/canonical-phase2/` archiviert. `TECHNICAL_INVENTORY.json` untersucht jedes Modell, jeden Operator und jede vorgeschlagene Beziehung unabhängig. `ADOPTION.json` nennt die tatsächlich eingebundenen und zurückgestellten IDs.

P1 verwendet **51 komplette Harmoniemodelle**, **28 vollständige Rollenspuren aus 26 Rhythmusmodellen** und **26 ungekürzte Motivgrundformen**. Alle importierten Akkordtonmengen, Basstonklassen, source-relative Register und ganzen Taktperioden sind aus dem tatsächlichen Material übernommen. Es gibt keine vollständige Akkord-/Bass-/Dauerdublette zu einem bisherigen Katalogeintrag. Unterschiedliche kanonische Perioden von vier, sechs oder acht Takten werden nicht auf acht Takte umgeschrieben.

Die ruhige Feldhälfte umfasst Bordune, offene Quint-/Sus-Klänge, modale Entwicklungen, Moll-Plagal-Färbungen und chromatische Medianten; der obere Bereich steigert die vorhandenen Figuren bis zu rhythmischen Basszyklen, Klangblöcken und Dur-Erlösung. HS-H62 ergänzt die explizite Tonmenge C–Des–Es–G im vorhandenen erweiterbaren Akkordregister (`MinorAddFlat9`); die folgende Cis-Moll-Oberstruktur über C bleibt eine ausdrücklich notierte Dissonanz. Es wurde kein Ersatzakkord erfunden und keine Polychordkomponente entfernt.

Hauptmelodie bleibt optional. LF/LB/KF/KB/AR/TU beziehen ihr Material aus denselben Harmonieobjekten und geprüften Figuren. ST nutzt weiterhin die bestehende Ereignislogik einschließlich des festen, nicht transponierten Triggers. GS/HM verwenden weiterhin den gemeinsamen Motivkern und die Rollenkoordination. DRUMS behalten ihre vorhandene Benutzersteuerung auf Kanal 10; die gelieferten Drumspuren wurden nicht heimlich in tonale Stimmen umgedeutet.

## Gemeinsamer Daten- und Laufzeitpfad

`scripts/shore/build.py` erzeugt unveränderliche Daten für den vorhandenen validierten Harmoniepfad (`data/harmony/`), die Profile und `Source/ShoreVocabulary.generated.h`. ID-Bereiche: 100000+H, 101000+Rhythmus/Rolle, 102000+M. Die bestehenden IDs 0–7 der Stilprofile bleiben erhalten; Howard Shore ist Profil 8. CUSTOM verwendet den aus der Profilzahl abgeleiteten Auswahlindex 9. Projektzustände mit altem CUSTOM=8/styleSchema 4 werden korrekt migriert, bevor die Parameter geladen werden. Der LIVE-Stilkatalog meldet dieselbe aktuelle Auswahl; Clients sollen die gelieferten IDs verwenden.

`CompositionPolicy.h` bindet die Daten an denselben Layer-Performer, die gemeinsame Stimmführung, das Motivgedächtnis und den 960-PPQ-Dispatcher an. Keine zweite Engine, keine neue Zeitverwaltung, keine zusätzlichen MIDI-Ausgänge. Der vorhandene unveränderliche Binding-Index ist auch für Shore vorbereitet. Keine Dateioperationen, Heap-Allokationen, Datenvalidierungen oder unbeschränkten Suchverfahren werden in den Audiopfad eingeführt.

Die kleinen gemeinsamen Ergänzungen sind quellenbezogene Oberstimmen-Ordinale und die Bassquinte, zusätzliche unveränderliche Stützkontexte kurzer Motive und eine konfigurierbare X-Affinität der Motivquellen. A1…A* adressieren die tatsächlich notierte Lage; Q wird als Quinte bzw. nächster tatsächlicher Akkordton ab Bass+7 ausgewertet. Das ist keine beliebige Oktavfaltung. Die X-Affinität ist für bisherige Profile unverändert deaktiviert. Quellnahe Register bleiben bevorzugt; passt ihre vollständige Geometrie nicht in ein Benutzerinstrument, wird für Shore der vorhandene gültige Akkordlagenplan verwendet. Zusätzliche einzelne Pedaltöne dürfen ausschließlich oktavversetzt werden. Bisherige Profile behalten ihren bisherigen Registervertrag.

Motive werden nicht nur gegen ein Tonklassen-Gesamtset zugelassen: Der bestehende Verbraucher prüft jede Notendauer mit `locate()` gegen die aktuelle und geplante Harmonie. Zusätzliche Töne bleiben an eine exakte Quellharmonie, ihren Bass, den konkreten Notenindex und den zeitlichen Stützabschnitt gebunden. Die Prüfung teilt eine Notendauer auch an Quell-Stützgrenzen, wenn der tatsächliche Akkord unverändert bleibt. Unveränderte vollständige Reprisen dürfen denselben noten- und zeitbezogenen Stützvertrag wie die Einführung verwenden. Varianten ohne nachgewiesene Zuordnung erhalten zunächst nur aktuelle Akkordtöne; die Originaldaten werden nicht geändert. Unpassende vollständige Realisierungen entfallen. Unverändertes Originalmaterial bleibt im gemeinsamen Motivgedächtnis; Wiederkehr, rhythmische Variation, Fragmente und harmonisch geprüfte Anpassungen nutzen die bestehenden Verfahren. Die zwölf Forschungsoperatoren werden nicht allein aufgrund ähnlicher Namen als vollständig implementiert ausgegeben.

## Musical Morphing

Zwei räumliche Texturbeziehungen sind im bestehenden validierten Beschreibungsformat angebunden:

| Beziehung | Feldweg X/Y | Ausführung |
|---|---|---|
| HS-H26 ↔ HS-H42 | 96/2 % ↔ 80/41 % | Liegender Ausgangspunkt, vollständige pastorale Bassfigur tritt hinzu; reale gemeinsame Töne und vorhandene Rollenübergabe |
| HS-H13 ↔ HS-H40 | 48/4 % ↔ 44/38 % | Terzlose/mehrdeutige Ausgangslage mit rhythmischer Entwicklung im gemeinsamen Bass-/Flächenkontext |

Beide Richtungen, Umkehr und schnelle Neuorientierung verwenden den vorhandenen Performer und das gewählte WECHSEL-Raster. UNRUHE 0 reicht aus. Es werden weder zwei Kompositionen parallel gespielt noch vier-/achttaktige Forschungs-Morphketten vorgeschrieben. Wo Slot-, Grundton-, Bass- und Zeitbeziehungen nicht für den vorhandenen Farbperformer passen, bleibt ein regulärer musikalischer Wechsel mit physischer Oberstimmenbindung sinnvoll. 16 der 30 kanonischen Familien besitzen bereits zwei darstellbare Endmodelle; bei 14 fehlt mindestens ein vollständiger Endpunkt. Das bedeutet ausdrücklich nicht, dass die gesamten 30 Zustandsketten als live steuerbare Farbmorphs implementiert wären.

Gemeinsame Töne werden im bestehenden physischen Note-Ownership-Pfad verlängert, statt die erneuten Anschläge der Forschungs-MIDI-Dateien als Sollverhalten zu übernehmen. Noten anderer Rollen werden nicht pauschal gelöscht. Manuelle Spielweisen, Follow, Mute/Solo, Instrumentenbereiche und zulässige Polyphonie behalten Vorrang.

## Auswahl, UNRUHE und Grenzen

Die bestehenden relativen XYZ-Gewichte und Auswahlverfahren bleiben maßgeblich; keine neue Gauß-Auswahl, Hysterese oder Haltesperre. Alle Shore-Harmonieanker verwenden zunächst denselben Z-Anker; damit beeinflusst UNRUHE nicht die relative räumliche Rangfolge dieser 51 Modelle. Die Rhythmusquellen besitzen keine kanonischen Z-Anker. Ihr Affinitätsmaß verwendet daher ausschließlich Y; ein erfundener Z-Abstand darf bei hoher UNRUHE nicht sämtliche KB-/AR-Figuren ausschließen. Der gemeinsame Parameter behält für alle bisherigen Profile seinen unveränderten Wert. Die musikalischen Z-Verfahren bleiben unabhängig davon wirksam: flexible Akkordfärbung, bestehende Unruhe-/Zwischenharmonik und RISS einschließlich der akzeptierten Basis-Velocity 67–105. Die 13 zusätzlich vorgeschlagenen Quellenoperatoren U01–U13 sind nicht pauschal aktiv; U14 bezeichnet die bereits vorhandene RISS-Funktion.

29 Harmoniemodelle bleiben erhalten, aber unaktiviert. Zentrale Voraussetzungen sind echte untertaktige Harmoniezeiten, zeitlich additive Klangobjekte und vollständige getrennte Polychordkomponenten. Die meisten oberen dunklen Modelle H60–H67 fallen darunter; H62 ist korrekt darstellbar. Es gibt keine stillschweigende Streckung oder Teilreduktion.

M03/M30 überschreiten die Acht-Noten-Motivkapazität bzw. benötigen einen Triolen-Quellvertrag; M18 ist ausdrücklich TU, M22 ST, M23 benötigt einen derzeit nicht angebundenen Tritonus-Stützkontext. Sie werden nicht in beliebige HM-Ersatzlinien verwandelt. NX- und V−-Spuren, der GS-Anteil des 3:5-Polymeters und Drumspuren sind separat zurückgestellt. Es werden insbesondere keine 5er-/7er-Perioden auf 4/4 gekürzt. Authored Layers/Motive verwenden den bestehenden 4/4-Quellvertrag; andere Hostmeter nutzen den regulären gemeinsamen Kompositionspfad. Hosttempo und Hosttakt werden nie verändert.

Die neun Quellen-Texturprofile und Entwicklungsleitern bleiben musikalische Metadaten; die Rhythmusverweise der Harmoniemodelle bestimmen die vorberechneten Figurenaffinitäten. Die vorgeschlagenen Ereignisquoten werden nicht als neue Rollenverbote oder automatische Velocity-Skalierung übernommen. Tremolo-/Glissando-Rollen bleiben unimplementiert.

Eine Ähnlichkeitsprüfung mit Originalpartituren war ohne Vergleichskorpus nicht möglich. Die Vorlagen sind konstruierte Modelle auf Grundlage beschriebener Verfahren. Die Quelle selbst behauptet keine Transkriptionen. Musikalische Überzeugungskraft und Shore-Nähe bleiben bis zur Studio-One-Hörabnahme vorläufig.
