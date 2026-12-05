# Reproduktion der kontrollierten Morphing-Hörstudien

Basis: be37df5, Source `5061952000ed9e62a3d960128b17f68b26ee503b`, V9 plus akzeptierter Cachefix. Keine V11-Regel.

```sh
python3 docs/development/4.0/musical-morphing/build.py /tmp/musical-morphing-study
python3 docs/development/4.0/musical-morphing/analyze.py /tmp/musical-morphing-study/probe
```

Python 3 und `/usr/bin/c++` mit C++17 genügen. Keine JUCE-/Plugin-/Windows-Kompilation. Der Builder kopiert Produktionsheader mittels `Tests/ExecutionFixtures.py`. Nur diese Kopie erhält `members.inc`, eine einzige explizite gemeinsame Harmonieprojektion und Aufrufstellen zur koordinierten Übergabe. Die Produktion wird nicht geändert. `provenance.json` protokolliert Source-/Datenbäume sowie Hashes der Studienquellen. Der Builder verlangt den akzeptierten Cachefix und lehnt V11 ab.

Die Quellenpalette ist absichtlich kontrolliert. `interpretationPick()` und `maybeSwitch()` in der Kopie überlassen die Entscheidung der ausdrücklich gewählten Studie. Das ist kein Beweis einer bereits fertigen automatischen globalen Nachbarschaftsauswahl und keine neue Materialerhaltung im Produkt. Alle Rollen lesen dieselbe `W()`-Ansicht. Sie hat Studienidentität `custom`; Spender und Teilübernahmen sind separat in `CONTRACTS.json` ausgewiesen. Es laufen nie zwei Generatoren parallel.

CLI: `probe mode contract route bars [block] [key] [grid]`.

- mode 1: diskrete Endpunkte D mit vorhandener Stimmführung. mode 2: musikalischer Zwischenpfad M mit derselben Stimmführung. mode 0 ist eine unmodifizierte Auswahlreferenz bei gleichen Studien-Settings, nicht Teil der hier veröffentlichten festen Palettenabnahme.
- contract 1/2/3: siehe `CONTRACTS.json` und Hauptbericht.
- route 0: A halten. 1: A→B ab Viertelnote8 bis64. 2: Hin-/Rückfahrt ab8, 32Viertel je Richtung. 3: Sprung auf B bei8,375, A bei20,375, B bei32,375. 4: rasche Zwischenziele bei8,375/9,375/10,375/11,375. 5: mittlere Position ab8,375.
- key 0–11, Standard D=2; grid 0=Schlag, 1=Takt, 2=zwei, 3=vier Takte.

Die Steuereingaben werden alle0,125Viertel vorgegeben und am vorhandenen `changeDeadline()` übernommen; die Deadline wird durch weitere Eingaben nicht nach hinten geschoben. Dies isoliert eine musikalische Zielübernahme am Raster. Die produktive GUI-Parameteranbindung wird damit nicht implementiert. Die Studien deaktivieren Trägheit und Vordergrundrollen, nicht die vorhandenen Aktivierungsschwellen.

Rohformat:

- `I,sample,raw_progress,deadline_tick`: tatsächlicher Steuerwunsch und erlaubter Termin.
- `M,tick,progress,slots,slot,root,type,bass_cell,harmony_changed,bass_changed,bass_origin,bass_entered`: Entscheidung am Termin. bass_cell 0=gehalten, 1=Taktakzent, 2=Halbe. Gleiche wirksame Eigenschaften erzeugen keine neue Ausführung.
- `E,sample,kind,channel,key,value,output`: tatsächliche Ereignisse, kind0=Note/1=CC.
- `S,sample,x,y,z,progress,slot,root,type,mask,wendung_tick,scene_tick,bass_phase_tick,bass_cell,on[6]`: beobachteter Zustand alle0,25Viertel, jeweils am Ende des vorigen Verarbeitungsintervalls.

`RAW.zip` enthält alle36 Hauptfälle einschließlich vollständiger Zustandsbeobachtungen. `RESULTS.json` enthält nur Zustandsänderungen sowie die vollständigen Entscheidungspunkte, damit es lesbar bleibt. Die Validierung prüft davor alle Zustandsbeobachtungen. Vorhandene autonome Akkordwechsel werden über Slot/Root/Typ getrennt vom Eingriff ausgewertet.

Die Eintrittsartikulation des neuen Bassmusters beginnt am Termin und geht danach in die bestehende metrische Phase über. Bei einer Harmonieänderung wird ein notwendiger neuer Basston ebenfalls sofort übernommen, die zukünftige metrische Phase bleibt erhalten. Unveränderte gültige Basstöne bleiben in der gespielten Lage. Rollen-Endzeiten werden an die neue harmonische Struktur angepasst. Das ist Teil des expliziten musikalischen Übergabevertrags, keine verzögernde Stabilisierung.

Jede bewegte Ausgabe wird mit dem Nichtstun derselben Variante verglichen. Schnelle vollständige Sprünge von D und M müssen vollständig MIDI-identisch sein. Für P3 müssen auch die übrigen Routen identisch sein, weil keine weitere Zwischenstufe musikalisch behauptet wird. Die zehn ausgewählten SMFs enthalten unveränderte generierte Ereignisse einschließlich CC und werden vollständig zurückgelesen.

Höranleitung: `LISTENING.txt`. Kein Produktparameter, keine automatische Künstlergrammatik, keine akustische Qualitätsabnahme und keine umfassende Transport-/GUI-/Live-/Export-Prüfung.
