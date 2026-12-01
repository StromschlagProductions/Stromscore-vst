# Referenz für STROMSCORE 4.0

Unveränderlicher Release-Tag **v3.0**, Commit **fd8df906618eaa4c7cf012ec0ef54eb842917160**. Veröffentlichungs- und Prüfnachweise unter `docs/production/3.0/`. Branchbasis für 4.0: ce4957838068933c495811f04ee364a6f50c2a2e (zusätzliche Veröffentlichungsdokumentation, identische Produktquellen). Entwicklung ausschließlich auf `develop/stromscore-4.0`; main, Release v3.0 und dessen Assets bleiben unverändert. Versionsnummer 4.0, Testbuild-Kennzeichnung DEV.

Vor dem Umbau wurde `tools/style_regression_probe.cpp` gegen die 3.0-Header kompiliert. Er liefert sämtliche geordneten Note-/Controller-Ereignisse mit Sampleposition, Ausgang, Kanal, Ton/Controller und Wert. Der vorhandene tatsächliche Prozessorprobe wurde zusätzlich unverändert als Referenz konserviert. Lokale Referenzprogramme sind ersetzbare Prüfartefakte; maschinenlesbare MIDI-Referenzdaten werden im Repository gesichert.
