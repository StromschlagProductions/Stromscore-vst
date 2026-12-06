# M6 – vorbereitete persönliche CUSTOM-Nachbarschaften

## Grundlage und Umfang

M5/c716dd9 bleibt **technisch vorläufig** akzeptiert; eine vollständige musikalische Hörabnahme wird damit nicht nachgetragen. Der originale installierbare M5-Build samt SHA256 ist unter `../accepted/musical-morphing-c716dd9/` gesichert. Die früheren musikalisch abgenommenen Referenzen bleiben unverändert. Neues Entwicklungsziel ist ein begrenzter, tatsächlich spielbarer CUSTOM-Schritt, keine allgemeine Harmonie-Morphing- oder Importplattform.

Die vorhergehende [Übergabeprüfung](HANDOVER_AUDIT.md) umfasst alle neun Ausgänge, acht Profile und tatsächlich gemerktes Mischmaterial. Ihre74 Verdachtsmesspunkte sind einzeln klassifiziert; daraus ist kein weiterer eindeutiger Übergabeprogrammfehler bewiesen. Vollständige rhythmische Zellen können vor einem großen Wechselraster absichtlich früher enden. Diese hörbaren Atemräume werden nicht durch Füllnoten verdeckt.

## Daten statt ID-Paare

`CustomMorphPlan.h` analysiert die **gespeicherten CustomIdentity-Werte**, einschließlich tatsächlicher Ausführungsreferenzen, bewusster Spielweisen, Figuren-/Schicht-/Sequenzbindung und Feldpositionen. Die aus dem vollständigen Inhalt gebildete Materialidentität gehört zum Vorbereitungsfingerabdruck. Unterschiedliches gespeichertes Material mit gleicher ursprünglicher Wendungs-ID ist deshalb nicht derselbe Vorbereitungseingang. Es wird keine Katalog-ID erneut als ganze Spielart eingesetzt und keine individuelle Wendungspaarliste programmiert.

Erster übertragener Übergangstyp: rhythmische Entwicklung einfacher Stock-Bässe (gehalten, Halbe, Viertel, Achtel) und geeigneter Stock-Flächen. Endpunkte stammen aus der gehörten gespeicherten Spielweise; ein sparsamer mittlerer Basszustand verwendet vorhandene Halbe-/Viertelfiguren. Eine Fläche kann ihre vorhandene Artikulation in Richtung des anderen Endpunkts wechseln. Es werden keine neuen Tonfolgen erfunden. Der normale Harmoniewechsel übernimmt weiter die **tatsächlich gespeicherte Akkordfolge, Farben und Dauern** des erreichten Punkts; M6 interpoliert deren Tonklassen noch nicht.

Explizit gespeicherte manuelle Spielweisen, eigenständige Basssequenzen, koordinierte Schichten, komplexe rhythmische Quellen und gebundene Quelllagen sind keine Erlaubnis, sie in beliebige Stock-Figuren umzuschreiben. Dort bleibt der reguläre vorhandene Übergang. AR, GS, HM und Motive werden nicht als neue Morphing-Performer ersetzt. Auch Polychorde oder mehrdeutige Harmonien werden nicht künstlich durch Zwischenakkorde verbunden. Das ist eine bewusste musikalische Grenze dieses ersten M6-Schritts.

## Vorbereitung, Speicherung, Bearbeitung

Im vorhandenen CUSTOM Field Builder gibt es **MORPHING BERECHNEN**. Der Anwender berechnet nach dem Zusammenstellen/Platzieren des Feldes; die Schaltfläche zeigt einen vorbereiteten Zustand und die Anzahl geeigneter Beziehungen. Keine neue Hauptoberflächensteuerung, kein DAW-Parameter. Im JAM-Modus wird die Feldbearbeitung einschließlich Neuberechnung gesperrt.

Pro Punkt werden höchstens drei geometrisch nahe Kandidaten untersucht. Ungeeignete Beziehungen fallen weg; nicht jedes theoretische Paar erhält eine neue Übergangsmusik. Die konkreten freigegebenen M5-Beziehungen werden dadurch nicht geometrisch neu definiert: dieser Graph betrifft ausschließlich persönliche CUSTOM-Felder.

Der vorbereitete Graph wird als optionaler versionierter MORPH-Teil der bestehenden Bibliothek, im Projektzustand und in der selbständigen `.stromscore-field` gespeichert. Fingerabdruck: Formatversion, geordnete tatsächliche Materialidentitäten und exakte XY-Koordinaten. Namen ändern ihn nicht. Verschieben, Hinzufügen, Entfernen, Umordnen und Materialänderungen machen ihn ungültig. Beim Laden/Publizieren wird der abgeleitete Cache außerhalb des Audiothreads aus gültigem Material nachgerechnet und vollständig verglichen. Ein veralteter, unbekannter oder manipulierter Cache wird verworfen; das gültige Feld bleibt regulär spielbar. Ein ungültiges **Material** selbst wird weiterhin abgewiesen, nicht passend umgedeutet.

Es gibt keine neue Feldgrößengrenze. Vorbereitung untersucht geometrische Kandidaten außerhalb des Audiothreads; der Graph bleibt höchstens3N groß. Die Laufzeit liest die vorhandenen unveränderlichen Dokumente, wählt eine passende Kante am aktiven Punkt und projiziert nur diese Kante auf die tatsächliche Spielposition. Keine Analyse, Dateioperation, Heap-Allokation oder blockierende Dokumentensperre in processBlock. Die bisherige Drei-Slot-Publikation wird wiederverwendet; Freigabe und Vektorzerstörung erfolgen auf dem Dokumentenschreiber.

## Musikalische Ausführung

Ein CUSTOM-Morphingauftrag wird im vorhandenen MusicalMorph-Zustand und Performer übernommen. Es gibt keinen zweiten Generator, keine neue Zeitbasis und keine zusätzliche Notenverwaltung. Der eingestellte nominale WECHSEL-Termin bleibt maßgeblich; die Deadline wird auch ohne zufällig passenden Noteneinsatz erreicht. Die Kantenprojektion verwendet die aktuelle interne XY-Position, auch bei Fahrt. Gegenrichtungen und Umkehr verwenden dieselben Endpunkte.

Die vorliegenden Korridore gelten bereits bei UNRUHE0; Z wird weder als Voraussetzung noch als räumlicher Abstand verwendet. Die vorhandenen unabhängigen Unruhe-/Extremregeln bleiben bestehen. Neue Figuren setzen vorhandene Instrumenten-, Dichte-, Mute-/Solo- und Harmonieprüfungen ein. Lang→Kurz wird durch den ersten wirklich zugelassenen Kurzanschlag abgelöst; Kurz→Lang nutzt die vorhandene gezielte Eintrittsartikulation/Notenübernahme. Keine pauschale Neuinitialisierung von Motiven, Sequencern oder Szene aufgrund eines bloßen Stock-Morphings.

Manuelle aktuelle Einstellungen und Follow haben Vorrang. Dieser erste CUSTOM-Morphingumfang ist auf4/4 begrenzt. Bei HARMONIE HALTEN, expliziter eigener Akkordfolge oder anderen Taktarten wird die neue Texturübernahme deaktiviert; das normale CUSTOM-Spiel bleibt verfügbar. Die erhaltenen festen Profilübergänge werden nicht geändert.

## Gehörtes Material erneut merken

Der getrennte Commit3b4011e behebt eine nachgewiesene Verwechslung: Beim Merken konnte ein alter Kurzanschlag aufgrund der Ausgangsreihenfolge einen jüngeren Langanschlag überschreiben. Jetzt zählt die tatsächlich gehörte Chronologie.

Zusätzlich kann eine zugelassene, noch klingende gebundene Übernahme die Spielweise ändern, ohne einen neuen MIDI-Anschlag zu erzeugen. M6 muss auch diesen Zustand merken können: Eine `claimContinued`-Quittung wird nur verwendet, wenn der passende aktuelle physische Notenbesitz dieselbe Rolle, Tonhöhe und Materialverwendung bestätigt. Ein bloß ausgewählter oder abgewiesener Plan zählt nicht. Die Beobachtungskennung berücksichtigt eine solche wirkliche Materialänderung; sie wird nicht bei jedem Tick künstlich erneuert. Gespeicherte Originale werden nicht verändert und es wird kein Anschlag nur für MERKEN erzwungen.

## Verbleibende Grenzen

Dies ist **Textur-Morphing mit regulären gespeicherten Harmoniewechseln**, kein vollständiges harmonisches CUSTOM-Morphing. Aus beliebigen fremden Akkordfolgen werden keine Gemeinsamtonbindungen oder chromatischen Farbstimmen erraten. Für solche künftigen Familien fehlen teilweise explizite kompatible Übergangsabsichten. Der vorhandene Loader akzeptiert kataloggebundene Materialdaten weiterhin nur innerhalb ihres geprüften Quellvertrags; beliebige Änderungen eines Kataloggrundtons sind keine gültige neue Importvorlage. Eine allgemeine Importarchitektur wird hier nicht vorweggenommen.

Bestehende Instrumentengrenzen und die musikalischen Ganzzellenschutzregeln bleiben wirksam. Deshalb ist weder jede Nachbarschaft vorbereitet noch jede stille Rolle ein Fehler. Hörbare Qualität und Spielgefühl des neuen Mischfeldes bedürfen der Studio-One-Abnahme. Automatisierte MIDI-Prüfungen ersetzen diese nicht.

Abschluss: [Prüfprotokolle](TESTS.md), [konkrete Hörwege](HOERANLEITUNG.txt) und [unabhängig geprüfter gemeinsamer Windows-DEV-Build](windows/VERIFICATION.json) liegen vor. Build ebc9dac:67/67 gezielte native Windows-Gruppen,9/9 LIVE-Gruppen, pluginval Strictness8,7/7 Paketprüfer-Tests. Das heruntergeladene Installations-ZIP wurde zusätzlich unabhängig auf Prüfsumme, CRC, AMD64, Paketaufbau und Version geprüft und dauerhaft im Repository archiviert. Kein vollständiger Linux-/Sanitizer-Zyklus. Musikalische Hörabnahme weiterhin offen; Entwicklungsstopp. Das offizielle Release4.0 bleibt unverändert.
