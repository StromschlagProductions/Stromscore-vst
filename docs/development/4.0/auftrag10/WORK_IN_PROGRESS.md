# Auftrag 10 – gesicherter Zwischenstand

Basis4753281, ausschließlich develop/stromscore-4.0. Partnerprojekt
StromschlagProductions/Stromschlag-Live/dev/prototype-0.1 nur gelesen.

Plugin-Loopback-TCP/NDJSON, protokolliert als stromscore.live/1. Standard AUS,
Aktivierung/Instanzinfo im bestehenden MIDI/CC-Menü. Privater Instanzdeskriptor
mit Port und zufälligem Token, getrennte Sitzung je Verbindung, monotone Befehle,
TTL750ms, kein Replay. Netzwerk/JSON/Main-Befehle außerhalb Audiothread;
Generator liefert nur festen read-only Beobachtungswert in bestehende ValueMailbox.
Vorhandene APVTS-/Alternative-Wege, Coalescing, aktuelle Parameter getrennt von
Audioübernahme, vollständige Custom-Geometrie aus vorhandenem Schema.

Erste Tests bestanden: acht vollständige echte MIDI/CC-Neutralitätsfassungen
mit authentifiziertem Beobachter, Loop/Stop/Heapwächter; Node-Ende-zu-Ende gegen
zwei echte Prozessorinstanzen, GUI, MIDI, Custom, ALT/BACK, TTL, Abbruch/Reconnect,
Token-/Instanzabwehr. Node-Client tools/live/stromscore-client.mjs.

Gerade ergänzt: Feldherkunft nach Feld-Umsortieren bei gehaltenem Material wird
nur aus nachweislich beobachteter Feldrevision gemeldet, nicht aus ähnlichen
Material-IDs geraten. Erneuter gezielter Build/Test noch ausstehend.
Danach bestehende Koexistenztests, Vertrag, Prüfnachweise, Abschlusscommit/Push.
Keine komplette CI-/Windows-/Sanitizer-Abnahme, kein Paket/Release/Tag.
