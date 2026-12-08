"""CINEMATIC AMERICANA – Texturprofile (weiche Rollenkurven + Instrumentierungsempfehlungen) und UNRUHE-Operatoren.
Rollenkurven: ein=(Y-Beginn, Y-voll), aus=(Y-Beginn der Ausblendung, Y-weg) optional, max = Maximaldichte 0..1.
Die Kurven sind Dichten, keine Schalter: keine Schwellen, Haltesperren oder Totzonen. Instrumente sind nur Empfehlungen.
"""

PROFILE = {
    'T_weite': ('Prärie-Weite', 'Bordun und leere Quinten, weite Lage; ein Solo-Blechbläser oder Holzbläser sehr früh, Schichten kommen einzeln hinzu.', {
        'Langer Bass': dict(ein=(0.00, 0.00), max=0.9), 'Lange Fläche': dict(ein=(0.00, 0.02), max=0.9),
        'Hauptmelodie': dict(ein=(0.03, 0.12), max=0.6), 'Gegenstimme': dict(ein=(0.06, 0.18), max=0.5), 'Tupfer': dict(ein=(0.05, 0.16), max=0.3),
        'Arpeggio': dict(ein=(0.12, 0.30), max=0.4), 'Drums': dict(ein=(0.10, 0.30), max=0.25), 'Kurze Fläche': dict(ein=(0.30, 0.50), max=0.6),
        'Kurzer Bass': dict(ein=(0.32, 0.52), max=0.6), 'Stich': dict(ein=(0.45, 0.65), max=0.3)},
        {'Langer Bass': 'Kontrabass, tiefe Streicher, Orgelpedal leise', 'Lange Fläche': 'hohe Streicher in weiter Lage, Synth-Fläche',
         'Hauptmelodie': 'Solo-Trompete (gedämpft oder offen), Solo-Horn, Flöte', 'Gegenstimme': 'Horn, Klarinette', 'Tupfer': 'Harfe, Klavier hoch',
         'Drums': 'Pauke weich, große Trommel gedämpft'}),
    'T_synth': ('Elektronische Felder', 'Synthesizerflächen und ein einzelnes Klavier; Orchester erst bei höherer Intensität (Field-of-Dreams-Prinzip).', {
        'Lange Fläche': dict(ein=(0.00, 0.00), max=1.0), 'Langer Bass': dict(ein=(0.00, 0.02), max=0.8), 'Arpeggio': dict(ein=(0.00, 0.10), max=0.8),
        'Hauptmelodie': dict(ein=(0.05, 0.16), max=0.6), 'Kurze Fläche': dict(ein=(0.08, 0.22), max=0.6), 'Tupfer': dict(ein=(0.06, 0.18), max=0.3),
        'Gegenstimme': dict(ein=(0.15, 0.32), max=0.5), 'Drums': dict(ein=(0.30, 0.50), max=0.3), 'Kurzer Bass': dict(ein=(0.35, 0.55), max=0.5),
        'Stich': dict(ein=(0.50, 0.70), max=0.2)},
        {'Lange Fläche': 'Synth-Pad (warm, langsamer Attack), später Streicher', 'Arpeggio': 'Klavier, E-Piano', 'Hauptmelodie': 'Trompete, Shakuhachi-artige Flöte, Klavier',
         'Kurze Fläche': 'Synth-Puls, Streicher leise', 'Gegenstimme': 'Cello, Horn'}),
    'T_veranda': ('Veranda-Klavier', 'Intime Klavier- und Kammermusiklage; Bass atmet, Gegenstimme in Cello oder Klarinette.', {
        'Arpeggio': dict(ein=(0.00, 0.05), max=0.9), 'Lange Fläche': dict(ein=(0.00, 0.02), max=0.7), 'Langer Bass': dict(ein=(0.00, 0.00), aus=(0.30, 0.50), max=0.8),
        'Kurze Fläche': dict(ein=(0.02, 0.10), max=0.7), 'Hauptmelodie': dict(ein=(0.04, 0.14), max=0.8), 'Gegenstimme': dict(ein=(0.08, 0.22), max=0.7),
        'Kurzer Bass': dict(ein=(0.18, 0.36), max=0.7), 'Tupfer': dict(ein=(0.10, 0.25), max=0.3), 'Drums': dict(ein=(0.30, 0.50), max=0.3),
        'Stich': dict(ein=(0.50, 0.70), max=0.2)},
        {'Arpeggio': 'Klavier', 'Kurze Fläche': 'Klavier (linke Hand), Gitarre', 'Hauptmelodie': 'Klavier oben, Oboe, Solo-Violine', 'Gegenstimme': 'Cello, Klarinette',
         'Lange Fläche': 'Streichquartett, Streicher leise', 'Drums': 'Besen, weiche Perkussion'}),
    'T_erinnerung': ('Bittersüße Erinnerung', 'Lyrische Gegenstimmen, offene Schlüsse; Klavier und Streicher, Holzbläser-Soli.', {
        'Lange Fläche': dict(ein=(0.00, 0.00), max=0.9), 'Langer Bass': dict(ein=(0.00, 0.00), aus=(0.35, 0.55), max=0.8),
        'Arpeggio': dict(ein=(0.02, 0.10), max=0.7), 'Gegenstimme': dict(ein=(0.03, 0.14), max=0.8), 'Hauptmelodie': dict(ein=(0.06, 0.18), max=0.8),
        'Tupfer': dict(ein=(0.06, 0.18), max=0.3), 'Kurzer Bass': dict(ein=(0.22, 0.42), max=0.6), 'Kurze Fläche': dict(ein=(0.28, 0.48), max=0.5),
        'Drums': dict(ein=(0.40, 0.62), max=0.3), 'Stich': dict(ein=(0.50, 0.70), max=0.2)},
        {'Gegenstimme': 'Cello, Englischhorn, Horn', 'Hauptmelodie': 'Oboe, Klarinette, Solo-Violine, Klavier', 'Arpeggio': 'Klavier, Harfe', 'Lange Fläche': 'Streicher'}),
    'T_folk': ('Dezente Folk-Wärme', 'Akustische Gitarre, Flöte, Akkordeon oder Mundharmonika sparsam; Pizzicato-Bass; kein Country-Backbeat.', {
        'Arpeggio': dict(ein=(0.00, 0.06), max=0.8), 'Kurzer Bass': dict(ein=(0.02, 0.10), max=0.8), 'Lange Fläche': dict(ein=(0.00, 0.04), max=0.6),
        'Gegenstimme': dict(ein=(0.06, 0.18), max=0.6), 'Hauptmelodie': dict(ein=(0.05, 0.16), max=0.8), 'Kurze Fläche': dict(ein=(0.12, 0.28), max=0.7),
        'Langer Bass': dict(ein=(0.00, 0.00), aus=(0.10, 0.25), max=0.6), 'Tupfer': dict(ein=(0.10, 0.25), max=0.4),
        'Drums': dict(ein=(0.25, 0.45), max=0.4), 'Stich': dict(ein=(0.55, 0.75), max=0.2)},
        {'Arpeggio': 'akustische Gitarre (Picking), Harfe', 'Kurzer Bass': 'Kontrabass pizzicato, Gitarren-Bass', 'Hauptmelodie': 'Flöte, Fiddle sehr sparsam, Mundharmonika dezent',
         'Gegenstimme': 'Akkordeon, Harmonium, Klarinette', 'Kurze Fläche': 'Gitarre (Anschlag), Streicher pizz.', 'Drums': 'Besen, Shaker'}),
    'T_kleinstadt': ('Kleinstadt und Kinder', 'Staccato-Holzbläser, Pizzicato, Klavier; Humor und Neugier, leichte Perkussion.', {
        'Kurzer Bass': dict(ein=(0.15, 0.30), max=0.9), 'Gegenstimme': dict(ein=(0.15, 0.30), max=0.8), 'Kurze Fläche': dict(ein=(0.18, 0.34), max=0.7),
        'Hauptmelodie': dict(ein=(0.20, 0.36), max=0.8), 'Tupfer': dict(ein=(0.12, 0.26), max=0.6), 'Arpeggio': dict(ein=(0.10, 0.26), max=0.6),
        'Lange Fläche': dict(ein=(0.00, 0.00), aus=(0.50, 0.75), max=0.6), 'Langer Bass': dict(ein=(0.00, 0.00), aus=(0.25, 0.40), max=0.6),
        'Drums': dict(ein=(0.28, 0.45), max=0.5), 'Stich': dict(ein=(0.40, 0.58), max=0.4)},
        {'Kurzer Bass': 'Pizzicato-Bässe, Fagott', 'Gegenstimme': 'Klarinette, Piccolo, Oboe staccato', 'Hauptmelodie': 'Flöte, Violinen, Blockflöte',
         'Tupfer': 'Glockenspiel, Xylophon, Zimbal', 'Drums': 'Besen, Holzblock, Triangel', 'Stich': 'Xylophon, kleiner Orchesterakzent'}),
    'T_unheimlich': ('Unheimliche Kleinstadt', 'Dünne Fläche, einzelne Klaviertöne in tiefer Lage, Uhrticken und Herzschlag; Synth-Dröhnen.', {
        'Lange Fläche': dict(ein=(0.00, 0.00), max=0.7), 'Langer Bass': dict(ein=(0.00, 0.02), max=0.8), 'Drums': dict(ein=(0.04, 0.16), max=0.5),
        'Tupfer': dict(ein=(0.06, 0.18), max=0.5), 'Arpeggio': dict(ein=(0.10, 0.25), max=0.5), 'Gegenstimme': dict(ein=(0.14, 0.30), max=0.6),
        'Stich': dict(ein=(0.20, 0.40), max=0.5), 'Kurzer Bass': dict(ein=(0.25, 0.45), max=0.6), 'Hauptmelodie': dict(ein=(0.30, 0.48), max=0.5),
        'Kurze Fläche': dict(ein=(0.40, 0.60), max=0.4)},
        {'Lange Fläche': 'Synth-Dröhnen, Streicher sul tasto', 'Langer Bass': 'Kontrabass, Synth-Sub', 'Drums': 'Holzblock (Uhr), große Trommel (Herzschlag)',
         'Tupfer': 'verstimmtes Klavier, Celesta tief', 'Gegenstimme': 'Bassklarinette, Bratsche', 'Stich': 'Klavier-Cluster, Harfen-Bisbigliando'}),
    'T_aufbruch': ('Aufbruch und Abenteuer', 'Streicherachtel, Copland-Akzente, Blechrufe, Trommeln; Optimismus ohne Western-Klischee.', {
        'Kurze Fläche': dict(ein=(0.25, 0.42), max=1.0), 'Kurzer Bass': dict(ein=(0.25, 0.42), max=0.9), 'Lange Fläche': dict(ein=(0.00, 0.00), aus=(0.55, 0.80), max=0.7),
        'Langer Bass': dict(ein=(0.00, 0.00), aus=(0.40, 0.60), max=0.7), 'Hauptmelodie': dict(ein=(0.30, 0.48), max=0.9), 'Gegenstimme': dict(ein=(0.38, 0.55), max=0.7),
        'Arpeggio': dict(ein=(0.15, 0.32), max=0.6), 'Drums': dict(ein=(0.40, 0.58), max=0.9), 'Stich': dict(ein=(0.45, 0.62), max=0.8),
        'Tupfer': dict(ein=(0.30, 0.48), max=0.4)},
        {'Kurze Fläche': 'Streicher spiccato/détaché', 'Kurzer Bass': 'Celli/Bässe, Fagott', 'Hauptmelodie': 'Hörner, Trompete, Violinen', 'Stich': 'Blech, Xylophon',
         'Drums': 'kleine Trommel, große Trommel, Becken', 'Arpeggio': 'Harfe, Klavier'}),
    'T_drama': ('Schicksal und Gefahr', 'Tiefe Ostinati, Pauken, schwere Streicher; Blech als Klage oder Warnung.', {
        'Langer Bass': dict(ein=(0.00, 0.00), max=1.0), 'Lange Fläche': dict(ein=(0.00, 0.00), max=0.9), 'Kurzer Bass': dict(ein=(0.40, 0.55), max=1.0),
        'Drums': dict(ein=(0.42, 0.58), max=1.0), 'Stich': dict(ein=(0.48, 0.64), max=0.8), 'Kurze Fläche': dict(ein=(0.50, 0.65), max=0.8),
        'Hauptmelodie': dict(ein=(0.45, 0.62), max=0.9), 'Gegenstimme': dict(ein=(0.55, 0.72), max=0.7), 'Arpeggio': dict(ein=(0.60, 0.78), max=0.5),
        'Tupfer': dict(ein=(0.50, 0.68), max=0.3)},
        {'Langer Bass': 'Kontrabässe, Tuba, Synth-Sub', 'Kurzer Bass': 'Celli/Bässe, Fagotte', 'Drums': 'Pauken, große Trommel, Tamtam', 'Stich': 'Hörner, Posaunen',
         'Hauptmelodie': 'Streicher unisono, Hörner', 'Lange Fläche': 'Streichertremolo (als Fläche gespielt)'}),
    'T_hymnus': ('Hymnus und Erfüllung', 'Choralsatz, der sich mit der Intensität öffnet: von Streichern leise bis Blechchoral und Tutti.', {
        'Lange Fläche': dict(ein=(0.00, 0.00), max=1.0), 'Langer Bass': dict(ein=(0.00, 0.00), max=0.9), 'Hauptmelodie': dict(ein=(0.30, 0.46), max=1.0),
        'Kurze Fläche': dict(ein=(0.35, 0.52), max=0.9), 'Gegenstimme': dict(ein=(0.40, 0.56), max=0.8), 'Kurzer Bass': dict(ein=(0.45, 0.60), max=0.8),
        'Arpeggio': dict(ein=(0.45, 0.62), max=0.6), 'Drums': dict(ein=(0.50, 0.66), max=0.9), 'Tupfer': dict(ein=(0.50, 0.66), max=0.4),
        'Stich': dict(ein=(0.58, 0.76), max=0.6)},
        {'Lange Fläche': 'Streicher, Orgel, Chor „ah“ optional', 'Hauptmelodie': 'Trompete, Horn, Violinen', 'Gegenstimme': 'Hörner, Posaunen',
         'Drums': 'Pauke, Becken, große Trommel', 'Arpeggio': 'Harfe, Klavier', 'Stich': 'Blechakkorde'}),
}

UNRUHE = [
    dict(id='AU01', name='Bitterer Farbton', band=(5, 25), stufe='A',
         regel='Zwilling „leicht“ eines warmen Modells wird mit wachsendem Anteil eingeblendet (je Akkord genau ein verschobener Ton, z. B. 5→♯5, 9→♭9, 6→♭6; siehe Zwillingsdaten).',
         x_regel='hell: „leicht“ bleibt bis UNRUHE 40 vorherrschend.', y_regel='bei Y < 0,2 nur in Langer Fläche und Arpeggio.',
         vorbild='Grundlagenbericht (bedrohte Zwillinge), Übertrag auf Americana'),
    dict(id='AU02', name='Erinnerung verdunkelt sich', band=(10, 35), stufe='A',
         regel='Dur-Akkorde der Periode werden von hinten nach vorn durch ihre Moll-Variante ersetzt (P-Transformation, vorberechnet: Zwillingsoperation 3>♭3). '
               'Bei UNRUHE 10 nur der letzte Akkord der Periode, bei 35 alle außer dem ersten.',
         x_regel='unabhängig', y_regel='unabhängig', vorbild='K23 (P), eigene Ableitung'),
    dict(id='AU03', name='Sinkende Innenstimme', band=(15, 40), stufe='A',
         regel='Eine Innenstimme der Langen Fläche sinkt über die Periode chromatisch (1–7–♭7–6 bzw. 5–♭5) und kehrt nicht zurück.',
         x_regel='hell: 5–♭5; dunkel: 1–7–♭7–6.', y_regel='bei Y < 0,2 in ganzen Noten.', vorbild='K34 (Klischee), eigene Ableitung'),
    dict(id='AU04', name='Bedrohter Zwilling „stark“', band=(30, 60), stufe='A',
         regel='Zwilling „stark“ (zwei verschobene Töne je Akkord) wird eingeblendet; Register, Rolle und Rhythmus bleiben identisch.',
         x_regel='—', y_regel='—', vorbild='Grundlagenbericht, X-MAS-Zwillinge'),
    dict(id='AU05', name='Verstimmtes Klavier', band=(30, 60), stufe='B',
         regel='Arpeggio und Tupfer erhalten pro Anschlag mit wachsender Wahrscheinlichkeit einen zweiten, sehr leisen Ton einen Halbton tiefer '
               '(nie im Bass). Die Rolle wird nicht aktiviert, wenn sie stumm ist.', x_regel='—', y_regel='nur bei aktivem Arpeggio/Tupfer.',
         vorbild='eigene Ableitung (verstimmtes Saloon-/Hausklavier als Unheimlichkeitszeichen)'),
    dict(id='AU06', name='Instabiler Bass', band=(40, 70), stufe='A',
         regel='Langer bzw. Kurzer Bass weicht auf schwachen Zählzeiten zum Tritonus oder zur kleinen None über dem Grundton aus; Oberstimmen bleiben unverändert.',
         x_regel='—', y_regel='nur bei aktivem Bass.', vorbild='Grundlagenbericht Abschnitt UNRUHE'),
    dict(id='AU07', name='Hexatonischer Pol-Einschub', band=(45, 70), stufe='B',
         regel='Ein Akkord der Periode (nie der erste) wird durch seinen hexatonischen Pol ersetzt (Dur ↔ Moll eine große Terz tiefer: C → as-Moll; c-Moll → E-Dur).',
         x_regel='hell: höchstens einmal je zwei Perioden.', y_regel='unabhängig', vorbild='QA2 (Lehman), K27'),
    dict(id='AU08', name='Tritonus-Pedal', band=(50, 75), stufe='B',
         regel='Langer Bass wechselt auf die übermäßige Quarte unter der Tonika (vgl. Modell „Unheimliches Kinderlied“); Oberstimmen bleiben.',
         x_regel='hell: erst ab UNRUHE 60.', y_regel='bei Y < 0,2 einmal pro 2 Takte.', vorbild='eigene Ableitung'),
    dict(id='AU09', name='Dissonante Innenstimme', band=(55, 80), stufe='A',
         regel='Die Lange Fläche erhält zusätzlich die kleine None über dem Bass bzw. die große Septime über Moll-Klängen als liegende Reibung.',
         x_regel='—', y_regel='—', vorbild='eigene Ableitung'),
    dict(id='AU10', name='Dreier gegen Vierer', band=(60, 85), stufe='B',
         regel='Wenn Bass oder Tupfer aktiv sind: walzer_veranda bzw. zyklus_5_klavier läuft mit halber Velocity zusätzlich. Keine Rolle wird erzwungen.',
         x_regel='—', y_regel='—', vorbild='eigene Ableitung'),
    dict(id='AU11', name='Bitonale Schicht', band=(70, 90), stufe='C',
         regel='Kurze Fläche (falls aktiv) spielt einen Dur-Dreiklang auf Grundton+6 parallel.', x_regel='hell: erst ab UNRUHE 85.',
         y_regel='bei Y < 0,3 nur ein gehaltener Klang pro Periode.', vorbild='eigene Ableitung'),
    dict(id='AU12', name='Verzerrtes Wiegenlied', band=(55, 85), stufe='B',
         regel='Ein aktives Motiv der Hauptmelodie oder des Tupfers erscheint in Augmentation (O06) über dem Zwilling „stark“; je Takt wird ein Ton um einen Halbton verschoben (O12). '
               'Die Melodie bleibt erkennbar, kämpft sich aber durch die fremde Harmonie.',
         x_regel='besonders wirksam bei hellem X (Kinderlied, Wiegenlied).', y_regel='unabhängig', vorbild='QA39 (Poltergeist: verzerrtes Wiegenlied gegen dissonante Blöcke)'),
    dict(id='AU13', name='Jahrmarktsschatten', band=(65, 90), stufe='C',
         regel='Wenn Kurze Fläche oder Tupfer aktiv sind: eine Walzerschicht (Zyklus 3/4) mit Akkorden einen Halbton über der Harmonie, sehr leise – Kalliope-/Drehorgel-Assoziation. Keine Rolle wird erzwungen.',
         x_regel='hell: erst ab UNRUHE 75.', y_regel='bei Y < 0,2 nur ein Akkord je Zyklus.', vorbild='QA40 (Something Wicked This Way Comes: Kleinstadt gegen Jahrmarkt)'),
    dict(id='AU14', name='RISS (vorhandene Engine-Funktion)', band=(80, 100), stufe='A',
         regel='Bestehende RISS-Funktion der Engine bleibt unverändert. Empfehlung: Tonmaterial aus dem Zwilling „stark“ beziehen.',
         x_regel='—', y_regel='—', vorbild='STROMSCORE-Bestand'),
]


# Bedrohte Varianten: konkrete Verwandlungen heller bzw. nostalgischer Zustände. Harmonik: vorberechneter Zwilling;
# Rhythmik: vorberechneter rhythmischer Zwilling (Schwerpunkte um einen Rasterschritt verschoben, gleiche Rollen und Ereigniszahl).
BEDROHT = [
    ('BV01', 'Familienidylle → unheimliche Kleinstadt', 'grossmutters_kueche', 'stark', 'stark', ['AU04', 'AU06', 'AU12']),
    ('BV02', 'Kindheitserinnerung → verstörende Erinnerung', 'sommernachmittag', 'stark', 'leicht', ['AU02', 'AU12']),
    ('BV03', 'Friedliche Landschaft → unterschwellige Gefahr', 'weite_praerie', 'leicht', 'leicht', ['AU01', 'AU06']),
    ('BV04', 'Geborgenheit → Beklemmung', 'veranda_abend', 'stark', 'leicht', ['AU04', 'AU08']),
    ('BV05', 'Nostalgie → bedrohliche Melancholie', 'bittersuesse_nostalgie', 'stark', 'stark', ['AU03', 'AU04', 'AU07']),
    ('BV06', 'Kleinstadtmorgen → leere Straße', 'kleinstadt', 'stark', 'stark', ['AU04', 'AU05']),
]
