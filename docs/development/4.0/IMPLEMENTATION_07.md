# Auftrag 07 – globaler DICHTE-Regler

Runtime-Commits: `9fb16f5`, `1efb03e`, final `f54236d`.

Basis: `d09c358`, Branch `develop/stromscore-4.0`, Version **4.0 DEV**. Die bisherige Arbeitsbezeichnung PRÄSENZ ist durch **DICHTE** ersetzt. [Verbindlicher Auftrag](auftrag07/REQUEST.md).

## Musikalische Umsetzung

DICHTE bestimmt, wie umfangreich eine vorhandene Spielart ausgeführt wird. Der Parameter liegt zwischen 0 und 100 %, Standard **100 %**. Er verändert weder die XYZ-Koordinaten noch die Velocity-, CC1-/CC11- oder Lautstärkeberechnung. 100 % führt die vorhandene Komposition vollständig aus; es wird nichts zusätzlich verdichtet.

Bei geringer Dichte lässt der gemeinsame Kern vollständige musikalische Einheiten aus und schafft dadurch Freiräume. Bereits begonnene Einheiten behalten ihre Entscheidung bis zum Abschluss. Einheiten sind insbesondere:

- Vollständige Tonhöhen-/Rhythmuszyklen der unabhängigen Sequencer, einschließlich gemeinsamer Perioden ausdrücklich komplementärer Figuren.
- Zusammengehörige Schichtgruppen mit ihren vollständigen Perioden.
- Die vorhandenen zweitäktigen Williams-Rhythmusgruppen und die tatsächlichen mehrtaktigen Barry-Vorlagen.
- Geplante Bassphrasen, komplette Motivvorkommen einschließlich Varianten und Antworten, freie Liniengedanken sowie die vorhandenen Pop-Hook-Zyklen.
- Ganze vorhandene Taktfiguren bei einfachen Begleitmustern und Akzenten. Frei laufende Standard-Arpeggien verwenden ihre tatsächlichen Konturzyklen einschließlich des nutzbaren Tonumfangs und rhythmischer Perioden. Vorhandene Harmoniegrenzen bleiben maßgeblich; ein langer Liegeakkord erzeugt keine entsprechend lange Bedienblockade.

Die Zulassung wird aus Quelle, musikalischem Beginn, Stil und Kontext deterministisch abgeleitet und für diese Einheit gespeichert. Die Dichte wirkt kontinuierlich auf die Zulassung weiterer Einheiten, nicht auf einzelne Noten einer laufenden Figur. Es gibt keine feste Zahl erlaubter Rollen, keine statistische Aktivitätsquote und keine dauerhaft gesperrte Instrumentenrolle.

## Was musikalisch erhalten bleibt

Gehaltene harmonische Stimmen, verbindliche Bindungen und unabhängige Pedale bleiben als tragende Bestandteile erhalten. Auch eine über AR gebrochene zweite Polychord-Komponente ist Harmonik und darf nicht als beliebige Arpeggio-Verzierung verschwinden. Dissonanzgenehmigungen und Instrumentenprüfungen werden weiter vom vorhandenen Kern ausgeführt.

Ein ausdrücklich vorgegebener Basston bleibt berücksichtigt. Ist er bereits durch den vorhandenen gebundenen Langbass vertreten, muss deshalb nicht zusätzlich die gesamte Kurzbasstextur unvermindert spielen. Keine neuen Bassnoten oder Ersatzakkorde werden hinzugefügt.

Die Gewichtung der verbleibenden Ausgestaltung berücksichtigt den tatsächlich verfügbaren Träger, selbständige gegenüber akkordgebundenen Sequencer-Figuren, bereits sparsam komponierte Quellen und bestehende Gruppen. Dadurch unterscheiden sich die acht Stile weiterhin durch ihr eigenes Material und ihre vorhandenen Strategien. Es gibt keine zweite Kompositionsengine und keine starre „bei niedriger Dichte immer Bass/Arp/Melodie ausschalten“-Liste.

Bei 0 % bleibt die Komposition möglichst sparsam. Ein erster verfügbarer musikalischer Träger wird zugelassen; gehaltene Klangträger können bestehen bleiben, rhythmische Träger und weitere charakteristische Gedanken können mit Pausen auftreten. Auch vollständige Pausen zwischen Gedanken sind zulässig. Keine der geprüften Produktionsfassungen wurde über ihren gesamten Lauf vollständig stumm.

## Organische Änderungen und Benutzerentscheidungen

Eine Dichteänderung setzt weder den Transport noch die musikalische Identität zurück. Sie löst keine neue Wendungsauswahl aus und erzwingt keine Note-ons oder Note-offs. Absenken lässt begonnene Figuren enden; Aufdrehen beginnt eine zuvor ausgesparte Figur am nächsten geeigneten vollständigen Einsatz, statt mitten in ihre Tonfolge einzuspringen. Die Reaktionszeit hängt deshalb von der tatsächlichen Figurenlänge ab.

Manuelle Flächen-/Bass-/Arpeggio-Spielweisen, bewusstes Nicht-Folgen, Solo und ausdrücklich positiv angehobene Rollenintensitäten haben Vorrang. Mute und Instrumentengrenzen gelten weiterhin uneingeschränkt. Wenn der Anwender sämtliche Spielweisen ausdrücklich festlegt, kann die Dichtewirkung entsprechend kleiner sein. Der manuell programmierte Drum-Sequencer wird nicht nachträglich umgeschrieben oder zerlegt.

HARMONIE HALTEN schützt weiterhin die tatsächliche Harmonik; DICHTE verändert ihre Ausgestaltung. Eigene Akkordfolgen laufen durch denselben Pfad. ALTERNATIVE und ZURÜCK verwenden den aktuellen Dichtewert und die vorhandene musikalische Zulassung. Ein wegen Dichte nicht ausgeführtes Motiv erhält keinen fiktiven Eintrag als „gehört“. Die Reservierungen für Motive/Antworten berücksichtigen deren Dichtezulassung.

Im freien, unbegrenzten Betrieb bleibt die vorhandene Entwicklung aus tatsächlich gehörtem Material aktiv. Eine andere Aufführung kann dadurch spätere natürliche Auswahlentscheidungen beeinflussen. Das ist von einem durch den Regler ausgelösten unmittelbaren Harmonie-/Identitätsreset zu unterscheiden. Unter identischer gebundener Harmonik werden die CC-Verläufe exakt verglichen; DICHTE ist keine CC-Absenkung.

## GUI, Automation und Zustand

Ein einziger Regler **DICHTE** verwendet exakt die frühere ABWECHSLUNG-Position: Label `(422,222,150,18)`, Slider `(418,240,160,24)`. Bestehende horizontale Prozentdarstellung und beide Themes. TAKT, SWING und das quadratische **208×208**-XYZ-Feld bleiben unverändert.

Host-Parameter-ID **`dichte`**, normalisierter Wert 0–1, automatisierbar, Standard 1. Der Wert wird über APVTS im Projekt gespeichert und beim Laden sowie im MIDI-Export übernommen. Ein Zustand ohne Dichteparameter verwendet 100 %. Unabhängige Instanzen behalten eigene Parameter und eigene Ausführungsentscheidungen.

`Settings::density` ist die gemeinsame Steuerstelle für den Kompositionskern. Ein späterer Custom Builder oder STROMSCHLAG LIVE kann denselben regulären Parameter verwenden. Keine dieser Folgefunktionen ist hier implementiert.

## Gezielte Abnahme und Hörmaterial

Der verbindliche Prüfstand und die genauen Quellenkennungen stehen in [QUALIFICATION.json](auftrag07/QUALIFICATION.json). [Musikalische Messwerte und A/B-Höranleitung](auftrag07/MUSICAL_COMPARISON.md) unterscheiden tatsächliche Note-ons, klingende Ausgänge, Pausen und die erhaltene Harmonik.

Drei abschließende gezielte Gruppen bestanden: `CompositionDensity`, `CompositionDensityMaximum`, `ProcessorDensity`. Die unveränderten 100-%-Prozessorprüfungen HarmonyLock/Alternatives und die bereits bestandene GUI-Prüfung beider Themes wurden wiederverwendet. Die betroffenen Pfade wurden nach den letzten Kontur-/Seek-Korrekturen erneut geprüft. Kein neuer vollständiger Prüflauf behauptet.

Prüfumfang:

- 100 % gegen den eingefrorenen Ausgangsstand: vollständige geordnete Note-/CC-Ströme aller acht Stile an drei statischen Positionen und einer kontinuierlichen XYZ-Fahrt.
- Tatsächliche Produktionsausgabe bei 0/25/60/100 %, hohe Intensität und Unruhe eingeschlossen. Kein erzwungener Katalogindex.
- Kontinuierliche Dichteautomation mit Swing, Loop, Stop und 128/1024 Samples; zusätzlich 3/8, 5/8 und 7/8.
- Vollständige tatsächlich gespielte Motivwiederkehr bei 0 %, unverändertes gespeichertes Original und vollständige notwendige Polychord-Komponenten.
- Explizite Spielweisen/Solo, Mute, eingeschränkte Register und Benutzeroktaven, eigene gebundene Akkorde, Notenbilanz und Audio-Heapwächter.
- Tatsächlicher Plugin-Prozessor: Parameter, unabhängige Instanzen, Projektzustand, reduzierte Dichte mit Harmony Lock, ALTERNATIVE/ZURÜCK und Live-/Export-Gleichheit einschließlich Noten und CCs.
- Echte GUI-Bedienung/Host-Aktualisierung und Aufnahmen beider Themes.

Gemäß Entwicklungsrhythmus ausschließlich gezielte lokale Prüfungen. Kein vollständiger CI-/Windows-/Sanitizerzyklus, kein Installationspaket, kein Release. Die musikalische Hörabnahme durch den Anwender bleibt erforderlich.

## Grenzen

Die Ausgestaltung wird nicht linear auf eine bestimmte Notenzahl oder Auslastung skaliert. Bei gehaltenen komplexen Klangobjekten bleiben mehrere notwendige Stimmen hörbar; bei rhythmisch aufgebauten Spielarten entstehen eher längere Pausen zwischen vollständigen Figuren. Eine höhere Dichte kann einen anderen natürlichen Entwicklungsverlauf ergeben; einzelne Rollen müssen nicht in jedem kurzen Messfenster monoton mehr Note-ons besitzen.

Manuelle Entscheidungen, erforderliche harmonische Komponenten und musikalisch bereits begonnene Gedanken können die kurzfristige Reduktion begrenzen. DICHTE ist kein Not-Aus und kein Ersatz für Mute. Bestehende Grenzen kalter Seek-Vorgeschichte und kleiner Audio-Blockbudgets bleiben bestehen; keine neue harte Echtzeitgarantie.

Keine Quelle, kein Profilgewicht und kein musikalisches Vokabular entfernt oder ergänzt. Keine Umsetzung von Auftrag 08. Nach Abschluss auf MERKEN und Custom Style Builder warten.
