# A2 – geschlossene Passing-Prüfphase

Vorhandene PlanningQueryScope wird ausschließlich innerhalb eines prepareLayers-Aufrufs verwendet. Kein persistenter Cache und keine Wiederverwendung zwischen Audioblöcken oder Planungsevents.

Prädikatabhängigkeiten: tatsächliches W einschließlich Akkordtypen/Wurzeln/Bass/Dauern/Anzahl und Coloration; locked.valid; s.harmonyLock; s.automaticDevelopment; s.passing; s.follow[Fläche/Bass]; contextualEntrance mit den unveränderten Quellenvoicings, Policy-Bindings, Profil und Pedalpolitik. Alle bleiben über den gesamten Aufruf unverändert. phase/nowTime/cur/genre/current werden nicht neu gesetzt. Die gekapselte Bass-/Gruppen-/Claimverwaltung ändert weder diese Daten noch deren Bedeutung. layerFits/locate erreichen keinen authoredMotif-Selektor, Motivaufnahme oder Wiederkehrmutation.

Vorhandene Pointerprüfung (Besitzer + exaktes Settingsobjekt) bleibt aktiv; abweichende Settingsreferenzen verwenden den unveränderten uncached-Pfad. Rückgabe/early return zerstört den Stack-Scratch und stellt vorherige Scratchreferenz wieder her. Kein Heap, keine Locks, keine neue Zeitbasis und keine veränderte Ereignisreihenfolge.

A1 bleibt getrennt vergleichbar. Kandidat A2 muss gegen dieselben1869 Verläufe und anhand uninstrumentierter Messungen sowohl gegen A1 als auch gegen die Ausgangs-Runtime geprüft werden.
