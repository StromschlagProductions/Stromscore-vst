# Release-Blockerpflege – freigegebene lokale Korrekturen

## Runtime

Der einzige Produktunterschied gegenüber a331219d ist die freigegebene Bedingung in CustomIdentityAdapter.h: Follow wird nur für die drei Rollen mit Follow-Schalter verglichen. Alle Quellen-, Kanal-, Tonart-, Oktav- und Registerbedingungen bleiben identisch. Keine anderen Source-Dateien, Produkt-CMake, VERSION oder Daten geändert.

Der öffentliche Reproduktionsfall liegt dauerhaft in Tests/CustomSequenceFollowRegression.h und wird zuerst im vorhandenen MaterialHandovers-Test ausgeführt. Er benutzt Generator::process und captureCustomIdentity ohne privaten Zugriff. Der vollständige vorhandene MaterialHandovers-Test besteht lokal mit Bounds-Sanitizer, einschließlich zwölf Tonarten, Swing, Blockgrößen, Kontrollen und Stop/Seek.

Der unmittelbar betroffene Gegenstimmen-CUSTOM-Pfad hatte zuvor undefiniertes Verhalten. Für diesen Pfad wird keine belastbare alte MIDI-Referenz behauptet: Der Vergleich eines nicht existierenden Follow-Schalters entfällt; alle tatsächlich vorhandenen Zustandsbedingungen entscheiden weiterhin über die Fortsetzung. Außerhalb dieses Pfads wird derselbe Vergleich wie zuvor ausgeführt.

## Neue direkte Neutralitätsprüfung

compare_styles_v4.py unterstützt zusätzlich die explizite Anzahl der Profile; sein bisheriger Acht-Stil-Standard und historische Genreabbildung bleiben erhalten. Aufruf:

```sh
python3 scripts/compare_styles_v4.py --probe /tmp/41-fixed-style --compiler g++-14 --reference a331219d --strict --profiles 11 --output docs/releases/4.1-validation/a331-neutrality
```

Ergebnis: 1.012/1.012 vollständige geordnete MIDI-/CC-Verläufe bytegleich, keine zugelassenen musikalischen Differenzen. Elf Stile, sieben Szenarien einschließlich eigener Akkorde, drei Tonarten, vier Taktarten und ergänzende Blockgrößen. Individuelle Vorher-/Nachher-Hashes liegen in a331-neutrality/summary.json. Dies ist kein Ersatz für die noch ausstehende vollständige Release-Abnahme; tatsächliche gespeicherte CUSTOM-Feldübergaben werden zusätzlich im Übergabetest geprüft.

## Nachgewiesene veraltete Testannahmen

- **Katalogzahlen:** 504/575 und 86 Akkordtypen stammen aus älteren Bibliotheksständen. Die bereits vorhandenen, unveränderten Daten enthalten 602 Vorlagen und 95 Typen. CATALOG_EXPECTATION_PROOF.json dokumentiert die 27 zusätzlichen Shore-P2-IDs seit dem 575er-Katalog; die Historie von ChordTypes.generated.h belegt die zusätzlichen Typen. Nur diese exakten Zahlen korrigiert, keine musikalischen Prüfschritte, Toleranzen oder Testfälle entfernt. Der synthetische Erweiterungstest erwartet entsprechend 602+1.200=1.802. Alle zwölf HarmonyData-Tests bestehen; ChordDefinitions, HarmonyImport und HarmonyCatalog bestehen lokal.
- **Williams-Quellenfixture:** Das Fixture überschreibt nach einer echten Initialisierung lediglich current/custom, ließ aber gegebenenfalls aktive Morphing-Harmonie, Eintrittsphase und veröffentlichte Motivreferenz stehen. Es stellt nun vor der isolierten Quellenprüfung explizit die eigene Nullphase/herausgenommene Morphing-Projektion und einen leeren Motivverweis her. Kein Produktverhalten verändert. Alle 32 Quellen in zwölf Transpositionen, sämtliche bisherigen Pitch-/Dauer-/Identitätsprüfungen, reale Wiederkehr, Schalter und Allokationsprüfungen bestehen mit Bounds-Sanitizer. Reale Morphing-Pfade bleiben durch ihre eigenen Tests und die neue direkte Vergleichsmatrix abgedeckt.
- **ChordDisposition:** Der alte Test verlangte dieselbe absolute Stimmführung von einer bekannten Aufführung und einer kalten neuen Aufführung ohne Historie. Die freigegebene Transportsemantik unterscheidet diese Fälle bewusst. Der exakte Notenvergleich erfolgt nun nach tatsächlicher Initialisierung beider Aufführungen am selben Ursprung und anschließendem bekannten Positionssprung. Sämtliche Notengleichheiten und die 3.516 offenen/3.300 reduzierten Dispositionsfälle bleiben erhalten und bestehen.
- **HarmonicProfiles:** Die reine Katalog-Ankerprüfung erhält ausdrücklich den vorhandenen internen Diagnose-Schalter musicalMorphing=false. Dadurch prüft sie wieder ihren ursprünglichen diskreten Auswahlvertrag, statt einen aktiven musikalischen Zwischenzustand mit einer Katalog-ID gleichzusetzen. Keine Produktvoreinstellung geändert. Alle ursprünglichen Assertions bleiben erhalten; die separate vollständige Morphing-Prüfung bleibt verpflichtend.

## Ergänzende bestandene lokale Prüfpflege

Engine, RhythmPlan und VoiceLeading bestehen ebenfalls lokal vollständig. Die genauen Änderungen und Resultate sind in ADDITIONAL_LOCAL_RESULTS.json dokumentiert. Im Engine-Test werden die bisherigen Grenzen 40..110 jetzt ausdrücklich mit den existierenden Kanalbereichen konfiguriert; die Assertion bleibt unverändert. Die reine Katalog-Slotanzahl wird ohne Musical-Morphing-Zwischenprojektion geprüft. Beim Test der vergangenen Einführungsfenster wird eine bekannte Aufführung ab Null initialisiert. RhythmPlan behält seine exakten Tonhöhen, Velocities und Swing-Einsatzprüfungen; nach Reset wird vor dem bekannten Seek ein Ursprung aufgebaut. VoiceLeading behält alle exakten Zieltonmengen und rekonstruiert aus der tatsächlich zuvor gehörten Aufführung, statt eine kalte neue Aufführung gleichzusetzen. Die bestehenden separaten Kaltstarttests bleiben erhalten.

Ein versuchsweises Ausschalten von Morphing in sämtlichen alten MotifExperiment-Fixtures hat den historischen ChordDefinitionRegression-Fehler nicht beseitigt und wurde verworfen. Keine solche Änderung übernommen.

## Gesicherte, nicht übernommene weitere Versuche

- Ein explizites g.reset() nach STOP im historischen HarmonyImportProbe stellt dort den ursprünglich gemeinten neuen Aufführungsbeginn her und beseitigt die zuvor zuerst auftretende Abweichung im letzten Transportsegment. Anschließend scheitert der unveränderte strenge Vergleich an einem linearen Bassverlauf (alte rhythmische Anschläge gegenüber neuen gehaltenen Noten). Das ist weiterhin fachlich zuzuordnen. Der Probe-Patch wurde nicht übernommen, sondern zusammen mit der neuen Fehlerausgabe separat archiviert. Keine allgemeine Lockerung von assert_chase_delta vorgenommen.
- Ein Transition-Test mit gleicher vorheriger stummer Aufführung in beiden Harnesses besteht, würde aber seine unabhängige musikalische Referenz zu stark annähern. Trotz grünem Ergebnis nicht übernommen. Patch und Ausgabe bleiben als Experiment gesichert. Ein korrektes unabhängiges Erwartungsmodell für den durch neue Transportsemantik veralteten Kaltvergleich ist noch zu erarbeiten.
- Beim Barry-Test stehen der historische Schutz unveränderlicher Akkordklassen, heutiges Musical Morphing und bewusst autorisierte UNRUHE-Färbungen in Konflikt. Versuchsweise unterschiedliche Masken sind keine freigeprüfte Lösung. Keine Änderungen an BarryTests übernommen; insbesondere keine pauschale Akzeptanz beliebiger Fremdtöne.

Die bisherige Aussage über bestandene Übergangsprüfungen bezog sich auf den lokalen Versuch, nicht auf eine abgeschlossene oder übernommene Release-Testkorrektur. Die Gesamtfreigabe bleibt ausdrücklich offen. Alle angenommenen Änderungen sind auf dem separaten Release-Pflegebranch gesichert; main wurde in diesem Arbeitsschritt nicht verändert.

## Noch offen – keine Veröffentlichung freigeprüft

Barry und WendungTransitions sowie die historischen Vergleichsskripte müssen weiterhin einzeln fachlich bewertet werden. Es wurden hierfür keine pauschalen neuen MIDI-Referenzen eingeführt und keine Tests deaktiviert. Die letzten vollständigen roten CI-Läufe bleiben als solche dokumentiert. Erst nach fachlicher Bereinigung und erfolgreicher vollständiger Windows-/Linux-/Sanitizer-/pluginval-Abnahme darf veröffentlicht werden. Homepage und Gesamtbundle bleiben unberührt.

## Fortschreibung nach e70194f2 – ältere offene Angaben oben historisch

Barry (1.104 Katalogrenderings), WendungTransitions und die fachliche Trennung der historischen Verträge sind inzwischen in HISTORICAL_CONTRACTS.md dokumentiert und lokal geprüft. Der CI-Lauf e70194f2 bestand die vollständigen tatsächlichen Prozessorprüfungen in Release und ASan/UBSan jeweils 48/48; Windows bestand 149/150. Der verbleibende v1.9-Stimmführungsvertrag wird vollständig separat gegen seinen Feature-Stand ausgeführt. Die historischen Skripte wurden in CI durch die nachgewiesene .git-Dateiannahme blockiert, nicht durch eine neue musikalische Abweichung. Der portable Verweis-Fix und sein Regressionstest sind vorbereitet. Die abschließende komplette CI-/pluginval-/Paketfreigabe steht noch aus; keine Veröffentlichung wird vor deren Erfolg behauptet.

## Abgeschlossene Freigabe v4.1

Die früheren offenen Angaben sind historische Zwischenstände. Die vollständige Abnahme des Release-Commits e7748438c309e0aacc75784eeb25a28d46cb9f56 ist bestanden: Windows 151/151, Linux-Kern ASan/UBSan 125/125, tatsächlicher Prozessor Release 48/48 und ASan/UBSan 48/48, pluginval Strictness 8 und Paketprüfung erfolgreich. Alle 18 historischen Verträge und 15.125 zusätzliche exakte aktuelle Vorwärtsvergleiche sind bestanden. Originalartefakte, vollständige Testinventare und tatsächlicher öffentlicher Downloadnachweis liegen unter ci-e774/. Das stabile Release v4.1 ist veröffentlicht und der ZIP-Download wurde tatsächlich geprüft. Ausschließlich die freigegebene lokale Follow-Bounds-Korrektur ist als Runtime-Unterschied zu a331219d enthalten. Keine weiteren musikalischen, technischen oder gestalterischen Änderungen; Homepage und Gesamtbundle unverändert.
