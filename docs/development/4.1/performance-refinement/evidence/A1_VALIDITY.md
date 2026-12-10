# A1 – Gültigkeitsnachweis vor der Ausführung

Einziger Produktunterschied: Die innere Gruppenprüfung stoppt, sobald das bestehende Gruppenprädikat false ist. Ranking, Kandidatenreihenfolge und sämtliche ausgeführten erfolgreichen Gruppenprüfungen bleiben gleich.

Die transitive Kette layerFits → layerRoute/layerPolyphony/layerRangeShift/layerPitch/layerBoundVoicing → locate/chordFor/SourceVoicing/Passing-Prädikat liest nur vorhandene Pläne, Settings, aktuelle Harmonie, Instrumentenverträge und Quellen. Kein noteOn/removeActive, Recording, Gedächtnisupdate oder fortschreitender RNG. layerFits-Placement ist in dieser Gruppenprüfung nullptr. Alle tatsächlichen Pass-Bedingungen bleiben vollständig geprüft.

Die einzigen potenziellen indirekten Schreibvorgänge sind vorhandene rein abfragegebundene Passing-Memo-Einträge. Deren Werte stammen aus unveränderter Harmonie/Settings und dürfen bei späterem Bedarf unverändert erneut berechnet werden. authoredRhythmCache wird auf dieser Kette nicht aufgerufen. harmonicPlan, Eintritshistorie und Notenansprüche werden nicht geändert. Die folgenden Hash-/Zustandsvergleiche sind zusätzliche experimentelle Absicherung, kein Ersatz für diese Abgrenzung.
