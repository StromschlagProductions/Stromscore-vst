# Auftrag 11 – Ausdruck und Custom-Bedienung

Der vollständige Auftrag ist unter [REQUEST.md](REQUEST.md) archiviert.
Die abgeschlossene Forschung aus Commit `5fbb591` wurde für die Umsetzung
verwendet und nicht erneut durchgeführt.

- [Forschungsbericht](CC_EXPRESSION_RESEARCH.md): echte Aufführungsdaten,
  Quellen, getrennte Messwerte und musikalische Modellannahmen.
- [Referenzkurven](research/REFERENCE_CC_CURVES.pdf).
- [Vollständige Engine-A/B-Kurven](validation/EXPRESSION11_FULL_CURVES.pdf),
  zugehörige rohe Ereignis-CSV und `FULL_CURVE_METRICS.json`.
- [MIDI-A/B-Hörbeispiele](validation/EXPRESSION11_MIDI_AB.zip).
- `validation/ENGINE_REGRESSION.json`: 32 exakte Notenregressionen gegen
  `74e7db5`, neue CC-Verläufe bei verschiedenen Blockgrößen.
- [Abschlussbericht](../IMPLEMENTATION_11.md),
  [Windows-Download/Hörtestanleitung](../TESTBUILD_11.md) und
  [Windows-Prüfergebnis](validation/WINDOWS_RESULT.json).
- [Historische Zwischenstände und Abschluss](WORK_IN_PROGRESS.md).

Originale fremde MIDI-Dateien verbleiben im lokalen Cache; URLs und SHA-256
stehen im Forschungsmanifest. Keine Änderung des Custom-Dateiformats,
der LIVE-Schnittstelle oder des musikalischen Notenmaterials.
