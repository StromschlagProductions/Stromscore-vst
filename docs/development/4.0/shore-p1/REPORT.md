# Howard Shore P1 – Implementierung und Hörabnahme

Howard Shore ist als neuntes Profil im vorhandenen Selektor spielbar. Runtime-Quelle `1a5a358`, geprüfter Windows-Build `ec88b9c` (identischer Source-/Data-Tree), Grundlage f8bb321/558b142; das offizielle Release 4.0 und die abgenommenen Referenzen wurden nicht geändert. Die musikalische und stilistische Bewertung bleibt bis zum Studio-One-Hörtest vorläufig.

## Tatsächlich umgesetzt

- 51 vollständige Harmoniemodelle mit ihren wirklichen Tonmengen, Bassvorgaben, Voicings und vier-/sechs-/achttaktigen Perioden; Quell-IDs HS-Hxx bleiben über stabile Runtime-IDs nachverfolgbar.
- 28 vollständige Rollenspuren aus 26 Rhythmusmodellen, darunter nicht auf 4/4 verkürzte Fünfer-/Siebenerperioden. Keine stille Ersetzung unklarer Tonfunktionen.
- 26 ungekürzte Motivgrundformen im vorhandenen Motivkern. Notenbezogene, zeitlich aufgelöste Quellharmonien begrenzen zusätzliche Melodietöne; das Originalmotiv bleibt unverändert. Wiederkehr und Variationen nutzen die gemeinsame Planung.
- Zwei räumliche Texturbeziehungen HS-H26↔H42 und HS-H13↔H40 im vorhandenen Morphing-Performer, unabhängig von UNRUHE. Weitere Übergänge verwenden reguläre Eintrittsentscheidungen, Stimmführung und reale gemeinsame Töne.
- Ruhige Pedal-/Bordunkontexte, offene mehrdeutige Klangräume, pastorale Figuren und intensive/dunkle sowie aufgehellte Bereiche. Bestehende flexible Akkordfärbung und UNRUHE/RISS bleiben wirksam.
- Persönliche Instrumentenregister haben Vorrang: Quelllagen werden bevorzugt, bei unpassender vollständiger Geometrie wird der vorhandene gültige Akkordlagenplan verwendet. Einzelne zusätzliche Pedale dürfen nur oktavversetzt werden.
- Bestehende manuelle Einstellungen, Follow, Mute/Solo, DICHTE, Hauptmelodie-Option, CUSTOM, Projektzustand und LIVE-Stilwahl bleiben im gemeinsamen Kern. Alte CUSTOM-Projektwahl wird korrekt auf den verschobenen Auswahlindex migriert.

Der neue exakte Datentyp `MinorAddFlat9` ermöglicht HS-H62 ohne Akkordersatz. Weitere Engine-Erweiterungen wurden bewusst auf begrenzte Quellverträge, tatsächliche Oberstimmen-/Bassquint-Bezüge und unveränderliche Lookup-Daten beschränkt. Keine zweite Engine, neue Zeitverwaltung, MIDI-Ausgänge oder Bedienparameter.

## Nachgewiesene Ausgabe und Grenzen

Alle 126 natürlichen Produktionsfälle des gezielten Rasters klingen, einschließlich aller 18 Fälle bei Intensität 0. Tatsächlich 16 verschiedene Layerfiguren, darunter R29-KB (4800 Tick/5/4), R31-KB (3360 Tick/7/8) und R34-AR (2400 Tick/5/8), sowie die kanonischen Motivquellen M09 und M31 beobachtet. **26 verfügbare Motivquellen bedeuten nicht, dass alle bereits im natürlichen Spielbetrieb hörbar nachgewiesen sind.** Aktuelle vollständige harmonische Eignungsprüfungen lassen andere Quellen häufig aus; sie werden nicht durch pauschale Fremdtonfreigaben oder abgeschnittene Noten hineingezwungen. Die Hauptmelodie kann zusätzlich reguläres gemeinsames Material verwenden.

29 Harmonien und fünf Motivgrundformen sind zurückgestellt. Untertaktige Harmoniewechsel, zeitlich additive Klangobjekte, vollständig getrennte Polychordkomponenten, längere als acht Noten umfassende Motive und zusätzliche Rollenverträge benötigen eigene begrenzte Folgeentscheidungen. NX-/V−-/Drum-/GS-Teilspuren sind einzeln im Inventar dokumentiert. Die speziellen Quellfiguren/-motive verwenden den bestehenden 4/4-Authoring-Vertrag; andere Hosttakte nutzen den regulären gemeinsamen Pfad.

Die zwölf Quellen-Motivoperatoren, neun Texturkurven, 14 Quellen-UNRUHE-Operatoren und 30 Forschungs-Morphketten sind vollständig inventarisiert, aber nicht pauschal als implementiert ausgegeben. Insbesondere keine obligatorischen mehrtaktigen Zwischenketten. Der obere dunkle Bereich bleibt gegenüber dem kanonischen Gesamtentwurf schwächer besetzt. Keine Originalpartitur-/Themenähnlichkeitsprüfung ohne Vergleichskorpus möglich; konstruierte Modelle sind keine belegten Shore-Transkriptionen.

## Prüfungen und Hörmaterial

[Technische Nachweise](TESTS.md), [tatsächliche Auswahlabdeckung](validation/COVERAGE.md), [Performance und Neutralitätskontrollen](performance/PERFORMANCE.md), [Architekturdetails](IMPLEMENTATION.md).

[Hörpaket](listening/SHORE_P1_LISTENING.zip): 24 tatsächliche Plugin-MIDI-Exporte, acht Szenarien mit Neutral-A-Vergleich sowie Shore gerade/60 % Swing. Je 32 Takte, D, 100 BPM, CC1/CC11 aktiv. Alle Notenbilanzen stimmen. [Höranleitung](listening/HOERANLEITUNG.txt) nennt genaue Feldwege; `EVENT_SUMMARY.json` enthält jede Rollenbilanz, erste Noten und real über Taktgrenzen gehaltene MIDI-Noten.

Beispiel aus dem tatsächlichen ruhigen Export: LB MIDI 38 hält von Tick 0 bis 122880 (32 Takte) ohne Neuanschlag. Bei HS-H62 im bedrohlichen Beispiel hält LF MIDI 63 ebenfalls über diese ganze Spanne, während andere Oberstimmen und Bassfiguren wechseln. Das sind tatsächlich lange Note-on/off-Gates, keine bloßen Gleichheitsstatistiken auf Tonklassen.

Die bisherigen acht Profile behalten in 32 Kontrollpaaren identische MIDI-/CC-Digests; CUSTOM zusätzlich in vier vollständigen Ereignisvergleichen bytegleich. Kein konsistenter neuer teurer Altprofil-Ausführungspfad nachgewiesen. Seltene Linux-Ausreißer und Startlast bleiben jedoch ausdrücklich offen; Einzelmaxima werden nicht als garantiert sichere Blockzeiten ausgegeben. Die praktische Prüfung mit dem Windows-Plugin ist deshalb weiterhin erforderlich.

## Abschlussstatus

Lokale Produkt-/Daten-/Register-/Transport-/Live-Export- sowie gezielte ASan/UBSan-Prüfungen abgeschlossen. Windows-Bau ec88b9c vollständig erfolgreich: 72/72 ohne Skip, LIVE 9, Paket 7 und pluginval Strictness 8. [Download, Prüfsumme und Nachweise](windows/README.md). Heruntergeladenes ZIP zusätzlich unabhängig geprüft und dauerhaft im Repository archiviert. Entwicklungsstopp zur musikalischen Hörabnahme; keine Folgeerweiterung vorweggenommen.
