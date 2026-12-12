# RADIO – Stilwechselhäufigkeit

Grundlage: praktisch abgenommenes e942935, Branch develop/stromscore-4.2.

Ein zusätzlicher Regler direkt unter „Automatische Stilwechsel erlauben“, 0–100 %, Selten/Häufig, Standard 50 %. Ohne Rotation deaktiviert und optisch gedimmt. Nur der eingebettete RADIO-Dialog wird entsprechend höher, keine Änderung der Hauptoberfläche.

Skalierung: untere Zielzeit `128 * 2^(-4*f)` Takte, obere doppelt so lang, f=0..1. Damit exakt 128–256 / 64–128 / 32–64 / 16–32 / 8–16 Takte an den fünf Vorgaben. Die ausgewählte Wartezeit orientiert sich am vorhandenen Acht-Takt-Phrasenraster. Bei Zwischenwerten beträgt die Rundungsabweichung höchstens vier Takte. Das vermeidet einen Sprung zu starren Abständen z.B. bei 99 %. Die zeitliche Stichprobe wird auf die nächstliegenden Phrasendauern abgebildet; dadurch bleiben auch bei 100 % unterschiedliche 8-/16-Takt-Wartezeiten möglich. Der vorhandene musikalische Eignungsindikator bleibt unverändert. Eine noch ausstehende geeignete Phrasengrenze kann die Zielzeit verlängern; keine künstlich erzwungenen Wechsel.

Live-Änderung: derselbe relative Zeitstichprobenwert wird auf den neuen Bereich abgebildet. Bisherige Zeit im Stil und das gesamte Erkundungsgedächtnis bleiben erhalten. Ist die neue Wartezeit schon erreicht, erfolgt der Wechsel an der nächsten geeigneten Grenze. Keine neue Start-/Reset-Operation. XY-Geschwindigkeit, Verweildauer, Intensität und UNRUHE bleiben unabhängig.

Die erste Zeitstichprobe wird aus dem bestehenden RADIO-Seed abgeleitet, ohne dessen Bewegungszufallsfolge zu verbrauchen. Danach wird der bereits bisher verwendete Zufallsaufruf für das nächste Wechselintervall verwendet. Stilgewichtung, Bevorzugung wenig gespielter Stile und der explizite CUSTOM-Ausschluss bleiben unverändert. Bei ausgeschalteter Rotation bleiben XYZ und Bewegungsformen exakt gleich zum Referenzstand, auch wenn die Häufigkeit unterschiedlich eingestellt ist.

Eigenschaft `styleFrequency` im bestehenden RADIO-Projektzustand; fehlt sie in einem älteren Projekt, gilt 50 %. Aktivierungszustand wird wie bisher nicht automatisch wiederhergestellt. Keine neue DAW-Automationsnummer. Keine Änderungen der musikalischen Engine oder Materialien, keine zusätzlichen Audio-Operationen: im Prozessor sind ausschließlich zwei Zeilen der Zustandsspeicherung/-wiederherstellung erweitert. Die Intervallberechnung erfolgt nur im NRT-Performer beim Start, nach Stilwechseln oder bei Änderung des Reglers. Kein zusätzlicher Timer oder Katalogscan.

Gezielte Prüfungen: sieben Häufigkeiten einschließlich 37 % und 99 % über jeweils 10000 Takte, unterschiedliche Intervalle, alle elf Stile, kein CUSTOM, Bindung an Phrasengrenzen. Live-Erhöhung nach 40 Takten ohne Verlust beobachteter Materialien. Bestehende achtstündige Performerprüfung unter ASan/UBSan weiter bestanden. Direkter Vergleich mit dem originalen e942935-Performer: drei Seeds, je acht Stunden, Rotation aus, exakt identische XYZ-/Modusfolge. Prozessortest: Speicherung/Wiederherstellung 83 %, RADIO bleibt nach Laden aus. GUI-Test: Standard 50 %, deaktiviert ohne Checkbox, Aktivierung und unmittelbare Konfigurationsübernahme 75 %, beide Themes. Vorhandene Transport-/CUSTOM-/REC-Tests beibehalten.

## Auslieferung

Build **38851cb9112dbabba938da537ba055aa805f4e1a**, [Windows-Lauf 49023601265](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49023601265): **6/6 gezielte Tests bestanden**, echte RADIO-Langläufe, Paketprüfung und **pluginval Strictness 8 SUCCESS**. Die beiden tatsächlichen Läufe ohne Rotation liefern weiterhin identische Zahlen zum e942935-Nachweis: X-MAS 48 Materialzustände/16853 Note-ons, Morricone 14/12144. Mit neuer Standardhäufigkeit 50 % werden in 48 Minuten alle elf Stile und 231 tatsächlich ausgeführte Stil-/Materialpaare mit 18269 Note-ons erreicht. Aus diesen Zahlen wird keine akustische Qualitätsgarantie abgeleitet.

Beide tatsächlichen Windows-GUI-Themes visuell kontrolliert. Der zusätzliche Regler ist ohne Checkbox deutlich gedimmt; der GUI-Test prüft Aktivierung und sofortige Wertübernahme. Keine Änderung der Hauptoberfläche. Native Binärdatei im heruntergeladenen Installations-ZIP bytegleich zum pluginval-Eingang. Deutsche Anleitung und sieben Windows-GUI-Bilder im Plugin-Paket enthalten. ZIP-CRC, Windows-AMD64-PE-Kennung, VST3-Version 4.2 und SHA256 lokal erneut geprüft.

Datei: `download/Stromscore-v4.2-DEV-38851cb-Windows-VST3.zip`.

SHA256: `d1ca1a5791f0445c3dc38b2a8cb0a81fd8b99e63f28418e57c37bf91e8ae1063`.

Vollständige Nachweise unter validation/: Windows-JUnit und Rohtraces, Paketmanifest, pluginval-Protokolle, komprimiertes Jobprotokoll sowie lokale ASan/UBSan- und Gleichheitsbelege. Der permanente direkte Download wurde nach Push anonym mit HTTP 200, identischer SHA256 und gültigem ZIP-CRC geprüft; Nachweis in validation/DOWNLOAD_VERIFICATION.json.

 Die bisherigen unveränderten musikalischen Referenznachweise werden weiterverwendet; kein erneuter allgemeiner Audit.

4.1, main, Homepage und Gesamtbundle bleiben unberührt. Kein Release und kein Tag.
