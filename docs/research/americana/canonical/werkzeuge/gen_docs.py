"""CINEMATIC AMERICANA – erzeugt die Katalog-Dokumente und füllt die Platzhalter der Texte (texte/*.md)."""
import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__))
import pickle, re, glob, math
from collections import Counter
import data_harm, data_tex, data_rhythm, proc
from theory import pname, QUAL_DE, QUAL, SCALES

S = pickle.load(open(_os.path.join(BASE, 'state.pkl'), 'rb'))
OUT = _os.path.join(BASE, 'out', 'STROMSCORE_AMERICANA')
models, rhythms, motifs, mfs = S['models'], S['rhythms'], S['motifs'], S['mfs']
byid = {m['id']: m for m in models}
bykey = {m['key']: m for m in models}
rby = {r['id']: r for r in rhythms}
moid = {m['id']: m for m in motifs}
rkey, mkey = S['rkey'], S['mkey']
REG = data_harm.REGIONS
REF = 48
SICH = {'B': 'B – Klasse belegt', 'A': 'A – eigene Analyse', 'D': 'D – freie Ableitung'}
STUFE = {'A': 'A – Grundmaterial', 'B': 'B – Erweiterung', 'C': 'C – experimentell'}
PROF = {'A': 'AMERICANA', 'XA': 'AMERICANA (Harmonieklasse gemeinsam mit X-MAS)'}


def nm(p):
    return pname(p % 12)


def vtxt(b, o):
    return f'{REF+b} ({nm(b)}) ‖ ' + ' '.join(str(REF + p) for p in o) + '  [' + ' '.join(nm(p) for p in o) + ']'


def table(h, rows):
    out = ['| ' + ' | '.join(h) + ' |', '|' + '|'.join('---' for _ in h) + '|']
    for r in rows:
        out.append('| ' + ' | '.join(str(x).replace('|', '/') for x in r) + ' |')
    return '\n'.join(out)


def write(name, text):
    open(f'{OUT}/{name}', 'w', encoding='utf-8').write(text.strip() + '\n')


def f2(x):
    return f'{x:.2f}'.replace('.', ',')


# ============================================================ 03 Harmonik
def harm_catalog():
    L = ['# 03 · Harmonischer Materialkatalog CINEMATIC AMERICANA', '',
         f'{len(models)} eigenständige, transponierbare Modelle; {sum(1 for m in models if m["profil"] == "XA")} davon teilen ihre Harmonieklasse mit X-MAS (Profil XA) und haben hier eine eigene Americana-Fassung und Feldposition.', '',
         '## Lesehilfe', '',
         '- **Tonzentrum = Offset 0** = die vom Anwender gewählte globale Tonart. Kein Modell verschiebt sie dauerhaft; lokale Medianten und umgelenkte Kadenzen kehren innerhalb der Periode zurück (geprüft: jedes Modell enthält Tonika-Grundton oder Tonika-Bass).',
         '- **Akkord-Code** `Grundton:Qualität[/Bass]`, Akkordsymbole beispielhaft in C. Dauern in Vierteln (4/4).',
         '- **Symmetrische Akkorde** (übermäßig `aug`, vollvermindert `o7`) werden immer mit **Grundton = Bass** notiert. Gleiche Tonmenge bedeutet gleichen Tonvorrat – C+, E+ und A♭+ sind derselbe Klang; ein Wechsel zwischen ihnen wäre nur eine Bassbewegung. Funktionsnamen (z. B. „♯ii°7“) stehen nur im Text.',
         '- **o7 ≠ ø7:** `o7` = vollvermindert (0, 3, 6, 9), `ø7` = halbvermindert (0, 3, 6, 10).',
         '- **Quartenklänge** `Q3`/`Q4`: Grundton = tiefster Ton der Quartenschichtung; **Polyakkorde** `POLY[a:q+b:q]`: zwei Dreiklänge übereinander, unterer zuerst.',
         '- **Voicing** als MIDI-Noten im Beispiel C (Offset 0 = MIDI 48): `Bass ‖ Oberstimmen`. Voicings sind so gewählt, dass auch der Rücksprung vom Periodenende zum Anfang glatt ist.',
         '- **Zeitlich kompatible Motive** = Motive, deren Töne an allen Schwerpunkten und Akkordwechseln zum tatsächlichen Akkordverlauf dieses Modells passen (Taktversatz in Klammern).',
         '- **Bedrohter Zwilling** = vorberechnete UNRUHE-Variante mit identischem Register: je Akkord ein („leicht“) oder zwei („stark“) Töne um einen Halbton verschoben.', '',
         '### Qualitätscodes', '',
         table(['Code', 'Intervalle', 'Bedeutung'], [[k, ','.join(map(str, v)), QUAL_DE[k]] for k, v in QUAL.items()]), '',
         '## Übersicht', '',
         table(['ID', 'Name', 'Profil', 'Region', 'X', 'Y', 'System', 'Folge in C', 'Takte', 'Prio', 'Zwilling'],
               [[m['id'], m['name'], m['profil'], REG[m['region']][0], f2(m['x']), f2(m['y']), m['system'], ' – '.join(c.name_c() for c in m['chords']),
                 f"{m['periode_takte']:g}", m['prio'], 'ja' if m['zwilling'] else '–'] for m in models]), '']
    for rk, (rn, rx, ry, rt) in REG.items():
        L += [f'## {rk} · {rn}', '', f'*Zentrum X {f2(rx)} · Y {f2(ry)} — {rt}*', '']
        for m in [x for x in models if x['region'] == rk]:
            L += [f'### {m["id"]} · {m["name"]}', '',
                  f'- **Profil:** {PROF[m["profil"]]} · **Ausdruck:** {m["ausdruck"]} · **Kernauswahl-Priorität:** {m["prio"]}',
                  f'- **XY:** X {f2(m["x"])} · Y {f2(m["y"])} · σ {m["sigma"]:.3f}'.replace('.', ','),
                  f'- **System / Modus:** {m["system"]} · {m["modus"]}',
                  '- **Pedal:** ' + (', '.join(f'{nm(p)}' for p in m['pedal']) + ' (MIDI ' + ', '.join(str(REF + p) for p in m['pedal_pitches']) + ')' if m['pedal'] else 'keins'),
                  f'- **Periode:** {m["periode_takte"]:g} Takte · `' + ' '.join(f'{c.code()}@{c.beats}' for c in m['chords']) + '`', '']
            rows, t = [], 0
            for c, v in zip(m['chords'], m['voicings']):
                rows.append([t, c.beats, f'`{c.code()}`', c.name_c(), QUAL_DE[c.q], ','.join(map(str, c.pcs)), nm(c.bass_pc), vtxt(v['bass'], v['ober'])])
                t += c.beats
            L.append(table(['Start', 'Dauer', 'Code', 'in C', 'Qualität', 'Tonklassen', 'Bass', 'Voicing (MIDI)'], rows))
            mv = [f'{i+1}→{(i+1) % len(m["chords"]) + 1}: ' + ','.join(f'{d:+d}' if d else '0' for d in x) for i, x in enumerate(m['stimmbewegung']) if x is not None]
            comp = [f'{mo["id"]} {mo["name"]} ({",".join(str(o) for o in dict(mo["kompatible_modelle"])[m["id"]])})' for mo in motifs if m['id'] in dict(mo['kompatible_modelle'])]
            L += ['', '- **Stimmbewegung (HT je Oberstimme):** ' + '; '.join(mv),
                  '- **Begründung:** ' + m['begruendung'],
                  '- **Rhythmen:** ' + ', '.join(f'{rkey[k]} {rby[rkey[k]]["name"]}' for k in m['rhythmen']) + f' · **Texturprofil:** {data_tex.PROFILE[m["textur"]][0]}',
                  '- **Zeitlich kompatible Motive:** ' + ('; '.join(comp[:8]) + (f' … (+{len(comp)-8})' if len(comp) > 8 else '') if comp else '– (Motive über eigene Stütze verwenden)'),
                  '- **Morph-Nachbarn:** ' + '; '.join(f'{n["id"]} {byid[n["id"]]["name"]} ({n["pivot_von"]}→{n["pivot_nach"]}, {n["stimmfuehrungsdistanz"]} HT, {n["empfehlung"]})' for n in m['nachbarn'])]
            if m['zwillinge']:
                L.append('- **Bedrohter Zwilling** (' + ', '.join(m['zwilling']) + '): leicht = ' +
                         ' · '.join(f'{c["basis"]}→{{' + ','.join(nm(p) for p in c['tonklassen']) + '}' for c in m['zwillinge']['leicht']))
            L.append(f'- **Quelle:** {m["quelle"]} · **Sicherheit:** {SICH[m["sicherheit"]]} · **Stufe:** {STUFE[m["stufe"]]}')
            L.append('')
    write('03_Harmonischer_Materialkatalog.md', '\n'.join(L))


# ============================================================ 04 Rhythmik
def grid(r, role, evs):
    per = r['lane_perioden'].get(role, r['periode'])
    cells = ['.'] * per
    for (a, b, c, d) in evs:
        for k in range(a + 1, min(per, a + b)):
            if cells[k] == '.':
                cells[k] = '-'
    for (a, b, c, d) in evs:
        cells[a] = 'X' if c >= 90 else ('x' if c >= 60 else 'g')
    unit = r['raster'] // 4
    out = ''
    for i, ch in enumerate(cells):
        if i and i % r['raster'] == 0 and not r['art'].startswith('Zyklus'):
            out += '|'
        elif i and i % unit == 0:
            out += ' '
        out += ch
    return out


def rhythm_catalog():
    L = ['# 04 · Rhythmischer Materialkatalog CINEMATIC AMERICANA', '',
         f'{len(rhythms)} vollständige rhythmische Modelle mit exakten Einsätzen, Dauern, Velocities und Tonfunktionen.', '',
         '## Drei Zeitarten – streng unterschieden', '',
         table(['Zeitart', 'Raster', 'Was passiert', 'Schwerpunkte', 'Beispiel'], [
             ['**4/4 (Primärmaterial)**', '16', 'binär, taktgebunden – das Grundmaterial des Profils', 'frei, je Modell angegeben', 'Prärie-Atem, Gitarren-Picking, Copland-Akzentgruppen'],
             ['**Triolen**', '12 oder 24', 'ternäre Unterteilung **innerhalb** des binären 4/4-Takts', 'auf jeder Viertel', 'Harfentriolen'],
             ['**6/8-Gefühl**', '12', 'zwei 6/8-Gruppen pro 4/4-Takt, lang–kurz-Wiegen', 'Gruppenbeginn (Schritt 0 und 6)', 'Wiege (6/8-Gefühl)'],
             ['**Unabhängiger Zyklus** (ergänzend)', '16', 'eigene Periode (3/4 = 12, 5/8 = 10 Sechzehntel), läuft über den Takt hinweg weiter', 'Eins des eigenen Zyklus', 'Veranda-Walzer (3/4-Zyklus), Klavier gegen den Takt (5/8)']]), '',
         'Western-, Country- und Hoedown-Figuren sind **punktuell** vorhanden (R-Modell „Prärie-Galopp“), aber nicht das Grundmaterial: ' + str(sum(1 for r in rhythms if r['art'] == '4/4')) + ' von ' + str(len(rhythms)) + ' Modellen sind reine 4/4-Modelle, Akzentgruppen 3+3+2 erscheinen weich (Arpeggio) und kräftig (Tutti).', '',
         'Kein Modell setzt eine Änderung von DAW-Tempo oder -Taktart voraus. Zyklen werden nicht auf 4/4 gekürzt; „Wiederkehr“ gibt an, nach wie vielen 4/4-Takten die Zyklus-Eins wieder auf die Takt-Eins fällt.', '',
         '**Rasterbild:** `X` Akzent (≥ 90) · `x` normal (60–89) · `g` leise (< 60) · `-` Haltedauer · `.` Pause · Leerzeichen = Viertel · `|` = Taktstrich.', '',
         '## Tonfunktionen', '',
         table(['Code', 'Bedeutung'], [['B, B±12, B+24', 'Basston, oktaviert'], ['B+1 / B-1', 'chromatischer Nachbar des Basses (Schleichen)'],
                                       ['Q', 'Quinte über dem Bass (sonst nächster Akkordton um +7)'], ['T / T+12', 'Terz bzw. Dezime über dem Bass'],
                                       ['A1…A6, A*', 'Oberstimmen des aktuellen Voicings von unten, höchste Stimme'],
                                       ['A*+1 / A*-1', 'diatonischer Nachbar der höchsten Stimme im Tonvorrat des Modells (Celesta-Umspielung)'],
                                       ['P', 'tiefster Pedalton'], ['NX', 'Skalenschritt zum Basston des nächsten Akkords'], ['V / V-', 'alle Oberstimmen / ohne höchste'],
                                       ['DR:besen, DR:rim, DR:shaker, DR:holz, DR:tief, DR:snare, DR:pauke, DR:becken (u. a.)', 'Perkussionsfunktionen; Instrument wählt der Anwender (keine Familie gesperrt). Hörproben: General-MIDI-Noten als Platzhalter']]), '',
         '## Übersicht', '',
         '**Tempo:** DAW-Tempo und -Taktart bleiben immer unverändert. Die Spalte „Tempo“ ist eine **unverbindliche Empfehlung** (BPM) für den Kontext, in dem das Modell klingt; '
         'Steigerungen entstehen durch kürzere Notenwerte, Verdichtung, Akzente, zusätzliche Schichten und veränderte Bass- und Begleitfiguren – ein Temposprung (etwa beim Übergang von pastoraler Ruhe zu Abenteuer) ist nicht vorgesehen. '
         'Einzige verlegerisch belegte Tempoangabe im Referenzkorpus: Klavierausgabe On Golden Pond, ♩ = 60 (QA38).', '',
         table(['ID', 'Name', 'Profil', 'Zeitart', 'Raster', 'Periode', 'Wiederkehr', 'Spuren', 'Tempo (Empfehlung)', 'Stufe'],
               [[r['id'], r['name'], r['profil'], r['art'], r['raster'], r['periode'], r['wiederkehr_takte'], ', '.join(r['lanes']), data_rhythm.TEMPO[r['key']], r['stufe']] for r in rhythms]), '']
    for r in rhythms:
        L += [f'### {r["id"]} · {r["name"]}', '',
              f'- **Zeitart:** {r["art"]} · Raster {r["raster"]} · Periode {r["periode"]} Schritte · Wiederkehr nach {r["wiederkehr_takte"]} Takt(en)',
              f'- **Funktion:** {r["funktion"]}', f'- **Ausdruck:** {r["ausdruck"]} · **Profil:** {PROF[r["profil"]]}',
              f'- **Harmonische Voraussetzung:** {r["voraussetzung"]} · **Tempo (unverbindliche Empfehlung):** {data_rhythm.TEMPO[r["key"]]} BPM',
              f'- **Hörprobe:** realisiert über {r["hoerprobe_modell"]} {byid[r["hoerprobe_modell"]]["name"]}',
              f'- **Quelle / Sicherheit / Stufe:** {r["quelle"]} · {SICH[r["sicherheit"]]} · {STUFE[r["stufe"]]}', '', '```']
        for role, evs in r['lanes'].items():
            L.append(f'{role:<13} {grid(r, role, sorted(evs))}')
        L += ['```', '']
        rows = [[role, a, b, c, d] for role, evs in r['lanes'].items() for (a, b, c, d) in sorted(evs)]
        L.append(table(['Spur', 'Einsatz', 'Dauer', 'Velocity', 'Funktion'], rows) if len(rows) <= 36 else f'*{len(rows)} Ereignisse – vollständig in `daten/rhythmus_ereignisse.csv`.*')
        L.append('')
    L += ['## Rhythmus-Morphs mit Phasenerhalt', '',
          '**Regel:** Wechselt eine Rolle das Muster, übernimmt das neue Muster die **aktuelle Position** (Schrittzähler modulo neuer Periode). '
          'Es wird nie auf das Ende eines Zyklus gewartet. Die Tabelle zeigt, welche Taktpositionen (48 Teile je Takt, exakt für 16er-, 12er- und 24er-Raster) über den Wechsel erhalten bleiben.', '']
    for rm in S['rmorphs']:
        L += [f'**{rm["id"]} · {rm["name"]}:** ' + ' → '.join(f'{i} {rby[i]["name"]}' for i in rm['kette']), '',
              table(['Schritt', 'erhaltene Positionen', 'Anteil erhalten', 'neu', 'entfallen'],
                    [[f'{s["von"]}→{s["nach"]}', ','.join(map(str, s['gemeinsame_taktpositionen_48'])) or '–', f'{int(s["anteil_erhalten"]*100)} %',
                      ','.join(map(str, s['neu'])) or '–', ','.join(map(str, s['entfallen'])) or '–'] for s in rm['schritte']]), '']
    write('04_Rhythmischer_Materialkatalog.md', '\n'.join(L))


# ============================================================ 05 Motivik
def dn(d, r):
    if r == 12:
        return {1: '♪³', 2: '♩³', 3: '♩', 4: '♩+♪³', 6: '𝅗𝅥', 12: '𝅝'}.get(d, f'{d}/12')
    return {1: '𝅘𝅥𝅯', 2: '♪', 3: '♪.', 4: '♩', 6: '♩.', 8: '𝅗𝅥', 12: '𝅗𝅥.', 16: '𝅝'}.get(d, f'{d}/16')


def motif_catalog():
    L = ['# 05 · Motivischer Materialkatalog CINEMATIC AMERICANA', '',
         f'{len(motifs)} vollständige Motivzellen (Entwicklungsoperatoren sind nicht mitgezählt, siehe 05b). Frage-Antwort-Paare und Endungsvarianten inklusive. '
         'Kein Motiv bildet ein Thema der Referenzwerke nach; verwendet werden allgemeine Intervallgesten (Quart- und Quintsprünge, Pentatonik, Choralschritte, chromatische Seufzer).', '',
         '## Verträglichkeit über den zeitlichen Harmonieverlauf', '',
         'Für jedes Motiv und jedes Harmoniemodell wird das Motiv an jeder Taktposition des Modells angesetzt und geprüft:', '',
         '1. An jedem Schwerpunkt des Motivs **und** an jedem Akkordwechsel des Modells während des Motivs muss der klingende Ton Akkordton sein.',
         '2. Kein Ton darf der Qualität des gerade klingenden Akkords widersprechen (große Terz über Moll, kleine Terz über Dur; ♭5/♯5 über reiner Quinte bei Werten ab einer Viertel).',
         '3. Die eigene Stütze jedes Motivs (und jede Endung) wird ebenso geprüft.', '',
         'Ergebnis: Liste „Modell (Taktversätze)“. Das ist strenger als „Akkordton kommt irgendwo vor“.', '',
         '## Ähnlichkeitsprüfung (offline)', '',
         'Ein Vergleich mit Originalpartituren war **nicht möglich** (keine Partituren zugänglich) und wird nicht behauptet. Geprüft wurde jedes Motiv und jede Endung gegen beschreibend formulierte Risikomuster '
         '(keine Melodien hinterlegt), außerdem die Unterscheidbarkeit der Motive untereinander. Treffer: **' +
         str(sum(1 for m in motifs if m['risikomuster'])) + '**. Allgemeine Verfahren und Intervallstrukturen (Quint-Ruf, pentatonische Bögen, Choralzeilen) sind ausdrücklich erlaubt. '
         'Die Risikomuster beschreiben Intervallköpfe, die bei bekannten Themen auffällig wären, ohne Notenfolgen fremder Werke zu speichern.', '',
         table(['Muster', 'Beschreibung'], [list(x) for x in proc.RISIKO]), '',
         '## Entwicklungsoperatoren', '', 'Siehe **05b_Motivische_Entwicklungsoperatoren.md** (16 Operatoren mit berechneten Beispielen).', '',
         '## Übersicht', '',
         table(['ID', 'Name', 'Profil', 'Rolle', 'Skala', 'Kontur', 'Partner', 'kompatible Modelle'],
               [[m['id'], m['name'], m['profil'], m['rolle'], m['skala'], f'`{m["kontur"]}`', mkey.get(m['paar'], '–') if m['paar'] else '–', len(m['kompatible_modelle'])] for m in motifs]), '']
    for m in motifs:
        L += [f'### {m["id"]} · {m["name"]}', '',
              f'- **Ausdruck / Rolle / Profil:** {m["ausdruck"]} · {m["rolle"]} · {PROF[m["profil"]]}',
              f'- **Raster / Länge:** {m["raster"]} · {m["laenge_schritte"]} Schritte' + (f' · Walzer-Zyklus (Eins alle {m["zyklus"]} Schritte)' if m['zyklus'] else ''),
              f'- **Tonfolge in C:** ' + ' '.join(f'{nm(p)}{dn(d, m["raster"])}' for (p, o, d) in m['noten']),
              f'- **Intervalle:** {", ".join(f"{i:+d}" for i in m["intervalle"])} · Ambitus {m["ambitus"]} HT · Skala {m["skala"]}', '',
              table(['Offset', 'in C', 'Einsatz', 'Dauer', 'Stütze'], [[p, nm(p), o, d, proc.chord_at(m['stuetze'], o)] for (p, o, d) in m['noten']]), '',
              '- **Stütze:** ' + ' · '.join(f'{a}–{a+b}: {proc.tok_chord(t).name_c()}' for (a, b, t) in m['stuetze'])]
        for k, e in m['endungen'].items():
            L.append(f'- **Endung „{k}“** (ab {e["ab"]}, geprüft): ' + ' '.join(f'{nm(p)}{dn(d, m["raster"])}' for (p, o, d) in e['noten']) +
                     ' über ' + ', '.join(proc.tok_chord(t).name_c() for (_, _, t) in e['stuetze']))
        if m['paar']:
            L.append(f'- **Call-and-Response-Partner:** {mkey[m["paar"]]}')
        comp = m['kompatible_modelle']
        L.append('- **Zeitlich kompatible Modelle:** ' + ('; '.join(f'{i} ({",".join(map(str, o))})' for i, o in comp[:14]) + (f' … (+{len(comp)-14})' if len(comp) > 14 else '') if comp else '–'))
        L += [f'- **Operatoren:** {", ".join(m["operatoren"])} · **Quelle:** {m["quelle"]} · **Risikomuster:** {", ".join(m["risikomuster"]) or "keins"}', '']
    write('05_Motivischer_Materialkatalog.md', '\n'.join(L))


# ============================================================ 08 Morphing
def morph_catalog():
    L = ['# 08 · Morphing-Katalog CINEMATIC AMERICANA', '',
         f'{len(mfs)} Familien (davon {sum(1 for f in mfs if f["pflicht"])} ausdrücklich geforderte), {len(S["ladders"])} Intensitätsleitern, '
         f'{len(S["rmorphs"])} Rhythmus-Morphs, berechnete Nachbarschaften aller Modelle.', '',
         '## Regeln', '',
         '- **Zwischenzustände sind optional.** Jede Familie enthält den berechneten **Direktsprung** vom Start- zum Zielklang. Der Anwender kann jederzeit springen, umkehren oder abbrechen – es gibt keine Pflichtsequenz.',
         '- **Gemeinsame Töne klingen physisch weiter** (gleiche Tonhöhe in derselben Stimme). Hinzukommende Farbtöne setzen als neue Stimme ein, statt eine liegende Stimme zu verdrängen.',
         '- **Rhythmus:** Phasenerhalt statt Warten auf das Zyklusende (siehe 04).',
         '- **Ungeeignete Nachbarschaften:** regulärer Wechsel an der nächsten Akkord- bzw. Taktgrenze, ohne erzwungene Zwischenharmonie und ohne Pause.',
         '- Alles funktioniert bei **UNRUHE 0**.',
         '- Alle Angaben (gehalten, bewegt, endet, setzt ein, gemeinsame Tonklassen) sind aus den tatsächlichen Tonhöhen berechnet und werden von `pruefe_export.py` aus den Exportdateien erneut nachgerechnet.',
         '- **Hörbeispiele** (`midi/morphing/`): Kanal 1 Zwischenzustände, Kanal 3 Bass; gemeinsame Töne sind **gebunden** (nicht neu angeschlagen) – die unabhängige Prüfung liest die MIDI-Dateien und kontrolliert jeden gehaltenen Ton. '
         'Unmittelbar danach – ohne Generalpause – folgt auf Kanal 2/4 der Direktsprung (Start, dann Ziel, je vier Viertel).', '',
         '## Übersicht', '',
         table(['ID', 'Name', 'von', 'nach', 'Zustände (in C)', 'Direktsprung: gehalten', 'Plausibilität'],
               [[f['key'], f['name'] + (' ★' if f['pflicht'] else ''), f'{f["von_id"]} {byid[f["von_id"]]["name"]}', f'{f["nach_id"]} {byid[f["nach_id"]]["name"]}',
                 ' → '.join(c.name_c() for c in f['chords']), ', '.join(nm(p) for p in f['direktsprung']['gehaltene_toene']) or '–', f['plausibilitaet']] for f in mfs]),
         '', '★ = ausdrücklich geforderte Beziehung.', '']
    for f in mfs:
        L += [f'### {f["key"]} · {f["name"]}', '',
              f'- **Ausgang:** {f["von_id"]} {byid[f["von_id"]]["name"]}, Akkord {f["start_akkord_index"]} · **Ziel:** {f["nach_id"]} {byid[f["nach_id"]]["name"]}, Akkord {f["ziel_akkord_index"]}',
              f'- **Typ:** {f["typ"]}' + (f' · Pedal {",".join(nm(p) for p in f["pedal"])}' if f['pedal'] else ''), '',
              table(['Zustand', 'in C', 'Dauer', 'Voicing (MIDI)'], [[f'`{c.code()}`', c.name_c(), c.beats, vtxt(v['bass'], v['ober'])] for c, v in zip(f['chords'], f['voicings'])]), '',
              table(['Schritt', 'Wechsel', 'gehalten', 'bewegt (HT)', 'endet', 'setzt ein', 'gemeinsame Tonklassen', 'Bass'],
                    [[i + 1, f'{proc.tok_chord(s["von"]).name_c()} → {proc.tok_chord(s["nach"]).name_c()}', ', '.join(nm(p) for p in s['gehaltene_toene']) or '–',
                      ', '.join(f'{nm(a)}→{nm(b)} ({d:+d})' for a, b, d in s['bewegte_stimmen']) or '–', ', '.join(nm(p) for p in s['endende_stimmen']) or '–',
                      ', '.join(nm(p) for p in s['einsetzende_stimmen']) or '–', ', '.join(nm(p) for p in s['gemeinsame_tonklassen']) or '–',
                      'liegt' if s['bass_gehalten'] else f'{nm(s["bass_von"])}→{nm(s["bass_nach"])}'] for i, s in enumerate(f['schritte'])]), '']
        d = f['direktsprung']
        L += [f'- **Direktsprung** {proc.tok_chord(d["von"]).name_c()} → {proc.tok_chord(d["nach"]).name_c()}: gehalten ' + (', '.join(nm(p) for p in d['gehaltene_toene']) or '–') +
              ' · bewegt ' + (', '.join(f'{nm(a)}→{nm(b)} ({x:+d})' for a, b, x in d['bewegte_stimmen']) or '–') +
              (' · setzt ein ' + ', '.join(nm(p) for p in d['einsetzende_stimmen']) if d['einsetzende_stimmen'] else ''),
              f'- **Kommentar:** {f["kommentar"]}', f'- **Rhythmische Entwicklung:** {f["rhythmus"]}', f'- **Motivisch / textural:** {f["motivik"]}',
              f'- **Geeignete Zwischenzustände:** ' + (' → '.join(c.name_c() for c in f['chords'][1:-1]) or 'keine nötig (ein Schritt)') + f' · **Dauer gesamt:** {f["dauer_takte"]:g} Takte · **Hörbeispiel:** `{f["midi"]["datei"]}`',
              f'- **Zeitliche Verträglichkeit:** {"ja" if f["dauern_vereinbar"] else "nein"} · **Plausibilität:** {f["plausibilitaet"]} · **Stufe:** {STUFE[f["stufe"]]}', '']
    L += ['## Intensitätsleitern', '', 'Jedes Modell einer Leiter enthält den Ankerkern (Tonmenge) – er bleibt beim Wechsel zur nächsten Stufe als Drehpunkt liegen.', '']
    for ld in S['ladders']:
        L.append(f'- **{ld["id"]} {ld["name"]}** (Ankerkern {{' + ', '.join(nm(p) for p in ld['ankerkern']) + '}): ' +
                 ' → '.join(f'{i} {byid[i]["name"]} (Y {f2(y)})' for i, y in zip(ld['kette'], ld['y'])))
    L += ['', '## Nachbarschaften aller Modelle', '',
          table(['Modell', 'Nachbar 1', 'Nachbar 2', 'Nachbar 3', 'Nachbar 4'],
                [[f'{m["id"]} {m["name"]}'] + [f'{n["id"]} ({n["pivot_von"]}→{n["pivot_nach"]}, {n["stimmfuehrungsdistanz"]} HT, {n["empfehlung"]})' for n in m['nachbarn']] for m in models]), '',
          f'## Regulärer Wechsel empfohlen', '', f'{len(S["regular"])} weit entfernte Paare ohne glatten Drehpunkt (Liste in `daten/morphing.json`). Beispiele: ' +
          '; '.join(f'{a} {byid[a]["name"]} ↔ {b} {byid[b]["name"]}' for a, b, d, v in S['regular'][:10])]
    write('08_Morphing_Katalog.md', '\n'.join(L))


# ============================================================ 10 Stufen und Kernauswahl
def stufen():
    p1 = [m for m in models if m['prio'] == 1]
    rused = sorted({rkey[k] for m in p1 for k in m['rhythmen']}, key=lambda x: int(x[1:]))
    fam = [f for f in mfs if byid[f['von_id']]['prio'] == 1 and byid[f['nach_id']]['prio'] == 1]
    cnt = lambda xs, k: Counter(x[k] for x in xs)
    sh, sr, sm, sf = cnt(models, 'stufe'), cnt(rhythms, 'stufe'), cnt(motifs, 'stufe'), cnt(mfs, 'stufe')
    su = Counter(u['stufe'] for u in data_tex.UNRUHE)
    L = ['# 10 · Umsetzungsstufen A/B/C und Kernauswahl', '',
         '**A – Grundmaterial:** mit vorhandenen Verfahren direkt nutzbar (Akkordfolgen, Voicings, Rhythmen im 4/4, Motive, vorberechnete Morph-Familien, Zwillinge). '
         '**B – Weiterführend:** nutzt vorhandene Verfahren in besonderer Weise (unabhängige Zyklen, Polyakkord- und Quartenlagen mit fester Voicingvorgabe, Pedal-Spezialfälle, Operatoren mit Skaleneinrasten). '
         '**C – Experimentell:** technische Machbarkeit durch Codex zu prüfen. Neue Engine-Funktionen werden **nicht** vorausgesetzt.', '',
         table(['Bereich', 'A', 'B', 'C'], [['Harmoniemodelle', sh['A'], sh['B'], sh['C']], ['Rhythmusmodelle', sr['A'], sr['B'], sr['C']],
                                           ['Motive', sm['A'], sm['B'], sm['C']], ['Morphing-Familien', sf['A'], sf['B'], sf['C']],
                                           ['UNRUHE-Operatoren', su['A'], su['B'], su['C']]]), '',
         '## Elemente der Stufe B und C', '',
         table(['Element', 'Stufe', 'Grund'], [[f'{m["id"]} {m["name"]}', m['stufe'], m['modus']] for m in models if m['stufe'] != 'A'] +
               [[f'{r["id"]} {r["name"]}', r['stufe'], r['art'] + ' – ' + r['funktion'][:90]] for r in rhythms if r['stufe'] != 'A'] +
               [[f'{u["id"]} {u["name"]}', u['stufe'], u['regel'][:110]] for u in data_tex.UNRUHE if u['stufe'] != 'A']), '',
         '## Kernauswahl (Priorität 1)', '',
         f'Für einen ersten spielbaren Stand empfiehlt sich die Kernauswahl: **{len(p1)} Harmoniemodelle** in allen {len(REG)} Regionen, '
         f'{sum(1 for m in p1 if m["y"] < 0.2)} davon unter Y 0,20, mit **{len(rused)} Rhythmusmodellen** ({", ".join(rused)}) und **{len(fam)} Morphing-Familien** zwischen Kernmodellen. '
         'Die vollständige Bibliothek bleibt erhalten; Priorität 2 ergänzt Farben, ersetzt nichts.', '',
         table(['Region', 'Kernmodelle', 'Ergänzung (Priorität 2)'], [[f'{k} {v[0]}', ', '.join(f'{m["id"]} {m["name"]}' for m in p1 if m['region'] == k),
                                                                     ', '.join(f'{m["id"]}' for m in models if m['region'] == k and m['prio'] == 2) or '–'] for k, v in REG.items()]), '',
         '## Hörbeispiele (Dokumentation und technische Kontrolle)', '',
         'Die Szenen kombinieren je ein Modell mit seinen Rhythmen (eine Rolle = ein Rhythmus) und einem zeitlich verträglichen Motiv. Bei Modellen mit Zwilling gibt es A (Original) und B (bedrohter Zwilling „stark“) '
         'mit **identischen Rollen, Einsätzen, Dauern und Velocitys** – geprüft in 11b. Eine Hörabnahme ist ausdrücklich nicht Voraussetzung.', '',
         table(['Profil', 'Modell', 'Motiv (Takt)', 'Rhythmen', 'Datei A', 'Datei B'],
               [[data_tex.PROFILE[s['profil']][0], f'{s["modell"]} {byid[s["modell"]]["name"]}', f'{s["motiv"]} {moid[s["motiv"]]["name"]} ({s["motiv_offset_takt"]})',
                 ', '.join(s['rhythmen']), s['datei_a'], s['datei_b'] or '–'] for s in S['szenen']]), '',
         f'Zusätzlich liegen in `midi/unruhe_ab/` für {len(S["ab"])} Kernmodelle mit Zwilling je drei Dateien (A Original, B Zwilling „leicht“, C Zwilling „stark“) mit identischer Rollen- und Rhythmusstruktur.']
    write('10_Stufen_und_Kernauswahl.md', '\n'.join(L))


# ============================================================ 05b Operatoren
def operatoren():
    L = ['# 05b · Motivische Entwicklungsoperatoren', '',
         'Operatoren verändern vorhandene Motive; sie sind **keine** eigenen Motivformen und werden nicht als Motive gezählt. '
         'Alle Operatoren arbeiten auf den exportierten Notenlisten (Offset, Einsatz, Dauer) und sind vorberechenbar.', '',
         table(['ID', 'Operator', 'Regel', 'Vorbild'], [list(o) for o in S['ops']]), '',
         '## Verwendung nach Intensität und Morphing', '',
         '- **Y < 0,2:** Fragmentierung (O01), Zurücknehmen (O10), Pentatonisierung (O13) – das Thema erscheint als Andeutung.',
         '- **Intime → orchestrale Entwicklung:** Augmentation (O06) und Hymnisierung (O15) über dem Choralrhythmus, dann Instrumentaler Aufbau (O08).',
         '- **Weite:** Weitung (O14) verwandelt Quarten in Quinten und Sexten in Oktaven.',
         '- **Bittersüß:** Endungstausch (O03) und Seufzer-Anhang (O16).',
         '- **Frage und Antwort:** O11 mit den Partnerpaaren M03/M04 und M06/M07.',
         '- **UNRUHE:** Verfremdung (O12) nur über Zwilling bzw. UNRUHE-Band.', '',
         '## Berechnete Beispiele', '',
         'Die folgenden Ergebnisse sind mit den Operatorregeln berechnet und in `daten/motive.json` (operator_beispiele) exportiert; '
         'die unabhängige Prüfung rechnet O01, O06 und O15 nach und kontrolliert die Skalenangaben.', '']
    for d in S['opdemo']:
        mo = moid[d['motiv']]
        L.append(f'- **{d["operator"]}** auf {mo["id"]} {mo["name"]}: ' + ' '.join(f'{nm(n["offset"])}{dn(n["dauer"], mo["raster"])}' for n in d['noten']) +
                 f' · Zielskala {d["ziel_skala"]} · ' + ('alle Töne in der Skala' if d['alle_toene_in_skala'] else 'verlässt die Skala (beabsichtigt)'))
    write('05b_Motivische_Entwicklungsoperatoren.md', '\n'.join(L))


# ============================================================ 11 Konsistenz (Generatorseite)
def consistency():
    iss = S['issues']
    cnt = Counter(i[0] for i in iss)
    L = ['# 11 · Musikalischer Konsistenzprüfbericht CINEMATIC AMERICANA', '',
         'Drei Prüfstufen: (1) die Prüfung im Generator während der Erzeugung (dieser Bericht), (2) die **unabhängige Exportprüfung** `pruefe_export.py`, die nur die exportierten JSON-, CSV- und MIDI-Dateien liest und alles neu berechnet (Bericht 11b), '
         '(3) der **Mutationstest** `mutationstest.py`, der absichtlich fehlerhafte Kopien des Pakets erzeugt und nachweist, dass die Exportprüfung jeden eingebauten Fehler meldet (Bericht 11c).', '',
         f'## Generatorprüfung: Fehler {cnt.get("FEHLER", 0)} · Warnungen {cnt.get("WARNUNG", 0)} · Hinweise {cnt.get("HINWEIS", 0)}', '']
    if iss:
        L += [table(['Schwere', 'Bereich', 'ID', 'Befund'], [list(i) for i in iss]), '']
    L += [table(['Bereich', 'Prüfung'], [
        ['Akkorde', 'Tonmenge = Grundton + Qualitätsintervalle; Voicing-Tonklassen = Tonmenge; o7/ø7 getrennt'],
        ['Symmetrische Akkorde', 'aug/o7 kanonisch mit Grundton = Bass; gleiche Tonmenge wird nie als Wechsel gezählt'],
        ['Bass', 'Basston = Bass-Tonklasse, tiefste Stimme; bei Pedal = Pedal'],
        ['Tonartanker', 'jedes Modell enthält Tonika-Grundton oder Tonika-Bass; keine dauerhafte Verschiebung'],
        ['Dauern', 'Akkorddauern lückenlos, Periode taktgleich'],
        ['Stimmführung', 'zyklisch optimierte Voicings; Sprünge > 5 HT in ruhigen Modellen werden gemeldet'],
        ['Eigenständigkeit', 'keine identischen Folgen (auch transponiert/rotiert); verwandte Paare unten'],
        ['Zwillinge', 'nur Halbtonverschiebungen, Bass unverändert, Gemeinsamtonmenge berechnet'],
        ['Rhythmik', 'Perioden, Zyklen (Wiederkehr = kgV), Akzentlage je Zeitart (Triolen/6/8), Überlappungen, Funktionscodes'],
        ['Motive', 'Skala, Stütze, Endungen, Qualitätskonflikte, zeitliche Verträglichkeit mit allen Modellen, Risikomuster'],
        ['Morphing', 'Start im Quellmodell, Ziel im Zielmodell, Schrittanalyse aus Tonhöhen, Direktsprung, Dauern'],
        ['XY', 'Region ↔ Koordinate, 5×5-Raster ohne Lücke, Abdeckung, Systemverteilung über X'],
        ['Szenen', 'jede Szene nutzt ein laut Zeitprüfung verträgliches Motiv an einer verträglichen Taktposition; A/B mit identischer Struktur'],
        ['MIDI', 'keine überlappenden Anschläge gleicher Note je Kanal; gehaltene Gemeinsamtöne in Morph-Beispielen gebunden'],
        ['Verweise', 'Rhythmus-, Motiv-, Profil- und Modellverweise existieren']]), '',
          '## Verwandte Modellpaare (gemeinsame Akkorde, aber eigenständige Folge)', '']
    def bigr(m):
        ch = m['chords']
        return {(frozenset(a.pcs), frozenset(b.pcs)) for a, b in zip(ch, ch[1:] + ch[:1])}
    rows = []
    for a, b, j in S['sims']:
        A, B = byid[a], byid[b]
        rows.append([f'{a} {A["name"]}', f'{b} {B["name"]}', j, round(len(bigr(A) & bigr(B)) / len(bigr(A) | bigr(B)), 2)])
    L += [table(['Modell A', 'Modell B', 'Akkordmengen (Jaccard)', 'Übergänge (Jaccard)'], rows), '',
          f'Kritische Paare (Akkordmengen ≥ 0,75 **und** Übergänge ≥ 0,4): **{sum(1 for r in rows if r[2] >= 0.75 and r[3] >= 0.4)}**.', '',
          '## Entscheidungen gegenüber Grundlagenbericht und X-MAS-Paket', '',
          table(['Thema', 'Umsetzung im AMERICANA-Material'], [
              ['Symmetrische Akkorde', 'aug/o7 kanonisch (Grundton = Bass); o7 und ø7 getrennt; gleiche Tonmenge wird nie als Wechsel gezählt'],
              ['Quarten- und Polyakkorde', 'neu: Q3/Q4 (Grundton = tiefster Quartton) und POLY (zwei Dreiklänge); Tonmengen werden in der Exportprüfung aus den Bestandteilen nachgerechnet'],
              ['Voicing-Drift', 'leichter Registerzug (pull 0,35) im Voicing-Generator verhindert, dass sich Oberstimmen über eine Periode wegschieben'],
              ['Gemeinsame Töne in Hörbeispielen', 'werden in Harmonik- und Morph-MIDIs gebunden; die Exportprüfung kontrolliert das in jeder Morph-Datei'],
              ['Überlappende Anschläge', 'MIDI-Schreiber verhindert Überlappungen gleicher Tonhöhe je Kanal; die Exportprüfung liest alle MIDI-Dateien mit eigenem Parser'],
              ['A/B für UNRUHE', 'identische Rollen, Einsätze, Dauern und Velocitys; je Rolle nur ein Rhythmusmodell'],
              ['Westernrhythmik', 'nur punktuell (Prärie-Galopp, Stufe B); Grundmaterial im 4/4 ohne Country-Backbeat'],
              ['Ähnlichkeitsprüfung', 'nur offline (Risikomuster), keine Echtzeit-Negativliste']]), '',
          '## Nicht geprüft', '',
          '- **Keine Hörabnahme.** Die MIDI-Hörproben wurden erzeugt, aber nicht von Menschen angehört. Alle Wirkungsbeschreibungen sind musiktheoretisch begründet, nicht empirisch geprüft.',
          '- **Kein Vergleich mit Originalpartituren** (nicht zugänglich); nur Risikomuster und interne Unterscheidbarkeit.',
          '- **Gewichtungen, σ, Texturkurven, UNRUHE-Bänder** sind Empfehlungen und nicht im Spielbetrieb kalibriert.',
          '- **Tonfunktionen NX, Q, T, A*±1** werden in den Hörproben nach den hier dokumentierten Regeln realisiert; die Engine kann eigene Regeln anwenden.']
    write('11_Konsistenzpruefbericht.md', '\n'.join(L))


# ============================================================ Platzhalter
def fill():
    xy = S['xy']
    prof_t = table(['Profil', 'Name', 'Beschreibung', 'Modelle'], [[k, v[0], v[1], ', '.join(m['id'] for m in models if m['textur'] == k)] for k, v in data_tex.PROFILE.items()])
    curves = table(['Profil', 'Rolle', 'Einblendung Y', 'Ausblendung Y', 'max. Dichte', 'Instrumentierungsempfehlung'],
                   [[v[0], role, f'{f2(p["ein"][0])}–{f2(p["ein"][1])}', (f'{f2(p["aus"][0])}–{f2(p["aus"][1])}' if 'aus' in p else '–'), f2(p['max']), v[3].get(role, '–')]
                    for k, v in data_tex.PROFILE.items() for role, p in v[2].items()])
    regs = table(['Region', 'Name', 'Zentrum X/Y', 'Ausdruck', 'Modelle (★ = Kernauswahl)'],
                 [[k, v[0], f'{f2(v[1])} / {f2(v[2])}', v[3], ', '.join(m['id'] + ('★' if m['prio'] == 1 else '') for m in models if m['region'] == k)] for k, v in REG.items()])
    g = xy['raster5x5']
    raster = table(['', 'X 0–0,2', 'X 0,2–0,4', 'X 0,4–0,6', 'X 0,6–0,8', 'X 0,8–1'],
                   [[f'Y {f2(gy/5)}–{f2((gy+1)/5)}'] + [g[f'{gx},{gy}'] for gx in range(5)] for gy in range(4, -1, -1)])
    syst = table(['Harmoniesystem', 'X-Spanne', 'Anzahl'], [[k, f'{f2(v[0])}–{f2(v[1])}', v[2]] for k, v in xy['system_x'].items()])
    stats = (f'- Modelle: **{xy["gesamt"]}** · davon Y < 0,10: **{xy["y_unter_010"]}** · Y < 0,20: **{xy["y_unter_020"]}** · unten links (X < 0,33, Y < 0,33): **{xy["unten_links"]}** · obere Zone (Y ≥ 0,66): **{xy["oben"]}**\n'
             f'- mittlerer Abstand zum nächsten Modell im Band Y < 0,20: **{f2(xy["nn_abstand_y_unter_020"])}**\n'
             f'- Feldabdeckung (21×21 Prüfpunkte, max. Gewicht ≥ 0,3): **{xy["abdeckung_ge_03"]*100:.1f} %**, ≥ 0,5: **{xy["abdeckung_ge_05"]*100:.1f} %**\n'.replace('.', ',') +
             f'- leere 5×5-Zellen: **{len(xy["leere_zellen"])}**\n- Kernauswahl (Priorität 1): **{xy["prio1"]["anzahl"]}** Modelle in allen **{len(xy["prio1"]["regionen"])}** Regionen, **{xy["prio1"]["y_unter_020"]}** unter Y 0,20')
    uops = table(['ID', 'Operator', 'Band', 'Regel', 'Färbung (X)', 'Intensität (Y)', 'Stufe', 'Vorbild'],
                 [[u['id'], u['name'], f'{u["band"][0]}–{u["band"][1]}', u['regel'], u['x_regel'], u['y_regel'], u['stufe'], u['vorbild']] for u in data_tex.UNRUHE])
    tw = []
    for m in [x for x in models if x['zwillinge']]:
        tw.append([f'{m["id"]} {m["name"]}', ', '.join(m['zwilling']),
                   ' · '.join(c.name_c() for c in m['chords']),
                   ' · '.join('{' + ' '.join(nm(p) for p in c['tonklassen']) + '}' for c in m['zwillinge']['leicht']),
                   ' · '.join('{' + ' '.join(nm(p) for p in c['tonklassen']) + '}' for c in m['zwillinge']['stark'])])
    twins = table(['Modell', 'Operationen', 'Original (C)', 'Zwilling leicht (Tonmengen)', 'Zwilling stark (Tonmengen)'], tw)
    bv = table(['ID', 'Verwandlung', 'Modell', 'harmonischer Zwilling', 'rhythmischer Zwilling', 'Rhythmen', 'UNRUHE-Operatoren', 'Dateien'],
               [[b['id'], b['name'], f'{b["modell"]} {byid[b["modell"]]["name"]}', b['harmonischer_zwilling'], b['rhythmischer_zwilling'], ', '.join(b['rhythmen']),
                 ', '.join(b['unruhe_operatoren']), f'{b["datei_a"]} / {b["datei_b"]}'] for b in S['bv']])
    rtw = table(['Rhythmus', 'Stufe', 'Veränderung je Spur'],
                [[f'{t["rhythmus"]} {rby[t["rhythmus"]]["name"]}', t['stufe'],
                  '; '.join(f'{role}: ' + (', '.join(f'{a[0]}→{b["einsatz"]}' for a, b in zip(sorted(rby[t["rhythmus"]]['lanes'][role]), evs) if a[0] != b['einsatz']) or 'Akzentverschiebung')
                            for role, evs in t['spuren'].items())] for t in S['rtw']])
    rep = {'{{BEDROHT}}': bv, '{{RZW}}': rtw, '{{PROFILE}}': prof_t, '{{KURVEN}}': curves, '{{REGIONEN}}': regs, '{{RASTER}}': raster, '{{SYSTEME}}': syst, '{{STATISTIK}}': stats,
           '{{UNRUHE_OPS}}': uops, '{{ZWILLINGE}}': twins, '{{N_H}}': str(len(models)), '{{N_R}}': str(len(rhythms)), '{{N_M}}': str(len(motifs)),
           '{{N_F}}': str(len(mfs)), '{{N_P1}}': str(xy['prio1']['anzahl']), '{{N_XA}}': str(sum(1 for m in models if m['profil'] == 'XA')),
           '{{N_TW}}': str(sum(1 for m in models if m['zwilling'])), '{{N_Y20}}': str(xy['y_unter_020']), '{{N_Y10}}': str(xy['y_unter_010'])}
    for p in glob.glob(_os.path.join(BASE, 'texte', '*.md')):
        s = open(p, encoding='utf-8').read()
        for k, v in rep.items():
            s = s.replace(k, v)
        s = re.sub(r'\{\{IDN:([a-z_0-9]+)\}\}', lambda mm: f'{bykey[mm.group(1)]["id"]} „{bykey[mm.group(1)]["name"]}“', s)
        s = re.sub(r'\{\{ID:([a-z_0-9]+)\}\}', lambda mm: bykey[mm.group(1)]['id'], s)
        left = re.findall(r'\{\{[^}]+\}\}', s)
        if left:
            raise SystemExit(f'offene Platzhalter in {p}: {left}')
        write(_os.path.basename(p), s)


harm_catalog()
rhythm_catalog()
motif_catalog()
morph_catalog()
stufen()
operatoren()
consistency()
fill()
print('Dokumente erzeugt')
