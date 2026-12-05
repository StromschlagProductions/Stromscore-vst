# Intuitive musikalische Transportsemantik und Tooltip-Einstellung

5. Dezember 2026. Entwicklung auf `develop/stromscore-4.0`, aufbauend auf `4ba32ec`. Die beiden akzeptierten Fehlerkorrekturen aus `ded32cc` sind enthalten. Das offizielle Release 4.0 bleibt unverändert.

## Bedienung

- **STOP, dann PLAY an derselben Position:** Die gültige Aufführung wird fortgesetzt. STOP gibt die klingenden MIDI-Noten frei. Beim Wiedereinstieg werden nötige Noten neu angeschlagen; Wendung, musikalische Phase, fertige Motive und gültige Entwicklungserfahrung bleiben erhalten. Ein einfacher Halt beginnt keinen neuen Aufbau.
- **Im Stillstand zum Projektanfang zurückkehren, dann PLAY:** Die aktuelle passende musikalische Idee beginnt mit ihrem eigenen ersten Akkord. Der Wurf bleibt gleich. Dieser Akkord muss nicht der Grundakkord der Tonart sein. Die zeitliche Aufführung beginnt neu; ihre frühere Motivgeschichte wird dabei nicht als bereits gespielte Vorgeschichte übernommen.
- **Cursor innerhalb der bekannten Aufführung versetzen oder laufender Loop:** STROMSCORE rekonstruiert die Zielposition aus den verfügbaren musikalischen Zuständen. Das kann ein späterer Akkordslot sein. Ein laufender Loop über null ist kein automatisch neuer Wurf und kein genereller Szenenneubeginn.
- **Stil oder Tonart im Stillstand ändern:** Beim nächsten PLAY beginnt die neue Aufführung an der tatsächlichen Startposition mit ihrem ersten Akkord, auch mitten im Projekt. Alte absolute Pedal- oder Melodietöne werden nicht übernommen.
- **XY oder UNRUHE im Stillstand ändern:** Weiterhin passendes Material darf weitergehen. Muss die Engine anderes Material auswählen, beginnt dessen neue Aufführung am nächsten PLAY musikalisch am Anfang. Dafür gelten die vorhandenen Eignungs- und Halteregeln, keine zusätzliche Auswahlautomatik.
- **HARMONIE HALTEN** bindet geeignetes Material, ist aber keine Transporttaste. **ALTERNATIVE**, **ZURÜCK** und **WÜRFELN** behalten ihre Materialfunktionen. Ein neuer Wurf im Stillstand beginnt beim nächsten PLAY eine neue Aufführung; er wird nicht durch die alte Idee verdeckt. CUSTOM und JAM verwenden denselben Transportpfad.
- **Vorhören:** Eine tatsächlich gehörte geeignete Vorschauidee kann beim anschließenden Hoststart mit ihrem ersten Akkord verwendet werden. Die Vorschauuhr wird nicht zur Hostuhr. Export rendert weiterhin einen neuen, reproduzierbaren Durchlauf ab Anfang mit den aktuellen Einstellungen und ohne vergangene Hostautomation.

### Tooltips

Im vorhandenen Hilfefenster **?** steht oben **Tooltips anzeigen**. Neue persönliche Einstellungen beginnen mit aktivierten Tooltips. Ausschalten blendet einen sichtbaren automatischen Tooltip unmittelbar aus und verhindert weitere automatische Tipps, auch über dem XY-Feld und in Unterdialogen. Die Hilfe bleibt lesbar; die Texte werden nicht gelöscht. Einschalten stellt die automatische Anzeige wieder her.

Die Einstellung gilt für die Plugin-Editoren desselben Prozesses und wird als persönliche Oberflächeneinstellung gespeichert. Sie ist kein DAW-Parameter und gehört nicht zu Presets oder Projekten. Projektladen darf sie nicht überschreiben. Windows: persönlicher Anwendungsdatenordner unter `Stromschlag Audio/STROMSCORE UI.settings`; macOS: `Application Support`; Linux: `$XDG_CONFIG_HOME` beziehungsweise `~/.config`. Bereits separat laufende Hostprozesse werden nicht durch einen Dateiwächter synchronisiert; neue Prozesse lesen den gespeicherten Wert.

## Technische Umsetzung

`Generator::process()` unterscheidet Fortsetzen, bekannte Positionsrekonstruktion und neue Aufführung im bestehenden Wiederanlaufzweig. Die Klassifikation verwendet den letzten tatsächlich gespielten Einstellungsstand, `lastPpqEnd`, den aktuellen Materialzustand und das bereits vorhandene `sceneTime`. Stillstandsblöcke ersetzen den letzten gespielten Kontext nicht durch einen vermeintlich bereits gehörten neuen Zustand.

`sceneTime` ist nun zugleich der präzise gemeinsame Aufführungs-/Phrasenursprung in 960-PPQ-Ticks. `phraseOf()`, `phraseBegin()`, `locate()`, `ensurePhrase()` und die Interpretationsspanne verwenden ihn. Die absoluten DAW-Schlag-/Taktraster und dimensionslosen Muster-/Zufallsindizes bleiben eigenständig. Ein Kaltstart bei PPQ 13,375 beginnt deshalb mit der vollständigen notierten Dauer des ersten Akkords statt einem zufälligen späteren Slot. Es entsteht keine zweite Uhr und kein neuer Sitzungsmanager.

STOP beendet physische Ansprüche, bewahrt aber gültige Pedallebensdauer, Bassübergangsabsicht und Ausdrucksgesten. Fortsetzung behält Motivkatalog, Wiederkehr-/Figurenpläne und Erfahrung. Ein kurzer Chase rekonstruiert hörbare Ansprüche; dessen technische Neuartikulation wird nicht erneut als musikalische Erfahrung oder Hookmaterial gelernt. Ein noch unvollständiger, unveröffentlichter Pop-Hook-Mitschnitt wird beim Stop verworfen, damit der reale Notenabbruch nicht als Originalrhythmus gespeichert wird. Fertige Originalmotive bleiben beim Fortsetzen erhalten.

Bekannte Seeks behalten verfügbare Materialinformationen und rekonstruieren die Zielposition. Künftige Bass-Eintrittspläne und deren Ausführungsüberhang werden dabei nicht als bereits vergangene Aufführung übernommen. Die Dichteentscheidung am Ziel wird mit dem aktuellen Dichtewert neu bewertet; ein alter Voll-Dichte-Überhang darf keinen Rücksprung überleben. Beim bloßen Fortsetzen bleiben diese gültigen Entscheidungen dagegen erhalten. Der rhythmische Rückblick erfindet kein Präfix vor dem aktuellen Materialeintritt. Noch gültige eingefrorene Sequencertöne können über die vorhandene Notenverwaltung erneut beansprucht werden. Die akzeptierten Reparaturen bleiben wirksam: Ein zukünftiger Harmonieeintritt wird am Ziel neu bezogen; der tatsächliche Folgeakkord wird vor der ersten Noten-/CC-Ausgabe und nach dem Rückblick gesetzt.

`StromscoreUiPreferences` und `StromscoreTooltipWindow` filtern zentral die automatische JUCE-Tooltipabfrage. Listener blenden sichtbare Tipps unmittelbar aus, die bestehende Editoraktualisierung gleicht die Checkbox anderer Instanzen ab. Alle Dateizugriffe erfolgen im GUI-/Message-Thread; keine APVTS-Erweiterung und keine neue Audio-Thread-Dateiarbeit. Die Tooltiptexte selbst bleiben an ihren Komponenten erhalten. Hilfeänderungen erklären zusätzlich die freigegebene Transportsemantik.

## Prüfungen und Ergebnisstand

Lokale und Windows-Nachweise werden im begleitenden Verifikationsverzeichnis gesichert. Zielgerichtete Prüfungen decken alle acht Stile, Stil-/Tonartwechsel im Stillstand, Motiverhalt, Aufbaufortsetzung, eigene Akkorde, CUSTOM/JAM, Hold, neue Würfe, bekannte Sprünge, vollständige erste Akkorddauern, 3/8, 4/4, 5/8 und 7/8 sowie Swing ab. Sie prüfen tatsächliche MIDI-Ownership, Determinismus und unterschiedliche Blockpartitionen. Prozessorprüfungen kontrollieren APVTS und die veröffentlichten GUI-Zustandswerte. Die Tooltipprüfung erzeugt echte Editor-/Dialogkomponenten in beiden Themes, schaltet sichtbare Tipps aus, prüft XY-/Dialogfilterung und unveränderte Texte, zwei Instanzen, Projektunabhängigkeit sowie Dateilesen durch einen frischen Prozess.

Die Windows-Abnahme verwendet den bestehenden gezielten DEV-Workflow mit 44 CTest-Prüfungen, neun echten bidirektionalen LIVE-Prüfgruppen, Paketprüfung und pluginval Strictness 8. Ein vollständiger neuer Linux-/Sanitizer-Zyklus wird für dieses Paket nicht behauptet. Die Prüfergebnisse müssen vor Auslieferung tatsächlich ausgewertet werden; ein hochgeladenes Artefakt allein ist kein Erfolg.

## Bewusste Grenzen

- Ein zweiter STOP ohne unterscheidbare Hostmeldung kann nicht erkannt werden. Gleiche Position und gleiche Einstellungen bedeuten Fortsetzen. Für erneutes Abspielen ab Anfang im Stillstand zum Projektanfang zurückkehren. Eine zusätzliche Neustarttaste wird nicht eingeführt.
- Ein Host, der den Prozessor vollständig zurücksetzt, sowie das Laden einer neuen Instanz zerstören vorübergehende Aufführungshistorie. Der sichere Kaltstart beginnt mit der gültigen Idee ab ihrem ersten Akkord; nicht gespeicherte vergangene Automation und Motive werden nicht erfunden.
- Der begrenzte bekannte Verlauf ist keine vollständige Aufzeichnung sämtlicher früherer Bedienhandlungen. Ein Seek kann unbekannte Vergangenheit nicht exakt reproduzieren. Vor dem bekannten Ursprung beginnt eine neue Aufführung.
- Die harmonische Anfangsabsicht ändert nicht jedes rhythmische Einsatzraster. Ein Start mitten zwischen vorgesehenen Anschlägen kann eine musikalisch begründete kurze Einsatzpause haben.
- Erneute physische MIDI-Anschläge nach STOP sind erforderlich. Das musikalische Fortsetzen bedeutet keinen über STOP hinweg klingenden Ton und keine garantierte akustische Identität externer Instrumente.
- Studio Ones tatsächliche STOP-/Cursor-/Resetmeldungen und die musikalische Wirkung werden anschließend praktisch vom Anwender geprüft. Fake-Host-, Export- und LIVE-Tests ersetzen diesen Hörtest nicht.

Keine neuen Katalogeinträge, Komponistenregeln, Auswahlgewichte, Motivverfahren oder GUI-Regler. Musikalische Öffnung, UNRUHE, Reaktionsfähigkeit und Rollenwiedereinstiege werden gezielt regressionsgeprüft.

## Bereitgestellter gemeinsamer DEV-Testbuild

Quellstand **33f387c**, [Windows-DEV-ZIP](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47505417047/artifacts/15927022267), [Prüfnachweis](transport-semantics/windows/VERIFICATION.json). 44/44 Windows-CTest-Prüfungen und 9/9 echte LIVE-Gruppen bestanden, pluginval Strictness 8 SUCCESS, Paketprüfer 7/7. Heruntergeladenes ZIP einschließlich veröffentlichter Prüfsumme, CRC, Bundle-Aufbau, AMD64 und Version 4.0 geprüft.

Der erste Lauf auf c68922b wurde wegen zweier tatsächlich nachgewiesener Seek-Regressionen nicht freigegeben. Die vorhandenen Bass-/Dichte-Schutzregeln sind für Positionssprünge wiederhergestellt und bestehen unverändert. Die musikalische Fortsetzung am unveränderten Ort sowie die beiden zuvor akzeptierten Harmonie-/CC-Kontextkorrekturen bleiben erhalten.

[Kurze Anwenderanleitung](TRANSPORT_QUICK_GUIDE.md). Studio One für die Installation schließen. Aus dem GitHub-Artefakt das enthaltene Installations-ZIP entpacken und den gesamten `Stromscore.vst3`-Ordner ersetzen; keine zweite Kopie desselben Plugins parallel im Suchpfad belassen. Die tatsächliche Studio-One-Transportfolge wird jetzt durch den Anwender praktisch geprüft.

Version weiterhin **4.0 DEV**. Offizielles Release unverändert, kein Tag. Keine weitere Entwicklung vor der Hörabnahme.
