# Entscheidungsvorlage: Fortsetzen, Seek und dieselbe Idee neu beginnen

5. Dezember 2026. Grundlage: [Transportuntersuchung](TRANSPORT_BEHAVIOR_AUDIT.md) und die separat korrigierten [Zeit-/Kontextfehler](TRANSPORT_RESTART_FIXES.md). **Historische Entscheidungsvorlage: inzwischen vom Anwender freigegeben und [implementiert](TRANSPORT_SEMANTICS_IMPLEMENTATION.md). Die folgenden Gegenwartsangaben beschreiben den damaligen Entscheidungsstand.**

## Empfehlung

STROMSCORE sollte eine zusammenhängende musikalische Aufführung verwalten: ihr Material, ihre musikalische Position und ihre tatsächlich begonnenen Figuren. STOP beendet deren physisch klingende Noten, bewahrt aber eine weiterhin gültige musikalische Fortsetzung. Ein bewusster Neubeginn startet dieselbe geeignete Idee ab ihrem ersten Akkord. Ein Seek sucht eine Position innerhalb der bekannten Aufführung auf.

Diese Absichten sollten im vorhandenen Generator durch klarere Eintrittsentscheidungen unterschieden werden. Ein zweiter Generator, eine parallele musikalische Uhr, eine neue Sitzungsarchitektur oder verschiedene DAW-/Live-Engines sind dafür nicht erforderlich. Die bestehenden Material-/Planungszustände und Zeitanker sind weitgehend vorhanden. Die aktuelle Steuerung muss allerdings an einer Stelle entscheiden, ob sie diese behält, positionsbezogen rekonstruiert oder bewusst neu beginnt.

## Bewertung des aktuellen Mischverhaltens

Der bisherige Ablauf kombiniert bei praktisch jedem PLAY drei unterschiedliche Entscheidungen: neue Szene und neuen Aufbau beginnen, Motiv-/Entwicklungsgeschichte löschen, Harmonie nach absoluter Projektphrase beziehungsweise alter unabhängiger Eintrittsphase auswerten. Ein gehaltenes Material bedeutet dabei noch nicht dieselbe musikalische Aufführung.

Jede dieser Fähigkeiten hat einen sinnvollen Anwendungsfall. Ihre automatische Kombination ist als allgemeines STOP/PLAY-Verhalten musikalisch schwer nachvollziehbar:

- Ein Pausieren mitten im Gedanken kann dessen Motiv und Wiederkehrplanung löschen, während die Harmonie weiter hinten einsetzt.
- Eine neu gewählte Stimmung kann beim nächsten PLAY ihren harmonischen Anfang überspringen, obwohl Aufbau und Szene frisch beginnen.
- Beim freien Live-Spielen wird die beliebige DAW-Taktnummer zum unbeabsichtigten Gestaltungsparameter.
- Der Anwender kann weder verlässlich dieselbe Idee fortsetzen noch verlässlich deren Anfang neu spielen.

**Als Standardmodell sollte diese Mischung deshalb abgelöst werden.** Die absolute DAW-Zeit bleibt für Seek, Loop, Aufnahme und Synchronisation maßgeblich; sie muss nicht zugleich die musikalische Anfangsabsicht jeder neuen Szene festlegen.

## Vorgeschlagene Zuordnung

| Vorgang | Musikalische Absicht | Material und Planung | Zeitbezug |
|---|---|---|---|
| STOP, dann PLAY an derselben Position; Stil/Tonart/Paletteninhalt weiterhin passend | Fortsetzen | Gültige Wendung, Motivgedächtnis, Wiederkehr, begonnene Figuren und autonome Entwicklung behalten. Physische Noten bei STOP freigeben, am Wiedereinstieg sicher rekonstruieren. | Bisherige harmonische und Figurenphase behalten. Kein neuer Aufbau allein wegen der Pause. |
| Im Stillstand von einer späteren Position zum Projektanfang zurückkehren, dann PLAY | Bewusster neuer Durchlauf derselben Idee | Aktuelle geeignete harmonische Idee und gewähltes Ausgangsmaterial erhalten. Ihre Aufführungsplanung ab Anfang neu beginnen; Wurf unverändert. | Slot 1 der konkreten Wendung bei Projektposition 0. Die vollständigen notierten Dauern beginnen dort. |
| Cursor innerhalb des Projekts versetzen; keine ausdrückliche neue Idee | Seek | Vorhandene bekannte Aufführung am Ziel rekonstruieren. Erhaltene echte historische Informationen nutzen, unbekannte Vorgeschichte nicht erfinden. | Bestehende Zeitanker und absolute Zielposition auswerten. Ein Seek darf einen späteren Slot ergeben. |
| Positionssprung oder Loop während laufender Wiedergabe, auch über Projektposition 0 | Seek/Loop | Bestehende musikalische Entwicklung und erfolgreiche Wiedereinstiegsregeln erhalten. Kein pauschaler neuer Aufbau pro Loop. | Projektposition und gültige musikalische Zyklusphasen verwenden. Ein Loop ist kein impliziter Befehl für neues Material. |
| Stilwechsel im Stillstand, danach PLAY | Neue Aufführung im neuen Stil | Alte stilgebundene Planung verwerfen, vorhandene Auswahlregeln für geeignetes neues Ausgangsmaterial verwenden. Kein neuer Wurf nötig. | Neu ausgewählte Wendung ab Slot 1 am tatsächlichen Wiedergabebeginn. |
| Tonartwechsel im Stillstand, danach PLAY | Neue Aufführung der transponierten Idee, soweit geeignet | Katalogidee möglichst erhalten und transponieren; absolute eigene Akkordgrundtöne gemäß ihrer bestehenden Benutzervorgabe behandeln. Alte absolute Noten-/Pedalansprüche nicht übernehmen. | Vorgeschlagen: ebenfalls Slot 1 am neuen Beginn. Diese Bedienregel ist ausdrücklich noch zu entscheiden. |
| XY/UNRUHE/DICHTE im Stillstand verändern | Ausgestaltung oder neue musikalische Absicht gemäß vorhandenen Regeln | Geeignetes Material darf erhalten bleiben. Eine reine Ausdrucks-/Dichteänderung soll nicht automatisch alle Motive löschen. Ungeeignet gewordenes Material durch die bestehende Auswahl ersetzen. | Kein pauschaler Neustart aufgrund jedes Parameterwerts. Tatsächlicher Materialwechsel und Fortsetzung werden getrennt bewertet. |
| Frische Instanz ohne bekannte Aufführung, PLAY an beliebiger DAW-Position | Neuer musikalischer Anfang | Geeignetes Ausgangsmaterial nach aktuellen Einstellungen bestimmen. | Empfohlen: Slot 1 am tatsächlichen Start, statt eine unbekannte Aufführung aus der absoluten Taktnummer vorzutäuschen. |

Der Vorschlag für den Projektanfang gilt bewusst für den beobachteten Übergang **Stillstand → PLAY nach Positionswechsel auf null**. Laufendes Loopen über null bleibt positionsbezogen. So wird die bisherige Loop-Funktion nicht für einen Neustartbefehl umgedeutet.

Ein erster Akkord ist der erste Akkord der gewählten Vorlage. Er muss keinen Grundakkord oder Grundton der Benutzertonart enthalten.

## Gleiche Idee wieder ab Anfang spielen

Materialwahl und Aufführungsbeginn müssen getrennt werden. Ein Neustart soll keine neue Zufallsentscheidung anfordern. Die vorhandene aktuelle Interpretation beziehungsweise die ausgewählte Harmonie und deren geeignete Figuren bilden das Ausgangsmaterial. Ihre Zeitanker und zeitabhängigen Verwendungen beginnen erneut; anschließende musikalische Entwicklung bleibt möglich.

MERKEN/CUSTOM liefert bereits dauerhaft benanntes Material. ALTERNATIVE und ZURÜCK liefern bereits explizite Interpretationen. Für eine gewöhnlich automatisch gewählte Idee sind die vorhandenen Material-/Interpretationsdaten ebenfalls nutzbar; dafür muss nicht heimlich eine zusätzliche CUSTOM-Palette angelegt werden. Eine neue Kopie sämtlicher Notenpläne oder eine zweite Materialbibliothek ist nicht nötig.

HARMONIE HALTEN bleibt eine **Materialbindung**. Es soll weder zur versteckten Transporttaste werden noch die Dauern einer neu begonnenen Aufführung verfälschen. ALTERNATIVE und ZURÜCK behalten ihre eigenständige Materialfunktion. NEU WÜRFELN bleibt eine bewusste Auswahländerung.

Für exakt identische Gesamtaufführungen müssen auch der Steuerungsverlauf und die sonstigen Eingaben gleich sein. Eine MIDI-Aufzeichnung bleibt die verlässliche feste Fassung einer bereits gespielten Aufführung.

## Grenzen der Hostinformation und offene Entscheidungen

**Gleiche Eingangsmeldungen erlauben keine zuverlässige Unterscheidung verschiedener Benutzerabsichten.** Ein zweiter STOP ohne Positions-/Resetänderung ist keine neue Hostinformation. Auch „am gleichen Ort fortsetzen“ und „am gleichen Ort dieselbe Idee neu beginnen“ können exakt dieselbe Folge aus `playing=false/true` und gleicher PPQ erzeugen.

Deshalb sollte zuerst die vorhandene Geste „im Stillstand zum Projektanfang, dann PLAY“ als nachvollziehbarer Neubeginn festgelegt und geprüft werden. Der erste kleine Schritt braucht keinen zusätzlichen kreativen Regler und keine vorschnell neue Taste. Ein Neubeginn an einer **beliebigen unveränderten** Position benötigt dagegen eine tatsächlich unterscheidbare Absicht. Diese lässt sich nicht durch einen erfundenen STOP-Zähler oder einen weiteren Wahrscheinlichkeitsmechanismus ersetzen.

Für die endgültige Umsetzung bleiben drei Bedienentscheidungen offen:

1. Soll auch ein kalter DAW-Start mitten im Projekt die neue Idee von Slot 1 etablieren? Die Empfehlung lautet ja, sofern keine bekannte Aufführung beziehungsweise kein verlässlicher musikalischer Projektanker vorliegt. Ein positionsidentischer Nachbau früherer Musik setzt gespeicherten Kontext oder aufgenommenes MIDI voraus.
2. Soll ein Tonartwechsel im Stillstand immer einen Anfang ab Slot 1 auslösen oder bei gebundener Idee deren Phase transponiert fortsetzen? Die Tabelle empfiehlt den vom Auftrag genannten Neubeginn, macht dies aber nicht zu einer bereits beschlossenen Produktregel.
3. Wird ein Neustart derselben Idee an beliebiger laufender oder unveränderter Position tatsächlich gebraucht? Erst dann ist zu entscheiden, welches bestehende eindeutig bedienbare Signal oder welche kleine explizite Aktion diesen Wunsch vermittelt. Keine Zweckentfremdung von HARMONIE HALTEN oder ALTERNATIVE.

Ein Host-Reset ist eine technische Rücksetzung, keine zuverlässige musikalische Benutzerabsicht. Wenn der Host gültigen Fortsetzungszustand zerstört, muss das Plugin sicher kalt rekonstruieren. Es sollte daraus weder einen neuen Wurf noch vermeintlich bekannte vergangene Motivereignisse ableiten. Eine native Studio-One-Aufzeichnung der tatsächlichen STOP-/Cursor-/Resetfolge bleibt für diese Zuordnung sinnvoll.

## DAW und freies Live-Komponieren

In der DAW müssen Aufnahme, Loop, metrischer Bezug und reproduzierbare Positionssprünge zuverlässig bleiben. Im Live-Spiel soll eine ausgewählte Idee an einer beliebigen laufenden Projektposition musikalisch verständlich beginnen können. Beides lässt sich durch dieselben Material- und Zeitanker ausdrücken; verschiedene Instrumentierungen oder Künstler benötigen dafür keine eigene Transportorganisation.

XYZ-Fahrten bleiben kontinuierliche musikalische Eingriffe. Sie werden weder als STOP noch als neuer Szenenbeginn behandelt. Die musikalische Öffnung, organische Materialwechsel, phasentreue Figuren, lokale Tonbindungen und sichere Rollenwiedereinstiege bleiben erhalten. Ein Seek beendet und rekonstruiert notwendige physische Ansprüche; eine Pause konserviert gültige musikalische Absichten. Transportentscheidungen sollen nicht durch neue globale Rollensperren oder zusätzliche Stabilisierungsschichten kaschiert werden.

Der Export sollte einen reproduzierbaren neuen Durchlauf des ausgewählten Materials ab dessen Anfang liefern. Er darf keine zufällig alte Live-Pausenposition übernehmen. Änderungen dieses Vertrags wären zusammen mit der künftigen Eintrittssemantik gezielt gegen den tatsächlichen Live-Prozessor zu prüfen; der aktuelle Fehlerpatch ändert die Exportstrategie nicht.

## Begrenzte Reihenfolge nach einer Entscheidung

1. Die hier separat nachgewiesenen Zeit-/Folgekontextfehler sind zuerst korrigiert und getestet.
2. Fortsetzen am unveränderten Ort von Seek im bestehenden Wiederanlaufzweig trennen. Bestehende gültige Pläne erhalten; MIDI-Notenfreigabe bleibt unverändert sicher.
3. Den vereinbarten Neubeginn derselben Idee über die vorhandene Projektanfangs-Geste und Stil-/Tonartwechsel anbinden. Materialwahl und Zeitpunkt des ersten Slots getrennt prüfen.
4. Erst danach über eine möglicherweise benötigte zusätzliche Neustartaktion für freies Live-Spiel entscheiden.

Gezielte Abnahme: eine nach Feldfahrt ausgewählte Wendung mit Motiv stoppen/fortsetzen, dieselbe Idee über Projektanfang erneut spielen, warme und kalte Seeks, Loop über null, Einstellungswechsel im Stillstand, CUSTOM und Hold, mehrere Instanzen sowie echte Live-/Exportvergleiche. Gleiche Idee, gültige Figuren und musikalisch verständliche Einstiege sind die Kriterien; keine Wechsel- oder Notenquote.

**Die Entscheidung ist erfolgt; der aktuelle Umsetzungs- und Prüfstand steht im [Implementierungsbericht](TRANSPORT_SEMANTICS_IMPLEMENTATION.md).**
