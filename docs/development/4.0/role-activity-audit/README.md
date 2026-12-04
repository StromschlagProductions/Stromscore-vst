# Rollenaktivität und Wiedereinstieg

Hauptbericht: [ROLE_DROPOUT_AUDIT.md](../ROLE_DROPOUT_AUDIT.md).

Die historische Analyse ist im lokalen Commit ef7f4d3 gesichert. Nach der ausdrücklichen Auftragserweiterung werden ausschließlich nachgewiesene gleichartige Wiedereinstiegsfehler korrigiert.

Reproduktion des finalen Arbeitsstands:

```
python3 docs/development/4.0/role-activity-audit/run.py /tmp/stromscore-role-audit
python3 docs/development/4.0/role-activity-audit/present.py
```

`prepare.py`/`user_pair.cpp` dokumentieren die historischen Versuche. `results/USER_PAIR_MANIFEST.json` nennt die Argumente der Vorher-/Diagnosefälle; `FINAL_MANIFEST.json` die Header und Argumente der endgültigen Vergleichsrenderings. `NORMAL_E407_RAW.zip` und `NORMAL_A_ONLY_RAW.zip` sind Auszüge bereits vorhandener früherer Rohdaten, keine erneut erzeugten Messungen. Die alten JSON-Dateien ohne Großschreibungspräfix stammen aus der rollenbezogenen Neuauswertung der vorhandenen response-audit-Rohdaten.

`HELD_RESTART_DIAGNOSTIC` ändert nur den strukturellen Held-Aufruf. `RETIRE_DIAGNOSTIC` schaltet die Retirement-Sperre ausschließlich in einer temporären Kopie vollständig ab und ist **keine** Produktkorrektur. Finale Produkteffekte sind als `FIXED_NORMAL` und `USER_PAIR_fixed` getrennt abgelegt.

Klingende Rollenanteile werden aus tatsächlichen physischen Notenintervallen berechnet. Sie sind keine Qualitätsquoten. Routing der Kernstudien: LF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9. MIDI-Hörmaterial und dessen genaue Einstellungen stehen in `results/MIDI_LISTENING.zip`.

`baseline_contracts.py` reproduziert die drei isolierten erwarteten Fehlerverträge gegen e407a07. `validate_listening.py` liest die acht erzeugten SMF-Dateien unabhängig vom Encoder zurück. Die prototypischen REENTRY-CSV-Dateien haben die Spalten Profil, logische Rolle (0=Fläche/1=Bass), Kontrollereignis (0=Mute/1=Solo/2=individuelle Intensität/3=Kanal/4=manuell gehalten/5=Oktave), Trägheit, neue gehaltene Anschläge im Messfenster, Claims direkt nach dem Kontrollwechsel. Die formale Abnahme ist die CMake-Suite `RoleReentry`, nicht eine Interpretation dieser CSV allein.
