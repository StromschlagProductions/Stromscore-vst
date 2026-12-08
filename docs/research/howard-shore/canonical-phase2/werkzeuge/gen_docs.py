"""Erzeugt die tabellarischen Markdown-Kataloge und den Konsistenzprüfbericht aus state.pkl
und füllt die Platzhalter der handgeschriebenen Texte."""
import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__))
import pickle, os, re, math, glob
from collections import Counter, defaultdict
import data_harm, data_tex, proc
from theory import pname, QUAL_DE, SCALES, SUFFIX

S = pickle.load(open(_os.path.join(BASE, 'state.pkl'), 'rb'))
OUT = _os.path.join(BASE, 'out', 'STROMSCORE_Shore_Phase2')
models, rhythms, motifs, mfs = S['models'], S['rhythms'], S['motifs'], S['mfs']
byid = {m['id']: m for m in models}
rby = {r['id']: r for r in rhythms}
rkey, mkey, hkey = S['rkey'], S['mkey'], S['hkey']
REF = 48
REG = data_harm.REGIONS
SICH = {'B': 'B – Klasse belegt', 'A': 'A – eigene Analyse', 'D': 'D – freie Ableitung'}
STUFE = {'A': 'A – Grundmaterial', 'B': 'B – Erweiterung', 'C': 'C – experimentell'}


def nm(p):
    return pname(p % 12)


def vtxt(bass, ober):
    return f'{REF+bass} ({nm(bass)}) ‖ ' + ' '.join(f'{REF+p}' for p in ober) + '  [' + ' '.join(nm(p) for p in ober) + ']'


def table(header, rows):
    out = ['| ' + ' | '.join(header) + ' |', '|' + '|'.join('---' for _ in header) + '|']
    for r in rows:
        out.append('| ' + ' | '.join(str(x).replace('|', '/') for x in r) + ' |')
    return '\n'.join(out)


def write(name, text):
    with open(f'{OUT}/{name}', 'w', encoding='utf-8') as fh:
        fh.write(text.strip() + '\n')


# ======================================================================== 03 Harmonik
def harm_catalog():
    L = ['# 03 · Harmonischer Materialkatalog', '',
         'Stilprofil „Shore / Mittelerde“ · Phase 2 · 80 eigenständige, transponierbare Modelle.', '',
         '## Lesehilfe', '',
         '- **Tonzentrum = Offset 0.** Alle Grundtöne, Bässe und Voicings sind Halbtonabstände zum Tonzentrum. Akkordsymbole stehen beispielhaft in **C**.',
         '- **Akkord-Code** `Grundton:Qualität[/Bass]` – z. B. `8:M/0` = Dur-Dreiklang auf ♭6 mit Bass auf dem Tonzentrum (in C: A♭/C). '
         '`CL[…]` = Cluster mit explizit genannter Tonmenge, `POLY[a+b]` = zwei Dreiklänge gleichzeitig.',
         '- **Dauern** in Vierteln (4/4). **Periode** = Länge eines vollständigen Durchlaufs in Takten.',
         '- **Voicing** als MIDI-Noten im Beispiel C (Offset 0 = MIDI 48): `Bass ‖ Oberstimmen`. Die Oktavbezeichnung ist DAW-abhängig; deshalb nur MIDI-Nummern.',
         '- **Stimmbewegung** = Halbtonbewegung jeder Oberstimme beim Wechsel zum nächsten Akkord (letzter Wert: Rückkehr zum Periodenanfang).',
         '- **Sicherheit:** B = Progressionsklasse durch Quelle belegt · A = eigene Analyse auf Grundlage belegter Merkmale · D = freie kompositorische Ableitung. '
         'Kein Modell ist ein Zitat; „belegt“ bezieht sich immer auf die Klasse, nie auf eine konkrete Filmpassage.',
         '- **Stufe:** A = Grundmaterial für die erste spielbare Version · B = Erweiterung mit vorhandenen Verfahren · C = experimentell.', '',
         '### Qualitätscodes', '',
         table(['Code', 'Intervalle über Grundton', 'Bedeutung'],
               [[k, ','.join(map(str, v)), QUAL_DE[k]] for k, v in __import__('theory').QUAL.items()] +
               [['CL', 'explizite Tonmenge', QUAL_DE['CL']], ['POLY', 'zwei Dreiklänge', QUAL_DE['POLY']]]), '',
         '**Unterscheidung verminderter Septakkorde (Korrektur zu Phase 1):** `o7` = vollverminderter Septakkord (0, 3, 6, 9 – kleine Terzen gestapelt, z. B. B°7 = B–D–F–A♭); '
         '`ø7` = halbverminderter Septakkord (0, 3, 6, 10 – verminderter Dreiklang plus kleine Septime, z. B. Dø7 = D–F–A♭–C). Beide kommen im Katalog getrennt vor.', '',
         '## Übersicht', '',
         table(['ID', 'Name', 'Region', 'X', 'Y', 'System', 'Folge in C', 'Takte', 'Stufe', 'Sich.'],
               [[m['id'], m['name'], REG[m['region']][0], m['x'], m['y'], m['system'], ' – '.join(c.name_c() for c in m['chords']),
                 f"{m['periode_takte']:g}", m['stufe'], m['sicherheit']] for m in models]), '']
    for rk, (rname, rx, ry, rtxt) in REG.items():
        ms = [m for m in models if m['region'] == rk]
        L += [f'## {rk} · {rname}', '', f'*Zentrum X {rx:.2f} · Y {ry:.2f} — {rtxt}*', '']
        for m in ms:
            L += [f'### {m["id"]} · {m["name"]}', '',
                  f'- **Ausdruck:** {m["ausdruck"]}',
                  f'- **XY:** X {m["x"]:.2f} · Y {m["y"]:.2f} · Einflussradius σ {m["sigma"]:.3f}',
                  f'- **Harmoniesystem / Modus:** {m["system"]} · {m["modus"]}',
                  f'- **Pedal:** ' + (', '.join(f'{p} ({nm(p)})' for p in m['pedal']) + ' · MIDI ' + ', '.join(str(REF + p) for p in m['pedal_pitches']) if m['pedal'] else 'keins'),
                  f'- **Periode:** {m["periode_takte"]:g} Takte 4/4 · Folge: `' + ' '.join(f'{c.code()}@{c.beats}' for c in m['chords']) + '`', '']
            rows = []
            t = 0
            for c, v in zip(m['chords'], m['voicings']):
                rows.append([t, c.beats, f'`{c.code()}`', c.name_c(), QUAL_DE[c.q], ','.join(map(str, c.pcs)), f'{c.bass_pc} ({nm(c.bass_pc)})', vtxt(v['bass'], v['ober'])])
                t += c.beats
            L.append(table(['Start', 'Dauer', 'Code', 'in C', 'Qualität', 'Tonklassen', 'Bass', 'Voicing (MIDI, Beispiel C)'], rows))
            if m['additiv']:
                L += ['', '**Additive Einsätze (jede Note bleibt bis Periodenende liegen):** ' +
                      ', '.join(f'{nm(p)} (Offset {p}, MIDI {REF+p}) ab Viertel {s}, Dauer {d}' for (p, s, d) in m['additiv'])]
            mv = []
            for i, x in enumerate(m['stimmbewegung']):
                if x is None:
                    continue
                j = (i + 1) % len(m['chords']) + 1
                mv.append(f'{i+1}→{j}: ' + ','.join(f'{d:+d}' if d else '0' for d in x) + f' (Σ {sum(abs(d) for d in x)})')
            L += ['', '- **Stimmbewegung:** ' + ('; '.join(mv) if mv else 'additiv – Töne kommen hinzu, keine Bewegung'),
                  '- **Begründung:** ' + m['begruendung'],
                  '- **Rhythmische Begleitung:** ' + ', '.join(f'{rkey[k]} {rby[rkey[k]]["name"]}' for k in m['rhythmen']) + f' · Texturprofil {m["profil"]} ({data_tex.PROFILE[m["profil"]][0]})',
                  '- **Morph-Nachbarn (berechnet):** ' + '; '.join(
                      f'{n["id"]} {byid[n["id"]]["name"]} (Akkord {n["pivot_von"]}→{n["pivot_nach"]}, Distanz {n["stimmfuehrungsdistanz"]} HT, {n["gemeinsame_toene"]} gemeinsame Töne → {n["empfehlung"]})'
                      for n in m['nachbarn']),
                  f'- **Quellenbezug:** {m["quelle"]} · **Sicherheit:** {SICH[m["sicherheit"]]} · **Stufe:** {STUFE[m["stufe"]]}']
            if m['hinweis']:
                L.append(f'- **Hinweis:** {m["hinweis"]}')
            L.append('')
    write('03_Harmonischer_Materialkatalog.md', '\n'.join(L))


# ======================================================================== 04 Rhythmik
def grid(r, role, evs):
    per = r['lane_perioden'].get(role, r['periode'])
    cells = ['.'] * per
    for (a, b, c, d) in evs:
        for k in range(a + 1, min(per, a + b)):
            if cells[k] == '.':
                cells[k] = '-'
    for (a, b, c, d) in evs:
        cells[a] = 'X' if c >= 90 else ('x' if c >= 60 else 'g')
    bar = r['raster'] if r['takt'] == '4/4' else (4 if r['raster'] == 16 else 3)
    s = ''
    for i, ch in enumerate(cells):
        if i and i % bar == 0:
            s += '|' if r['takt'] == '4/4' else ' '
        s += ch
    return s


def rhythm_catalog():
    L = ['# 04 · Rhythmischer Materialkatalog', '',
         f'{len(rhythms)} vollständige rhythmische Modelle. Jedes Modell enthält eine oder mehrere Spuren (STROMSCORE-Rollen) mit exakten Einsätzen, Dauern, Velocities und Tonfunktionen.', '',
         '## Konventionen', '',
         '- **Raster 16** = Sechzehntel im 4/4-Takt. **Raster 12** = Achteltriolen im 4/4-Takt (12/8-Gefühl ohne Taktartwechsel).',
         '- **Taktbezug 4/4**: Periode ist ein Vielfaches eines Takts. **Zyklus**: unabhängige Periode (z. B. 20 Sechzehntel = 5/4), die *nicht* auf 4/4 gekürzt wird, '
         'sondern phasenverschoben weiterläuft und nach der angegebenen Zahl von 4/4-Takten wieder auf der Eins landet. DAW-Tempo und -Taktart bleiben unverändert.',
         '- **Raster-Darstellung:** `X` Akzent (Velocity ≥ 90) · `x` normal (60–89) · `g` leise (< 60) · `-` Haltedauer · `.` Pause · `|` Taktstrich. '
         'Bei Zyklen trennt ein Leerzeichen die Viertel (bzw. Triolen-Viertel).', '',
         '### Tonfunktionen', '',
         table(['Code', 'Bedeutung'], [
             ['B', 'Basston des aktuellen Akkords'], ['B+12 / B-12', 'Bass eine Oktave höher/tiefer'],
             ['Q', 'Quinte über dem Bass (fehlt sie im Akkord: nächster Akkordton über Bass+7)'], ['T', 'Terz (bei terzlosen Klängen: None bzw. Vorhaltston)'],
             ['A1 … A6', 'Oberstimmen des aktuellen Voicings von unten'], ['A*', 'höchste Oberstimme'], ['P', 'tiefster Pedalton'],
             ['NX', 'Skalenschritt zum Basston des nächsten Akkords (nächstgelegen); ohne Akkordwechsel = B'],
             ['V / V-', 'alle Oberstimmen / alle außer der höchsten'], ['DR:tief, DR:fell, DR:mittel, DR:hoch, DR:metall', 'Drum-Funktionsspuren; Instrument wählt der Anwender']]), '',
         '## Übersicht', '',
         table(['ID', 'Name', 'Raster', 'Taktbezug', 'Periode', 'Wiederkehr (Takte)', 'Spuren', 'Stufe', 'Sich.'],
               [[r['id'], r['name'], r['raster'], r['takt'], r['periode'], r['wiederkehr_takte'], ', '.join(r['lanes']), r['stufe'], r['sicherheit']] for r in rhythms]), '']
    groups = [('4/4 · ruhige Flächen, Bässe, Pastorales, Arpeggien, Pulse, Marsch', lambda r: r['takt'] == '4/4'),
              ('Unabhängige Zyklen (getrennt dokumentiert)', lambda r: r['takt'] != '4/4')]
    for gname, pred in groups:
        L += [f'## {gname}', '']
        for r in [x for x in rhythms if pred(x)]:
            L += [f'### {r["id"]} · {r["name"]}', '',
                  f'- **Raster / Taktbezug:** {r["raster"]} · {r["takt"]} · Periode {r["periode"]} Schritte · Wiederkehr nach {r["wiederkehr_takte"]} Takt(en) 4/4',
                  f'- **Funktion:** {r["funktion"]}', f'- **Ausdruck:** {r["ausdruck"]}',
                  f'- **Harmonische Voraussetzung:** {r["voraussetzung"]}']
            if r['variation']:
                L.append(f'- **Variation:** {r["variation"]}')
            L += [f'- **Quelle / Sicherheit / Stufe:** {r["quelle"]} · {SICH[r["sicherheit"]]} · {STUFE[r["stufe"]]}', '', '```']
            for role, evs in r['lanes'].items():
                per = r['lane_perioden'].get(role, r['periode'])
                L.append(f'{role:<13} {grid(r, role, sorted(evs))}' + (f'   (Spurperiode {per})' if role in r['lane_perioden'] else ''))
            L += ['```', '']
            rows = []
            for role, evs in r['lanes'].items():
                for (a, b, c, d) in sorted(evs):
                    rows.append([role, a, b, c, d])
            if len(rows) <= 40:
                L.append(table(['Spur', 'Einsatz', 'Dauer', 'Velocity', 'Funktion'], rows))
            else:
                L.append(f'*{len(rows)} Ereignisse – vollständige Liste in `daten/rhythmus_ereignisse.csv`.*')
            L.append('')
    L += ['## Rhythmus-Morphs (Übergangsketten innerhalb einer Rolle)', '']
    for rm in S['rmorphs']:
        L += [f'### {rm["id"]} · {rm["name"]} ({rm["rolle"]})', '', 'Kette: ' + ' → '.join(f'{i} {rby[i]["name"]}' for i in rm['kette']), '']
        L.append(table(['Schritt', 'gemeinsame Taktpositionen (16tel)', 'neu', 'entfallen'],
                       [[f'{s["von"]}→{s["nach"]}', ','.join(map(str, s['gemeinsame_taktpositionen'])) or '–', ','.join(map(str, s['neu'])) or '–',
                         ','.join(map(str, s['entfallen'])) or '–'] for s in rm['schritte']]))
        L.append('')
    L += ['*Gemeinsame Taktpositionen sind auf das Sechzehntelraster eines 4/4-Takts normiert (Triolenpositionen gerundet). '
          'Sie zeigen, welche Einsätze beim Übergang liegen bleiben – der Morph fügt Ereignisse hinzu oder nimmt sie weg, statt das Muster auszutauschen.*']
    write('04_Rhythmischer_Materialkatalog.md', '\n'.join(L))


# ======================================================================== 05 Motivik
def dur_name(d, raster):
    if raster == 12:
        return {1: '♪³', 2: '♩³', 3: '♩', 6: '𝅗𝅥', 12: '𝅝'}.get(d, f'{d}/12')
    return {1: '𝅘𝅥𝅯', 2: '♪', 3: '♪.', 4: '♩', 6: '♩.', 8: '𝅗𝅥', 12: '𝅗𝅥.', 16: '𝅝', 32: '𝅝𝅝'}.get(d, f'{d}/16')


def motif_catalog():
    L = ['# 05 · Motivischer Materialkatalog', '',
         f'{len(motifs)} eigenständige Motivformen mit Stützharmonik, Endungsvarianten und Entwicklungsoperatoren.', '',
         '## Konventionen', '',
         '- Tonhöhen als Offset zum Tonzentrum (0), Tonnamen beispielhaft in C. Einsatz und Dauer in Rasterschritten (16 = Sechzehntel, 12 = Achteltriolen).',
         '- **Stütze** = Akkord, der während der Note klingen muss. **Schwerpunkte** (Raster 16: Viertel 1 und 3; Raster 12: Halbe; 5er-Zyklus: Viertel 1 und 4) sind *immer* Akkordtöne der Stütze – automatisch geprüft. '
         'Nebenzeiten dürfen Durchgangs- oder Nebentöne der angegebenen Skala sein.',
         '- **Kompatible Modelle** werden berechnet: „vollständig“ = alle Stützakkorde kommen im Harmoniemodell vor (Tonklassengleichheit, Grundtonbezug 0).',
         '- **Ähnlichkeitsrisiko:** Die Motive wurden ohne Vorlage einer Shore-Melodie entworfen. Ein Abgleich mit Originalmelodien wurde **nicht** durchgeführt '
         '(Partituren standen nicht zur Verfügung). Geprüft wurde nur die Unterscheidbarkeit der Motive untereinander (Intervallfolge und Rhythmus). '
         'Für die Produktion empfiehlt sich eine Sperrliste im Plugin (siehe Codex-Übergabe).', '',
         '## Entwicklungsoperatoren', '',
         table(['ID', 'Operator', 'Regel', 'Vorbild'], [list(o) for o in S['ops']]), '',
         '## Übersicht', '',
         table(['ID', 'Name', 'Rolle', 'Skala', 'Kontur', 'Ambitus', 'XY', 'Partner', 'Operatoren'],
               [[m['id'], m['name'], m['rolle'], m['skala'], f'`{m["kontur"]}`', m['ambitus'], f'{m["xy"][0]:.2f}/{m["xy"][1]:.2f}',
                 mkey.get(m['paar'], '–') if m['paar'] else '–', ', '.join(m['operatoren'])] for m in motifs]), '']
    for m in motifs:
        line = ' '.join(f'{nm(p)}{dur_name(d, m["raster"])}' for (p, o, d) in m['noten'])
        L += [f'### {m["id"]} · {m["name"]}', '',
              f'- **Ausdruck / Rolle:** {m["ausdruck"]} · {m["rolle"]} · XY {m["xy"][0]:.2f}/{m["xy"][1]:.2f}',
              f'- **Skala:** {m["skala"]} ({",".join(map(str, SCALES[m["skala"]]))}) · Raster {m["raster"]} · Länge {m["laenge_schritte"]} Schritte' + (' · unabhängiger 5/4-Zyklus' if m['zyklus'] else ''),
              f'- **Tonfolge in C:** {line}',
              f'- **Intervalle:** {", ".join(f"{i:+d}" for i in m["intervalle"])} · Ambitus {m["ambitus"]} HT', '']
        L.append(table(['Offset', 'in C', 'Einsatz', 'Dauer', 'Stütze'],
                       [[p, nm(p), o, d, proc.chord_at(m['stuetze'], o)] for (p, o, d) in m['noten']]))
        L += ['', '- **Stützharmonik:** ' + ' · '.join(f'{a}–{a+b}: `{t}` ({proc.tok_chord(t).name_c()})' for (a, b, t) in m['stuetze'])]
        if m['reharm']:
            L.append('- **Reharmonisierung (O04, geprüft):** ' + ' · '.join(f'{a}–{a+b}: `{t}` ({proc.tok_chord(t).name_c()})' for (a, b, t) in m['reharm']))
        for k, e in m['endungen'].items():
            L.append(f'- **Endung „{k}“ (ab Schritt {e["ab"]}, geprüft):** ' + ' '.join(f'{nm(p)}{dur_name(d, m["raster"])}' for (p, o, d) in e['noten']) +
                     ' · Stütze ' + ', '.join(f'`{t}`' for (_, _, t) in e['stuetze']))
        if m['paar']:
            L.append(f'- **Call-and-Response-Partner:** {mkey[m["paar"]]}')
        full = [i for i, k in m['kompatible_modelle'] if k == 'vollständig']
        part = [i for i, k in m['kompatible_modelle'] if k == 'teilweise']
        L.append('- **Kompatible Modelle:** ' + (', '.join(full) if full else '– (Stütze als eigene Folge spielbar)') + (f' · teilweise: {", ".join(part[:8])}' if part else ''))
        L.append(f'- **Operatoren:** {", ".join(m["operatoren"])} · **Quelle:** {m["quelle"]} · **Sicherheit:** {SICH[m["sicherheit"]]}')
        if m['hinweis']:
            L.append(f'- **Hinweis:** {m["hinweis"]}')
        L.append('')
    write('05_Motivischer_Materialkatalog.md', '\n'.join(L))


# ======================================================================== 08 Morphing
def morph_catalog():
    L = ['# 08 · Morphing-Katalog', '',
         f'{len(mfs)} harmonische Morphing-Familien, {len(S["ladders"])} Intensitätsleitern, {len(S["rmorphs"])} Rhythmus-Morphs, berechnete Nachbarschaften aller 80 Modelle '
         'und eine Liste empfohlener regulärer Wechsel.', '',
         '## Prinzip', '',
         'Alle Voicings dieses Katalogs sind **berechnet und geprüft**, nicht beschrieben: Der Startklang ist das tatsächliche Voicing aus dem Quellmodell, '
         'jeder Folgezustand wird mit minimaler Stimmbewegung gesetzt, und für jeden Schritt werden gehaltene Töne, bewegte Stimmen (mit Halbtonwert), '
         'endende Stimmen und gemeinsame Tonklassen aus den echten Tonhöhen ermittelt. Jeder Endklang muss als Akkord (Tonklassen *und* Bass) im Zielmodell vorkommen.', '',
         'Morphing funktioniert bei **UNRUHE 0**: keine Familie benötigt Dissonanz oder Instabilität als Brücke. '
         'Wo keine organische Verbindung besteht, wird ein **regulärer Wechsel** empfohlen – ohne erzwungene Zwischenharmonie und ohne automatische Generalpause.', '',
         '### Korrekturen gegenüber Phase 1', '',
         '- **MF1 (jetzt MF01):** Phase 1 nannte „pro Schritt nur 2 Stimmen“ – beim Schritt I → IV/1 bewegen sich tatsächlich drei Oberstimmen (G→F, E→F, G→A). '
         'Die Angaben werden jetzt aus den echten Tonhöhen berechnet.',
         '- **MF3 (jetzt MF03):** Phase 1 bezeichnete `[0,10,15,19]` als „3:m“ – diese Töne (C, B♭, E♭, G) ergeben jedoch E♭-Dur über C bzw. Cm7, nicht e♭-Moll. '
         'Außerdem ist der R-Partner von a-Moll C-Dur, nicht E♭. Neu: C → c (P) → E♭ (R) → e♭ (P) mit tatsächlich G♭ im Zielklang.',
         '- MF14 aus Phase 1 („kein Morph: harter Schnitt oder Generalpause“) entfällt; reguläre Wechsel erfolgen an der Takt- oder Periodengrenze ohne automatische Pause.', '',
         '## Übersicht der Familien', '',
         table(['ID', 'Name', 'Typ', 'von', 'nach', 'Zustände (in C)', 'Takte', 'Plausibilität'],
               [[f['key'], f['name'], f['typ'], f'{f["von_id"]} {byid[f["von_id"]]["name"]}', f'{f["nach_id"]} {byid[f["nach_id"]]["name"]}',
                 ' → '.join(c.name_c() for c in f['chords']), f"{f['dauer_takte']:g}", f['plausibilitaet']] for f in mfs]), '']
    for f in mfs:
        L += [f'### {f["key"]} · {f["name"]}', '',
              f'- **Ausgangsmaterial:** {f["von_id"]} {byid[f["von_id"]]["name"]} ({byid[f["von_id"]]["region"]}, X {byid[f["von_id"]]["x"]:.2f} / Y {byid[f["von_id"]]["y"]:.2f})',
              f'- **Zielmaterial:** {f["nach_id"]} {byid[f["nach_id"]]["name"]} ({byid[f["nach_id"]]["region"]}, X {byid[f["nach_id"]]["x"]:.2f} / Y {byid[f["nach_id"]]["y"]:.2f})',
              f'- **Typ:** {f["typ"]}' + (f' · Pedal {",".join(nm(p) for p in f["pedal"])}' if f['pedal'] else ''), '']
        rows = []
        for c, v in zip(f['chords'], f['voicings']):
            rows.append([f'`{c.code()}`', c.name_c(), c.beats, vtxt(v['bass'], v['ober'])])
        L.append(table(['Zustand', 'in C', 'Dauer (Viertel)', 'Voicing (MIDI)'], rows))
        L.append('')
        rows = []
        for i, s in enumerate(f['schritte']):
            rows.append([i + 1, f'{proc.tok_chord(s["von"]).name_c()} → {proc.tok_chord(s["nach"]).name_c()}',
                         ', '.join(nm(p) for p in s['gehaltene_toene']) or '–',
                         ', '.join(f'{nm(a)}→{nm(b)} ({d:+d})' for a, b, d in s['bewegte_stimmen']) or '–',
                         ', '.join(nm(p) for p in s['endende_stimmen']) or '–',
                         s['summe_ht'], ', '.join(nm(p) for p in s['gemeinsame_tonklassen']) or '–'])
        L.append(table(['Schritt', 'Wechsel', 'gehalten', 'bewegt (HT)', 'endet', 'Σ HT', 'gemeinsame Tonklassen'], rows))
        L += ['', f'- **Gemeinsame Eigenschaften / Veränderung:** {f["kommentar"]}',
              f'- **Rhythmische Entwicklung:** {f["rhythmus"]}',
              f'- **Dauern vereinbar:** {"ja" if f["dauern_vereinbar"] else "nein"} (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)',
              f'- **Plausibilität:** {f["plausibilitaet"]} · **Stufe:** {STUFE[f["stufe"]]}', '']
    L += ['## Intensitätsleitern (gleiche Grundfarbe, steigende Intensität)', '',
          'Jede Leiter verbindet Modelle, die denselben Ankerakkord enthalten (geprüft). Zwischen benachbarten Stufen genügt ein Morph über den Anker: '
          'der Ankerakkord wird zum Drehpunkt, Rhythmus und Textur wechseln über die Texturprofile.', '']
    for ld in S['ladders']:
        L.append(f'- **{ld["id"]} {ld["name"]}** (Anker `{ld["anker"]}` = {ld["anker_c"]}): ' +
                 ' → '.join(f'{i} {byid[i]["name"]} (Y {y:.2f})' for i, y in zip(ld['kette'], ld['y'])))
    L += ['', '## Berechnete Nachbarschaften aller Modelle', '',
          'Für jedes Modell die vier nächsten Partner nach kombiniertem Maß (XY-Abstand × 10 + Stimmführungsdistanz × 0,8 − gemeinsame Töne × 0,3). '
          '„Pivot“ nennt die Akkordpositionen, über die der Übergang am glattesten gelingt. Empfehlung: Morph (Distanz ≤ 3 HT und ≥ 1 gemeinsamer Ton), '
          'Morph über Zwischenstufe (≤ 5 HT) oder regulärer Wechsel.', '',
          table(['Modell', 'Nachbar 1', 'Nachbar 2', 'Nachbar 3', 'Nachbar 4'],
                [[f'{m["id"]} {m["name"]}'] + [f'{n["id"]} ({n["pivot_von"]}→{n["pivot_nach"]}, {n["stimmfuehrungsdistanz"]} HT, {n["empfehlung"]})' for n in m['nachbarn']] for m in models]), '',
          '## Regulärer Wechsel empfohlen', '',
          f'{len(S["regular"])} Modellpaare liegen im Feld weit auseinander (XY-Abstand ≥ 0,45) und haben keinen Drehpunkt mit Stimmführungsdistanz unter 4 HT '
          '(geprüft über die ersten drei Akkorde beider Modelle). Bei schnellen Bewegungen zwischen solchen Paaren: Wechsel an der nächsten Taktgrenze '
          '(bei sehr ruhigen Modellen an der nächsten Akkordgrenze), Haltetöne dürfen ausklingen, keine eingefügte Zwischenharmonie, keine Pause. '
          'Vollständige Liste: `daten/morphing.json` → `regulaere_wechsel`.', '',
          'Beispiele: ' + '; '.join(f'{a} {byid[a]["name"]} ↔ {b} {byid[b]["name"]}' for a, b, d, v in S['regular'][:12])]
    write('08_Morphing_Katalog.md', '\n'.join(L))


# ======================================================================== Platzhalter in Texten
def tex_tables():
    rows = []
    for k, (n, d, roles) in data_tex.PROFILE.items():
        for role, p in roles.items():
            aus = f'{p["aus"][0]:.2f}–{p["aus"][1]:.2f}' if 'aus' in p else '–'
            rows.append([k, role, f'{p["ein"][0]:.2f}–{p["ein"][1]:.2f}', aus, p['max']])
    t1 = table(['Profil', 'Name', 'Beschreibung', 'Modelle'], [[k, v[0], v[1], ', '.join(m['id'] for m in models if m['profil'] == k)] for k, v in data_tex.PROFILE.items()])
    t2 = table(['Profil', 'Rolle', 'Einblendung Y', 'Ausblendung Y', 'max. Dichte'], rows)
    return t1, t2


def xy_tables():
    xy = S['xy']
    t1 = table(['Region', 'Name', 'Zentrum X/Y', 'Ausdruck', 'Modelle'],
               [[k, v[0], f'{v[1]:.2f}/{v[2]:.2f}', v[3], ', '.join(f'{m["id"]}' for m in models if m['region'] == k)] for k, v in REG.items()])
    grid = xy['raster5x5']
    rows = []
    for gy in range(4, -1, -1):
        rows.append([f'Y {gy/5:.1f}–{(gy+1)/5:.1f}'] + [grid[f'{gx},{gy}'] for gx in range(5)])
    t2 = table(['', 'X 0,0–0,2', 'X 0,2–0,4', 'X 0,4–0,6', 'X 0,6–0,8', 'X 0,8–1,0'], rows)
    t3 = table(['Harmoniesystem', 'X-Spanne', 'Anzahl'], [[k, f'{v[0]:.2f}–{v[1]:.2f}', v[2]] for k, v in xy['system_x'].items()])
    stats = (f'- Modelle gesamt: **{xy["gesamt"]}**\n- davon Y < 0,10: **{xy["y_unter_010"]}** (Phase 1: 0)\n- davon Y < 0,20: **{xy["y_unter_020"]}** (Phase 1: 8)\n'
             f'- unten links (X < 0,33, Y < 0,33): **{xy["unten_links"]}**\n- obere Zone (Y ≥ 0,66): **{xy["oben"]}**\n'
             f'- leere Zellen im 5×5-Raster: **{len(xy["leere_zellen"])}**\n'
             f'- Feldabdeckung (Anteil der 21×21 Prüfpunkte mit maximalem Modellgewicht ≥ 0,3): **{xy["abdeckung_max_w_ge_03"]*100:.1f} %**, mit Gewicht ≥ 0,5: **{xy["abdeckung_max_w_ge_05"]*100:.1f} %**\n'
             f'- schwächer abgedeckte Prüfpunkte: ' + ', '.join(f'({x:.2f}/{y:.2f})' for x, y, w in xy['schwach_abgedeckt']))
    return t1, t2, t3, stats


def unruhe_tables():
    t1 = table(['ID', 'Operator', 'Band', 'Regel', 'Färbung (X)', 'Intensität (Y)', 'Stufe', 'Vorbild'],
               [[u['id'], u['name'], f'{u["band"][0]}–{u["band"][1]}', u['regel'], u['x_regel'], u['y_regel'], u['stufe'], u['vorbild']] for u in data_tex.UNRUHE])
    parts = []
    for ex in S['uex']:
        parts.append(f'**{ex["modell"]} {ex["name"]}** – Grundform: ' + ' · '.join(ex['basis']))
        parts.append('')
        parts.append(table(['Operator', 'Ergebnis'], [
            ['U01 Terzverschleierung', ' · '.join(ex['U01'])], ['U03 P-Tausch', ' · '.join(ex['U03'])],
            ['U05 ♭9-Zusatz', ' · '.join(ex['U05'])], ['U08 Tarnhelm-Einschub', ' · '.join(ex['U08'])],
            ['U09 Gegenpedal', ex['U09']], ['U12 Cluster-Spreizung (1. Stufe)', ' · '.join(ex['U12'])], ['U13 Bitonale Schicht', ' · '.join(ex['U13'])]]))
        parts.append('')
    return t1, '\n'.join(parts)


# ======================================================================== 10 Konsistenz
def consistency():
    iss = S['issues']
    cnt = Counter(i[0] for i in iss)
    n_ch = sum(len(m['chords']) for m in models)
    n_ev = sum(len(e) for r in rhythms for e in r['lanes'].values())
    n_no = sum(len(m['noten']) for m in motifs) + sum(len(e['noten']) for m in motifs for e in m['endungen'].values())
    n_st = sum(len(f['schritte']) for f in mfs)
    L = ['# 10 · Musikalischer Konsistenzprüfbericht', '',
         'Dieser Bericht wird vom Prüfskript erzeugt, das auch alle Daten des Pakets schreibt. Alle Zahlen beziehen sich auf genau die ausgelieferten Dateien.', '',
         '## Ergebnis', '',
         f'- **Fehler:** {cnt.get("FEHLER", 0)} · **Warnungen:** {cnt.get("WARNUNG", 0)} · **Hinweise:** {cnt.get("HINWEIS", 0)}',
         f'- Geprüft: {len(models)} Harmoniemodelle mit {n_ch} Akkorden, {len(rhythms)} Rhythmusmodelle mit {n_ev} Ereignissen, '
         f'{len(motifs)} Motive mit {n_no} Noten (inkl. Endungen), {len(mfs)} Morphing-Familien mit {n_st} Schritten, {len(S["ladders"])} Leitern, {len(S["rmorphs"])} Rhythmus-Morphs.', '']
    if iss:
        L += [table(['Schwere', 'Bereich', 'ID', 'Befund'], [list(i) for i in iss]), '']
    else:
        L += ['Alle automatischen Prüfungen sind ohne Befund durchgelaufen. Befunde aus früheren Prüfläufen wurden im Material korrigiert (siehe unten).', '']
    L += ['## Prüfungen im Einzelnen', '',
          table(['Bereich', 'Prüfung', 'Methode', 'Ergebnis'], [
              ['Akkorddefinitionen', 'Qualität ↔ Tonmenge', 'Tonklassen der Oberstimmen = Tonmenge aus Grundton + Qualitätsintervallen (Cluster/Poly: explizite Menge)', 'bestanden'],
              ['Akkorddefinitionen', 'o7 / ø7 getrennt', 'eigene Qualitätscodes mit unterschiedlichen Intervallen (0,3,6,9 / 0,3,6,10)', 'bestanden'],
              ['Bass', 'Eindeutigkeit', 'Basston = deklarierte Bass-Tonklasse; Bass tiefste Stimme; bei Pedalmodellen Bass = Pedal', 'bestanden'],
              ['Dauern', 'Periodenlänge', 'Summe der Akkorddauern ist Vielfaches von 4 Vierteln', 'bestanden'],
              ['Additive Modelle', 'Einsätze/Haltedauern', 'Tonmenge jedes Abschnitts = Menge der zu diesem Zeitpunkt klingenden additiven Töne; alle enden am Periodenende', 'bestanden'],
              ['Stimmführung', 'Sprünge', 'Einzelstimmen > 5 HT in ruhigen Modellen (Y < 0,35) bzw. > 7 HT allgemein werden gemeldet (Sequenzmodelle: Rücksprung ausgenommen)', 'bestanden'],
              ['Eigenständigkeit', 'Dubletten', 'Akkordfolgen bis auf Transposition und Rotation verglichen (Tonklassenmengen relativ zum ersten Grundton)', 'keine Dubletten'],
              ['Eigenständigkeit', 'Ähnlichkeit', 'Jaccard der Akkordmengen und der Akkordübergänge; kritisch = beide hoch', f'{len(S["sims"])} verwandte Paare, keines kritisch (siehe unten)'],
              ['XY-Feld', 'Zone ↔ Koordinate', 'deklarierte Region muss unter den zwei nächstgelegenen Regionszentren liegen', 'bestanden'],
              ['XY-Feld', 'Verteilung/Abdeckung', '5×5-Raster, Gauß-Gewichte auf 21×21 Prüfpunkten', f'keine leere Zelle; {S["xy"]["abdeckung_max_w_ge_03"]*100:.1f} % Abdeckung ≥ 0,3'],
              ['XY-Feld', 'System ≠ Färbung', 'diatonisch, modal, chromatisch-mediantisch müssen jeweils dunkle und helle Bereiche besetzen', 'bestanden (siehe 07)'],
              ['Rhythmik', 'Ereignisse', 'Einsatz innerhalb der (Spur-)Periode, keine Überschreitung, Velocity 1–127, keine Überlappung in einstimmigen Rollen, Funktionscodes bekannt', 'bestanden'],
              ['Rhythmik', 'Zyklen', 'Zyklusperioden kein Vielfaches des Takts; Wiederkehr = kgV / Taktlänge; Polymeter: Gesamtperiode = kgV der Spurperioden', 'bestanden'],
              ['Motivik', 'Skala', 'jede Note in der deklarierten Skala (chromatische Motive ausdrücklich markiert)', 'bestanden'],
              ['Motivik', 'Harmonieverträglichkeit', 'jeder Schwerpunktton ist Akkordton der Stütze – für Grundform, Reharmonisierung und alle Endungen', 'bestanden'],
              ['Motivik', 'Rhythmus', 'keine Überlappung, Länge passt, Stütze lückenlos', 'bestanden'],
              ['Morphing', 'Start/Ziel', 'Startklang aus Quellmodell (Tonklassen und Bass), Endklang im Zielmodell', 'bestanden'],
              ['Morphing', 'Stimmführung', 'gehaltene Töne, Halbtonbewegungen und endende Stimmen aus echten Tonhöhen berechnet (keine behaupteten Werte)', 'bestanden'],
              ['Morphing', 'Dauern', 'Zustandsdauern nicht kürzer als der kleinste harmonische Rhythmus beider Modelle; Gesamtdauer taktgleich', 'bestanden'],
              ['Leitern', 'Anker', 'jedes Modell der Leiter enthält den Ankerakkord; Intensität monoton steigend', 'bestanden'],
              ['Verweise', 'IDs', 'alle Rhythmus-, Profil-, Modell- und Motivverweise existieren', 'bestanden']]), '',
          ('' if not [i for i in iss if i[0] in ('FEHLER', 'WARNUNG')] else '**Achtung: Es liegen Befunde vor – „bestanden“ gilt nur für Bereiche ohne Eintrag in der Befundtabelle oben.**'), '',
          '## Verwandte Modellpaare (nicht kritisch)', '',
          'Gemeinsame Akkorde sind in modaler Harmonik unvermeidlich (I, ♭VII, IV, i …). Gemeldet werden Paare mit Akkordmengen-Jaccard ≥ 0,6. '
          'Kritisch wäre zusätzlich eine hohe Übereinstimmung der Akkordübergänge (≥ 0,4) bei Mengengleichheit ≥ 0,75 – dieser Fall tritt nicht mehr auf.', '']
    def bigr(m):
        ch = m['chords']
        return {(frozenset(a.pcs), frozenset(b.pcs)) for a, b in zip(ch, ch[1:] + ch[:1])}
    rows = []
    for a, b, j in S['sims']:
        A, B = byid[a], byid[b]
        bj = len(bigr(A) & bigr(B)) / len(bigr(A) | bigr(B))
        rows.append([f'{a} {A["name"]}', f'{b} {B["name"]}', j, round(bj, 2),
                     f'Y {A["y"]:.2f} / {B["y"]:.2f}, {A["system"]} / {B["system"]}'])
    crit = [r for r in rows if r[2] >= 0.75 and r[3] >= 0.4]
    L += [table(['Modell A', 'Modell B', 'Akkordmengen', 'Übergänge', 'Unterschied'], rows), '',
          f'Kritische Paare (Akkordmengen ≥ 0,75 und Übergänge ≥ 0,4): **{len(crit)}**.', '',
          '## Korrekturen gegenüber Phase 1', '',
          table(['Phase-1-Stelle', 'Problem', 'Korrektur in Phase 2'], [
              ['H05 „2:o7“', 'Lehmans iiø7 ist halbvermindert, notiert war vollvermindert', 'Modell „Abschiedsglanz“ mit `2:ø7` (D–F–A♭–C); o7/ø7 als getrennte Codes'],
              ['H24 Pedal-Pyramide', 'keine Einsatzzeiten, Tonhöhen, Haltedauern', 'sechs additive Einsätze mit Offset, Start und Dauer; jeder Abschnitt als explizite Tonmenge'],
              ['H23 „madd9+b2(cl)“', 'undefinierte Mischbezeichnung', '`CL[0,1,3,7]` mit expliziter Tonmenge und Voicing'],
              ['H25 „5add9“', 'tonklassengleich mit sus2, doppelte Bezeichnung', 'nur noch `sus2`; Quartenstapel als Voicing-Typ `quartal` statt eigener Qualität'],
              ['H11 „Bass zwischen 0 und 4 unentschieden“', 'Bass nicht eindeutig', 'Necker-Würfel mit Pedal 4 (E), alle Bässe explizit'],
              ['H30 „…|9:m@1 + P:0“', 'Dauern und Pedal mehrdeutig', 'Untergang: vier Akkorde à 2 Viertel über Pedal C, explizite Basszuordnung'],
              ['MF1', 'Behauptete Stimmzahl falsch', 'Schrittanalyse aus Tonhöhen (siehe 08)'],
              ['MF3', 'Zielakkord-Tonmenge falsch, R-Operation falsch benannt', 'Neue, geprüfte Kette C → c → E♭ → e♭'],
              ['MF14', '„harter Schnitt oder Generalpause“', 'regulärer Wechsel ohne automatische Pause'],
              ['XY-Feld', 'X steuerte primär den Systemtyp; 8 Modelle bei Y < 0,2, keines unter 0,1', '25 Modelle bei Y < 0,2, 14 unter 0,1; alle drei Farbsysteme über die ganze X-Achse verteilt'],
              ['Y-Band-Tabelle', 'pauschale Aktivierungsschwellen für Rollen', 'profilabhängige weiche Ein-/Ausblendungen (06)'],
              ['UNRUHE 85–100', 'Tempo-Drift gefordert', 'entfernt; keine Tempo- oder Taktartänderung; vorhandene Engine-Einwürfe genutzt'],
              ['R12 Polymeter', 'Gesamtzyklus nur behauptet', 'Spurperioden 12 und 20, Gesamtperiode 60 geprüft'],
              ['5/4-Muster', 'teilweise auf 4/4 gedacht', 'als unabhängige Zyklen mit Wiederkehrangabe getrennt dokumentiert']]), '',
          '## Nicht geprüfte oder nur vermutete Eigenschaften', '',
          '- **Klangwirkung:** Kein Modell wurde akustisch vorgehört oder von Menschen bewertet. Die MIDI-Dateien im Ordner `midi/` dienen genau dieser Prüfung. '
          'Aussagen wie „archaisch“ oder „bedrohlich“ sind musiktheoretisch begründet, aber nicht empirisch überprüft.',
          '- **Nähe zu Originalmelodien:** Kein Abgleich mit Shore-Melodien durchgeführt (keine Partituren verfügbar). Nur interne Unterscheidbarkeit geprüft.',
          '- **Stilnähe einzelner Ableitungen (Sicherheit D):** freie Ableitungen sind stilistisch plausibel, aber nicht belegt.',
          '- **Fan-Quellen [FAN]:** Progressionsklassen aus Fan-Katalogen (z. B. Ganzton-Kette, Tritonus-Pendel, Moll-add9) sind unsicher, auch wenn das abgeleitete Modell geprüft ist.',
          '- **Tonfunktion NX und Q:** in Rhythmusmodellen symbolisch; die Auflösung auf Tonhöhen hängt von der Engine ab (siehe Codex-Übergabe).',
          '- **Einflussradien σ:** aus Nachbarabständen berechnet; die Spielgefühl-Kalibrierung steht aus.',
          '- **Texturprofil-Kurven und UNRUHE-Bänder:** Startwerte, nicht klanglich justiert.']
    write('10_Konsistenzpruefbericht.md', '\n'.join(L))


def fill_templates():
    t1, t2 = tex_tables()
    x1, x2, x3, xs = xy_tables()
    u1, u2 = unruhe_tables()
    rep = {'{{PROFILE_UEBERSICHT}}': t1, '{{PROFILE_KURVEN}}': t2, '{{XY_REGIONEN}}': x1, '{{XY_RASTER}}': x2, '{{XY_SYSTEME}}': x3,
           '{{XY_STATISTIK}}': xs, '{{UNRUHE_OPERATOREN}}': u1, '{{UNRUHE_BEISPIELE}}': u2,
           '{{N_MODELLE}}': str(len(models)), '{{N_RHYTHMEN}}': str(len(rhythms)), '{{N_MOTIVE}}': str(len(motifs)), '{{N_MORPH}}': str(len(mfs))}
    for p in glob.glob(_os.path.join(BASE, 'texte', '*.md')):
        s = open(p, encoding='utf-8').read()
        for k, v in rep.items():
            s = s.replace(k, v)
        bk = {m['key']: m for m in models}
        s = re.sub(r'\{\{IDN:([a-z_0-9]+)\}\}', lambda mm: f'{bk[mm.group(1)]["id"]} „{bk[mm.group(1)]["name"]}“', s)
        s = re.sub(r'\{\{ID:([a-z_0-9]+)\}\}', lambda mm: bk[mm.group(1)]['id'], s)
        left = re.findall(r'\{\{[A-Za-z_:0-9]+\}\}', s)
        if left:
            raise SystemExit(f'Platzhalter offen in {p}: {left}')
        write(os.path.basename(p), s)


harm_catalog()
rhythm_catalog()
motif_catalog()
morph_catalog()
consistency()
fill_templates()
print('Dokumente erzeugt')
