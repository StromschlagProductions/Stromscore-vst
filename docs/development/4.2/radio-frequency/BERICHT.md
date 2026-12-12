# RADIO – Stilwechselhäufigkeit

Grundlage: praktisch abgenommenes e942935, Branch develop/stromscore-4.2.

Ein zusätzlicher Regler direkt unter „Automatische Stilwechsel erlauben“, 0–100 %, Selten/Häufig, Standard50%. Ohne Rotation deaktiviert und optisch gedimmt. Nur der eingebettete RADIO-Dialog wird entsprechend höher, keine Änderung der Hauptoberfläche.

Skalierung: untere Zielzeit `128 * 2^(-4*f)` Takte, obere doppelt so lang, f=0..1. Damit exakt128–256 /64–128 /32–64 /16–32 /8–16 Takte an den fünf Vorgaben. Die ausgewählte Wartezeit orientiert sich am vorhandenen Acht-Takt-Phrasenraster. Bei Zwischenwerten beträgt die Rundungsabweichung höchstens vier Takte. Das vermeidet einen Sprung zu starren Abständen z.B. bei99%. Die zeitliche Stichprobe wird auf die nächstliegenden Phrasendauern abgebildet; dadurch bleiben auch bei100% unterschiedliche8-/16-Takt-Wartezeiten möglich. Der vorhandene musikalische Eignungsindikator bleibt unverändert. Eine noch ausstehende geeignete Phrasengrenze kann die Zielzeit verlängern; keine künstlich erzwungenen Wechsel.

Live-Änderung: derselbe relative Zeitstichprobenwert wird auf den neuen Bereich abgebildet. Bisherige Zeit im Stil und das gesamte Erkundungsgedächtnis bleiben erhalten. Ist die neue Wartezeit schon erreicht, erfolgt der Wechsel an der nächsten geeigneten Grenze. Keine neue Start-/Reset-Operation. XY-Geschwindigkeit, Verweildauer, Intensität und UNRUHE bleiben unabhängig.

Die erste Zeitstichprobe wird aus dem bestehenden RADIO-Seed abgeleitet, ohne dessen Bewegungszufallsfolge zu verbrauchen. Danach wird der bereits bisher verwendete Zufallsaufruf für das nächste Wechselintervall verwendet. Stilgewichtung, Bevorzugung wenig gespielter Stile und der explizite CUSTOM-Ausschluss bleiben unverändert. Bei ausgeschalteter Rotation bleiben XYZ und Bewegungsformen exakt gleich zum Referenzstand, auch wenn die Häufigkeit unterschiedlich eingestellt ist.

Eigenschaft `styleFrequency` im bestehenden RADIO-Projektzustand; fehlt sie in einem älteren Projekt, gilt50%. Aktivierungszustand wird wie bisher nicht automatisch wiederhergestellt. Keine neue DAW-Automationsnummer. Keine Änderungen der musikalischen Engine oder Materialien, keine zusätzlichen Audio-Operationen: im Prozessor sind ausschließlich zwei Zeilen der Zustandsspeicherung/-wiederherstellung erweitert. Die Intervallberechnung erfolgt nur im NRT-Performer beim Start, nach Stilwechseln oder bei Änderung des Reglers. Kein zusätzlicher Timer oder Katalogscan.

Gezielte Prüfungen: sieben Häufigkeiten einschließlich37% und99% über jeweils10000Takte, unterschiedliche Intervalle, alle elf Stile, kein CUSTOM, Bindung an Phrasengrenzen. Live-Erhöhung nach40Takten ohne Verlust beobachteter Materialien. Bestehende achtstündige Performerprüfung unter ASan/UBSan weiter bestanden. Direkter Vergleich mit dem originalen e942935-Performer: drei Seeds, je acht Stunden, Rotation aus, exakt identische XYZ-/Modusfolge. Prozessortest: Speicherung/Wiederherstellung83%, RADIO bleibt nach Laden aus. GUI-Test: Standard50%, deaktiviert ohne Checkbox, Aktivierung und unmittelbare Konfigurationsübernahme75%, beide Themes. Vorhandene Transport-/CUSTOM-/REC-Tests beibehalten.

Windows-Prüfung, Paketprüfung, pluginval Strictness8 und dauerhafter Download werden im abschließenden Auslieferungsnachweis ergänzt. Die bisherigen unveränderten musikalischen Referenznachweise werden weiterverwendet; kein erneuter allgemeiner Audit.

4.1, main, Homepage und Gesamtbundle bleiben unberührt. Kein Release und kein Tag.
