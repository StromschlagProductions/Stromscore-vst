"""Erzeugt die deutsche Dokumentation aus den exportierten Daten (keine handgeschriebenen Zahlen).
Aufruf: python3 doku.py <paketordner> [<pruefprotokoll.txt> <mutationsprotokoll.txt>]"""
import csv, json, os, sys
from collections import Counter, defaultdict

P = sys.argv[1]
PRUEF = sys.argv[2] if len(sys.argv) > 2 else None
MUTP = sys.argv[3] if len(sys.argv) > 3 else None
D = lambda n: json.load(open(f'{P}/daten/{n}', encoding='utf-8'))
MOD, BS, STU, AUS, STI = D('piano_module.json'), D('blechsaetze.json'), D('studien.json'), D('quellen_auszug.json'), D('stilregeln.json')
ROWS = list(csv.DictReader(open(f'{P}/daten/studien_noten.csv', encoding='utf-8'), delimiter=';'))
NB = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭', 'A', 'B♭', 'B']


def tn(p):
    p = int(p)
    return f'{NB[p % 12]}{p // 12 - 1}'


def kz(x):
    return str(x).replace('.', ',')


def w(name, txt):
    open(f'{P}/{name}', 'w', encoding='utf-8').write(txt.strip() + '\n')


def refs(r):
    s = r['basis']
    if r['oktave']:
        s += f' {r["oktave"]:+d} Okt.'
    if r['diatonisch']:
        s += f' {r["diatonisch"]:+d} diat.'
    return s


studien_von = defaultdict(list)
for s in STU['studien']:
    studien_von[s['objekt']].append(s)

# ======================================================================= 00
w('00_LIESMICH.md', f"""
# STROMSCORE 5.0 – Orchestral Colours P1: Piano und Blechbläser

Musikalische Materialproduktion zu den Codex-Aufträgen A (Piano) und B (differenziertes Blech) aus
`docs/research/orchestral-colours/CLAUDE_FOLGEAUFTRAEGE.md`, Repository-Stand `{AUS['repository_commit'][:7]}`
(Branch develop/orchestral-colours-study). Zeitbasis **960 PPQ**, Sechzehntel = 240 Ticks, 4/4-Takt = 3840 Ticks.
Bestehende Quell-IDs bleiben unverändert; neue Objekte tragen das Präfix `OC-`.

**Hörprüfung: nicht durchgeführt.** Alle Aussagen sind aus den Daten abgeleitet und maschinell geprüft;
nichts wurde gerendert oder angehört.

## Inhalt

| Datei | Inhalt |
|---|---|
| 01_Quellenlage.md | gelesene Dokumente und Quelldaten, Zugänglichkeit, Prüfsummen, Abgrenzungen |
| 02_Piano_Module.md | {len(MOD['module'])} Piano-Module mit {sum(len(m['zellen']) for m in MOD['module'])} Zellen: Ereignistabellen, Handverträge, Übernahmen |
| 03_Blechsaetze.md | {len(BS['saetze'])} Blechsätze für HORNS / TRUMPETS / LOW BRASS: Stimmverteilung, Farbträger, Bindung, Atem |
| 04_Stilregeln.md | Nutzung in allen elf Profilen und CUSTOM |
| 05_Aufgabenuebernahmen_und_Uebergaenge.md | Ergänzen / Übernehmen / Schweigen, Übergänge, Tastenbesitz, Transport |
| 06_Konsistenzbericht.md | Ergebnis der unabhängigen Prüfung und des Mutationstests |
| 07_Codex_Uebergabe.md | Datenvertrag, Abbildung auf LayerPlan, offene Punkte, Integrationsreihenfolge |
| daten/ | JSON/CSV: Module, Sätze, Stilregeln, Studien, alle Studiennoten, Quellenauszug mit SHA256 |
| midi/piano, midi/blech | {len(STU['studien'])} Studien (Format 1, 960 PPQ) |
| werkzeuge/ | Generator, unabhängiger Prüfer, Mutationstest, Dokumentgenerator |

## Kanäle der Studien (Voreinstellung, frei konfigurierbar)

Bestehende Rollen 1–10 unverändert (Kontextspuren: LF 1, KF 2, LB 3, KB 4, HM 9). Neue Träger: **PIANO 11, HORNS 12, TRUMPETS 13, LOW BRASS 14**.
Feste P1-Artikulationen: Piano Konzertflügel; Horns Long; Trumpets Short Marcato; Low Brass Long. Keine Keyswitches, keine CC.

## Neu erzeugen und prüfen

```
python3 werkzeuge/bauen.py <ausgabe>            # benötigt das Repository (STROMSCORE_REPO)
python3 werkzeuge/doku.py <ausgabe>
python3 werkzeuge/pruefe_export.py <ausgabe> [<repository>]
python3 werkzeuge/mutationstest.py <ausgabe> [<repository>]
```
Der Prüfer importiert keinen Generatorcode und besitzt einen eigenen MIDI-Parser und eine eigene Tonauflösung.
""")

# ======================================================================= 01
dat = '\n'.join(f'| `{v["pfad"]}` | `{v["sha256"][:16]}…` |' for v in AUS['dateien'].values())
w('01_Quellenlage.md', f"""
# Quellenlage

## Gelesene Studie (vollständig)

`docs/research/orchestral-colours/`: README, AUFTRAG, ARCHITEKTUR, MATERIALBESTAND, INSTRUMENTE, ENTWICKLUNGSPLAN,
CLAUDE_FOLGEAUFTRAEGE, CODE_REFERENZEN, QUELLEN sowie MATERIAL_NACHWEISE.csv (1.303 Zeilen, Zeilen der verwendeten IDs einzeln ausgewertet),
UNTERSUCHTE_QUELLDATEIEN.json. Zusätzlich der Bericht der Qualitätsrevision (`docs/development/4.0/quality-revision/REPORT.md`).

## Zugänglichkeit

**Alle referenzierten Dateien waren zugänglich.** Geprüft wurden:

- alle relativen Links der Studienmarkdowns (0 fehlend);
- alle 294 Einträge aus UNTERSUCHTE_QUELLDATEIEN.json (0 fehlend, 0 SHA256-Abweichungen);
- alle 12 Datendateien aus MATERIAL_NACHWEISE.csv (0 fehlend).

Nicht zugänglich und auch nicht benötigt sind nur die externen Herstellerhandbücher (PDF), die die Studie selbst schon ausgewertet hat.
Es wurden **keine** fehlenden Quelldaten ergänzt oder erfunden.

## Verwendete Quelldateien (Prüfsummen im Quellenauszug)

| Datei | SHA256 |
|---|---|
{dat}

Der vollständige Auszug aller verwendeten Quellobjekte liegt in `daten/quellen_auszug.json`
({len(AUS['rhythmen'])} kanonische Rhythmusmodelle, {len(AUS['harmonien'])} Harmonien, {len(AUS['figuren'])} Laufzeitfiguren,
{len(AUS['motive'])} Motive/Leads, {len(AUS['forschungsraster'])} Forschungsraster). Der Prüfer vergleicht ihn mit dem Repository.

## Wichtige Abgrenzungen

- **Tonreferenz ≠ Tonabsicht.** Die kanonischen Rhythmuskataloge verwenden „V“ für *alle Oberstimmen*. In LayerPlan ist „V“ eine
  *Tonabsicht* (auflösender Verbindungston). In allen P1-Daten sind beide getrennt: `ref.basis` (B, Q, A1…A3, A*, V, V-, NX, K-…)
  und `absicht` (A/T/V/F/U). Oktav- und Diatonikverschiebungen sind getrennte Zahlenfelder – keine Mehrdeutigkeit wie bei „T+12“.
- **AM-ERRATA** bleibt verbindlich: T+12 kommt in P1 nicht vor; AM-R06 wird nicht als LH/RH-Modell verwendet.
- **XM-R18 Tuba-Tapsen** bleibt zurückgestellt: B-1 (Schritt 3) führt nicht schrittweise zum folgenden Q (Schritt 4), NX (Schritt 11)
  zielt auf einen künftigen Bass, obwohl Schritt 12 noch Q des laufenden Akkords ist. Ohne geklärte Zielauflösung keine Ausgabe,
  keine Grundtonvereinfachung.
- **JW-R10 Fanfaren-Auftakt** ist eine HM-Rhythmusvorlage ohne Tonhöhen; JW-M04 ist deaktiviert, JW-M41 hat zehn Noten.
  Keine dieser Quellen wird als Trompetenfanfare ausgegeben.
- **Kontextvoicings:** Katalogvorlagen ohne Quellvoicing (JW-H56, JW-H61, JB-H04, JB-H03) erhalten für Studien ein ausdrücklich als
  eigene Realisierung gekennzeichnetes Voicing (`voicing_herkunft` in jeder Studie).

## Berücksichtigte Befunde der Qualitätsrevision (600748d)

- Texturen nur aus den **empfohlenen Bündeln** der jeweiligen Harmonie kombinieren (z. B. AM-H03: R08 + R01, kein Bass) – die Studien
  verwenden für jedes Modul seine empfohlenen Harmonien und deren Kontextrollen.
- **Ganze kurze Zellen** wiederholen sich stabil bis zur Phrasenfälligkeit; kein neuer Materialwurf je Umlauf.
- **Reale Flächenhistorie / physische Gemeinsamtöne:** Töne über Harmoniegrenzen nur, wenn sie im Folgeakkord liegen (Befund XM-H46/E über D-maj7).
- **Keine neue Totzone**: Ruhe entsteht durch passende Texturen und ganze Figuren; keine Y-Schwellen.
- Lange Verläufe werden nicht abgeschnitten (AM-R22-Phase, JG-H-065 mit sechs Takten).
""")

# ======================================================================= 02
teile = ['# Piano-Module (Auftrag A)', '',
         'Ein polyphoner Ausgang PIANO. Jedes Modul ist **ein** musikalischer Gedanke mit gemeinsamer Periode für beide Hände; '
         'Notenenden sind je Hand unabhängig. Tonhöhen werden beim Einsatz aus dem gemeinsamen Harmonieplan aufgelöst '
         '(B = Bass, Q = nächste Quinte über dem Bass, A1…A3 = Oberstimmen von unten, A* = oberste, V = alle Oberstimmen, V- = alle außer der obersten). '
         'Herkunft: Q = Quelle unverändert, QP = Quelle auf neuen Träger projiziert, E = eigene Konstruktion.', '']
for m in MOD['module']:
    teile += [f'## {m["id"]} · {m["name"]}', '', f'**Kategorie:** {m["kategorie"]}  ', f'**Herkunft:** {m["herkunft"]}  ',
              f'**Zweck:** {m["zweck"]}  ', f'**XY:** X {kz(m["xy"]["x"][0])}–{kz(m["xy"]["x"][1])}, Y {kz(m["xy"]["y"][0])}–{kz(m["xy"]["y"][1])} · **UNRUHE:** {m["unruhe"]}  ',
              f'**Harmonische Voraussetzung:** {m["harmonische_voraussetzung"]}  ', f'**Empfohlene Harmonien:** {", ".join(m["empfohlene_harmonien"])}', '']
    for z in m['zellen']:
        per = f'{z["periode"]} Ticks' if z['periode'] else 'nicht zyklisch (Einzelereignis)'
        teile += [f'### Zelle {z["zelle"]} – Quelle {z["quelle"] or "keine (E)"}; Periode {per}',
                  f'Laufzeitprojektion heute: {", ".join(z["laufzeit_projektion"]) or "keine"}.  ', f'LH-Rolle: {z["lh_rolle"]}', '',
                  '| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |', '|---|---|---|---|---|---|---|---|---|---|']
        for h in ('LH', 'RH'):
            for i, e in enumerate(z['haende'].get(h, [])):
                q = e.get('quelle') or {}
                teile.append(f'| {h} | {i} | {e["at"]} | {e["dauer"]} | {e["vel"]} | {refs(e["ref"])} | {e["absicht"]} | {"" if e["ziel"] is None else e["ziel"]} | '
                             f'{e["herkunft"]} | {q.get("id", "")} {q.get("spur", "")}[{q.get("index", "")}] |' if q else
                             f'| {h} | {i} | {e["at"]} | {e["dauer"]} | {e["vel"]} | {refs(e["ref"])} | {e["absicht"]} | {"" if e["ziel"] is None else e["ziel"]} | {e["herkunft"]} | {e.get("quelle_ref") or ""} |')
        if z.get('lh_nur_bei_uebernahme'):
            teile.append('\nDie LH-Zeilen gelten nur in der Übernahmeform (Klavier trägt den Bass).')
        if 'unruhe_zwilling' in z:
            tw = z['unruhe_zwilling']
            teile.append(f'\n**UNRUHE-Zwilling** ({", ".join(tw["quelle"])}, ab {tw["unrest_low"]}): {tw["regel"]} '
                         f'RH-Einsätze: {", ".join(str(e["at"]) for e in tw["haende"]["RH"])}.')
        if 'bindungsform_morricone' in z:
            b = z['bindungsform_morricone']
            teile.append(f'\n**Bindungsform ({b["herkunft"]}):** {b["regel"]}')
        teile.append('')
    if 'platzierung' in m:
        teile += ['**Platzierung:** ' + ' '.join(f'{k}: {v}' for k, v in m['platzierung'].items()), '']
    u = m['uebernahme']
    teile += [f'**Übernahme:** ersetzt {", ".join(u["ersetzt"]) or "nichts"}; unabhängig bleiben {", ".join(u["unabhaengig"])}. '
              f'Farbe aus: {u["bei_deaktivierter_farbe"]}  ', f'**Polyphonie:** Höchstzahl gleichzeitiger Töne {m["polyphonie"]["max_gleichzeitig"]} – {m["polyphonie"]["hinweis"]}  ',
              f'**Pedal:** {m["pedal"]}  ', f'**Lage:** {m["lagen"]}', '',
              '**Studien:** ' + ', '.join(f'`{s["datei"]}` ({s["variante"]})' for s in studien_von[m['id']]), '']
w('02_Piano_Module.md', '\n'.join(teile))

# ======================================================================= 03
teile = ['# Blechsätze (Auftrag B)', '',
         'Drei getrennte Gruppen HORNS, TRUMPETS, LOW BRASS auf einer gemeinsamen Harmoniezeitachse. '
         f'P1-Artikulation: {"; ".join(f"{k}: {v}" for k, v in BS["artikulation_p1"].items())}. '
         'Funktionsrollen je Akkord: R Grundton, T Terz, Q Quinte, S Septime, N None, SUS Sus-Ton, SX Sexte, X sonstige autorisierte Farbe. '
         'Jede Sektion erhält einen **Funktionsplan** (Rollenalternativen je Stimme, Verdopplung nur als Rückfall); die Lage folgt der kleinsten '
         'Bewegung je Stimme ohne Stimmkreuzung im angegebenen Register. Keine Sektion spielt denselben vollständigen Akkord wie eine andere gleichzeitig.', '']
ex = defaultdict(list)
for r in ROWS:
    if r['spur'] in ('HORNS', 'TRUMPETS', 'LOW BRASS'):
        ex[r['studie']].append(r)
for b in BS['saetze']:
    teile += [f'## {b["id"]} · {b["name"]}', '', f'**Quellrhythmus:** {b["quelle_rhythmus"]} · **Periode:** {b["periode"]} Ticks · '
              f'**Trägersektion des vollständigen Quellrhythmus:** {b["traeger"] or "– (Akkorddauern der Quelle)"}  ',
              f'**XY:** X {kz(b["xy"]["x"][0])}–{kz(b["xy"]["x"][1])}, Y {kz(b["xy"]["y"][0])}–{kz(b["xy"]["y"][1])} · **UNRUHE:** {b["unruhe"]}  ',
              f'**Harmonische Voraussetzung:** {b["harmonische_voraussetzung"]}  ', f'**Empfohlene Harmonien:** {", ".join(b["empfohlene_harmonien"])}', '']
    for fn, fo in b['formen'].items():
        teile += [f'### Form „{fn}“', fo['beschreibung'], '', '| Sektion | Stimmen | Funktionsplan / Quellstimmen | Register | Angriffe (Einsatz/Dauer/Vel) |', '|---|---|---|---|---|']
        for sek in ('HORNS', 'TRUMPETS', 'LOW BRASS'):
            s = fo.get(sek)
            if not s:
                teile.append(f'| {sek} | – | schweigt: {b["schweigen"].get(sek, "")} | | |')
                continue
            plan = ' · '.join('/'.join(x) for x in s.get('plan', [])) or ' '.join(refs(r) for r in s.get('linie', s.get('bass_linie', []))) \
                or ', '.join(s.get('quellstimmen', [])) or str(s.get('halte_plan', ''))
            if s.get('bass'):
                plan = 'Bass + ' + plan
            if s.get('posaune'):
                plan += ' · Posaune: ' + '/'.join(s['posaune']['plan'][0])
            ag = ', '.join(f'{a["at"]}/{a["dauer"]}/{a["vel"]}' for a in s.get('angriffe', [])) or ('Akkorddauern der Quelle' if 'quellstimmen' in s else 'Halteplan')
            reg = s.get('register', '')
            teile.append(f'| {sek} | {s["stimmen"]} | {plan} | {reg[0]}–{reg[1]} |' if reg else f'| {sek} | {s["stimmen"]} | {plan} | Quelllage |')
            teile[-1] += f' {ag} |'
        teile.append('')
    for k in ('farbtraeger', 'bindung', 'atem', 'haltewert', 'platzierung', 'stich', 'velocity', 'register_hinweis'):
        if k in b:
            teile.append(f'**{ {"farbtraeger": "Farbträger", "bindung": "Bindung", "atem": "Atem", "haltewert": "Haltewert", "platzierung": "Platzierung", "stich": "Stich", "velocity": "Velocity", "register_hinweis": "Register"}[k]}:** {b[k]}  ')
    teile.append(f'**Grand Brass:** {b["grand_brass"]}  ')
    for fn, u in b['uebernahme'].items():
        teile.append(f'**Übernahme ({fn}):** ersetzt {", ".join(u["ersetzt"]) or "nichts"}; unabhängig: {", ".join(u["unabhaengig"])}  ')
    st = studien_von[b['id']]
    if st:
        s0 = st[0]
        rs = sorted(ex[s0['id']], key=lambda r: (int(r['start']), r['spur'], int(r['pitch'])))
        erste = sorted({int(r['start']) for r in rs})[:3]
        teile += ['', f'Realisierte Stimmverteilung (klingende Töne an den ersten Angriffen, Ausschnitt `{s0["id"]}`):', '', '| Tick | Akkord | HORNS | TRUMPETS | LOW BRASS |', '|---|---|---|---|---|']
        for t in erste:
            z = [r for r in rs if int(r['start']) <= t < int(r['start']) + int(r['dauer'])]
            ak = next(r['akkord'] for r in rs if int(r['start']) == t)
            cell = lambda sp: ' '.join(f'{r["ton"]} ({r["rolle"]}{", gehalten" if int(r["start"]) < t else ""})' for r in sorted(z, key=lambda r: int(r['pitch'])) if r['spur'] == sp) or '–'
            teile.append(f'| {t} | {ak} | {cell("HORNS")} | {cell("TRUMPETS")} | {cell("LOW BRASS")} |')
    teile += ['', '**Studien:** ' + ', '.join(f'`{s["datei"]}` ({s["variante"]})' for s in st), '']
w('03_Blechsaetze.md', '\n'.join(teile))

# ======================================================================= 04
teile = ['# Stilregeln für alle elf Profile', '',
         'Die Regeln sind profilbezogen und nicht austauschbar. „Nicht“ nennt bewusste Auslassungen. Eine Farbe ist nie Pflicht; '
         'bei deaktivierter Palette bleibt die Ausgabe identisch zu 600748d.', '']
for p in sorted(STI['profile'], key=lambda p: p['id']):
    teile += [f'## {p["name"]} (ID {p["id"]}){" – vertieft" if p["vertiefung"] else ""}', '']
    for e in p['piano']:
        teile.append(f'- Piano {e["modul"]}{" " + e["zelle"] if e.get("zelle") else ""}: {e["regel"]}')
    for e in p['blech']:
        teile.append(f'- Blech {e["satz"]} ({e["form"]}): {e["regel"]}')
    if not p['piano'] and not p['blech']:
        teile.append('- keine P1-Farbe')
    teile += [f'- **Nicht:** {p["nicht"]}', f'- **Niedrige Intensität:** {p["niedrige_intensitaet"]}', f'- **Grund:** {p["grund"]}', '']
teile += [f'## {STI["custom"]["name"]} (ID {STI["custom"]["id"]})', '', STI['custom']['regel']]
w('04_Stilregeln.md', '\n'.join(teile))

# ======================================================================= 05
U = MOD['uebergang_standard']
w('05_Aufgabenuebernahmen_und_Uebergaenge.md', f"""
# Aufgabenübernahmen und Übergänge

## Ein Gedanke, drei Möglichkeiten

Für jeden bestehenden harmonischen Gedanken fällt **eine** begrenzte Arrangemententscheidung: Ergänzen, zeitweilig Übernehmen oder Schweigen.
Es gibt keinen zweiten Materialwurf je Farbe, keine zweite Harmonieauswahl und keinen eigenen Zeitgeber. Neue Farben sind standardmäßig aus;
bei ausgeschalteter Palette ist die MIDI-/CC-Ausgabe identisch mit 600748d.

| Objekt | ersetzt für diesen Gedanken | bleibt unabhängig |
|---|---|---|
""" + '\n'.join(f'| {m["id"]} {m["name"]} | {", ".join(m["uebernahme"]["ersetzt"]) or "–"} | {", ".join(m["uebernahme"]["unabhaengig"])} |' for m in MOD['module']) + '\n' +
  '\n'.join(f'| {b["id"]} {b["name"]} ({fn}) | {", ".join(u["ersetzt"]) or "–"} | {", ".join(u["unabhaengig"])} |' for b in BS['saetze'] for fn, u in b['uebernahme'].items()) + f"""

Manuell gewählte Spielweisen, Solo und Mute behalten Vorrang: eine automatische Übernahme ersetzt kein ausdrücklich gewähltes Bass-/Pad-/AR-Verhalten.
Ist z. B. LB manuell erzwungen, spielt P02 nur die RH und P04 keine LH.

## Übergänge (für alle Module, einzelne Abweichungen in 02)

""" + '\n'.join(f'- **{k}:** {v}' for k, v in U.items()) + """

## Klavier: gemeinsamer Ausgang

- **Tastenbesitz:** Gleiche Taste in beiden Händen zur selben Zeit = ein Anschlag (Unisono, längere Dauer gilt). Ein späterer Anschlag auf eine noch
  gehaltene Taste ist ein Neuanschlag: die ältere Note endet am selben Tick (Note-off vor Note-on), der neue Anschlag übernimmt die restliche Haltedauer.
  So geht kein Basston verloren und es entstehen keine überlappenden gleichen Tasten.
- **Griffweite:** Liegt der RH-Griff über einer Dezime (16 Halbtöne), wandert der tiefste neu angeschlagene RH-Ton in die LH, wenn deren Griff dadurch
  ≤ 16 bleibt. Tonhöhen und Zeiten ändern sich nicht. Verbleibende Fälle stehen als Hinweis im Konsistenzbericht.
- **LH und Bass:** Übernimmt die LH den Bass (P02, P03, P04-Übernahmeform), ruhen LB/KB für diesen Gedanken. Sonst hat das Modul keine LH oder die LH
  ergänzt nur (P07, P08).
- **RH und Hauptmelodie:** keine zweite Dauermelodie; P06 nur im Antwortfenster, P08 nur am Gedankenbeginn.
- **Pedal:** ausschließlich über Notendauern; CC64 ist nicht erforderlich.

## Blech

- **Harmoniegrenzen:** Ein Ton klingt über einen Akkordwechsel nur weiter, wenn er im Folgeakkord liegt (physischer Gemeinsamton); sonst endet er an der Grenze.
- **Bindung:** nur wo der Satz es vorsieht (B01, B03-Hörner, B08-Periodenwechsel).
- **Atem:** jede Bläserstimme atmet spätestens nach vier Takten (Lücke ≥ 240 Ticks); B06 atmet versetzt, damit die untere Komponente nie ganz verschwindet.
- **Feste Artikulation P1:** Trompeten spielen nur kurze Werte (≤ 480 Ticks). Haltewerte übernehmen die Hörner (B03, B07).
- **Grand-Brass-ähnliche Träger** sind Trägereigenschaft, keine neue Rolle: bei eingebauter Tuba-Unteroktave entfällt Low Brass für dieselbe Funktion.

## Transport und Bedienung (zu erhaltende Verträge)

STOP/PLAY setzt den geplanten Gedanken fort; Seek/Loop rekonstruiert Zelle und Phase aus dem Szenenursprung (AM-R22: Periode 2400 läuft weiter).
HARMONIE HALTEN hält die Harmonie, Module dürfen weiterspielen, ohne neue Töne einzuführen. DICHTE entscheidet über ganze Module/Sätze, nie über Einzelnoten
einer Fanfare. MERKEN/ALTERNATIVE/ZURÜCK erfassen Modul-/Zell-/Formwahl als musikalische Identität; reine Kanal-/Patchänderung ist keine neue Komposition.
""")

# ======================================================================= 06
pr = open(PRUEF, encoding='utf-8').read() if PRUEF and os.path.exists(PRUEF) else '(Prüfung noch nicht gelaufen)'
mu = open(MUTP, encoding='utf-8').read() if MUTP and os.path.exists(MUTP) else '(Mutationstest noch nicht gelaufen)'
kanz = Counter(r['spur'] for r in ROWS)
absz = Counter(r['absicht'] for r in ROWS if r['spur'] in ('PIANO', 'HORNS', 'TRUMPETS', 'LOW BRASS'))
befz = [z for z in pr.splitlines() if z.startswith('Befunde:')]
hinz = [z for z in pr.splitlines() if z.startswith('HINWEIS')]
mutz = [z for z in mu.splitlines() if z.startswith('Mutationen erkannt')]
w('06_Konsistenzbericht.md', f"""
# Konsistenzbericht

**Ergebnis:** {befz[-1] if befz else 'offen'} · {mutz[-1] if mutz else 'Mutationstest offen'} · Hörprüfung: **nicht durchgeführt**.

| Größe | Wert |
|---|---|
| Piano-Module | {len(MOD['module'])} |
| Piano-Zellen | {sum(len(m['zellen']) for m in MOD['module'])} |
| Blechsätze | {len(BS['saetze'])} |
| Studien | {len(STU['studien'])} |
| Noten | {len(ROWS)} |
| davon PIANO / HORNS / TRUMPETS / LOW BRASS | {kanz['PIANO']} / {kanz['HORNS']} / {kanz['TRUMPETS']} / {kanz['LOW BRASS']} |
| Tonabsichten der Farbspuren | {', '.join(f'{k}: {v}' for k, v in sorted(absz.items()))} |

## Was der unabhängige Prüfer kontrolliert

Struktur (IDs, Ordner ↔ Verzeichnis, PPQ), Quellen (SHA256 und Inhalt gegen das Repository), Quelltreue jeder Piano-Zelle gegen kanonische Rhythmen
und Laufzeitprojektionen einschließlich UNRUHE-Zwillingen, Blech-Angriffe gegen Quellrhythmen bzw. Forschungsraster, vollständiger Quellrhythmus in der
Trägersektion, ≤ 64 Anschläge, MIDI ↔ CSV Note für Note mit eigenem Parser, Notenbilanz, überlappende gleiche Tasten, Kanäle, unabhängige Tonauflösung
jeder Klaviernote, Vollständigkeit zyklischer Zellen, Perioden (5/8 ohne Rücksetzung), Tonabsichten A/V mit Zielauflösung, Harmoniegrenzen,
Polyphonie und Griffweite, Übernahmen (ersetzte Rollen schweigen, unabhängige klingen), Funktionspläne des Blechs (unabhängig nachgerechnet),
Stimmkreuzung, Atem, Trompetendauern, keine gleichzeitige vollständige Akkordverdopplung in zwei Trägern, charakteristische Töne im Gesamtsatz,
Polychord-Komponenten, Antwort-/Ruffenster gegen HM, Transposition, A/B-Paare, Stilregeln und die Zahlen dieses Berichts.

## Prüfprotokoll

```
{pr.strip()}
```

{('Die Hinweise betreffen Griffweiten über einer Dezime in AM-H06 (G7sus4/G7♭9 mit tiefem Bass), die sich nicht auf die LH verlagern lassen. '
  'Ein virtuelles Klavier spielt sie; für eine streng greifbare Fassung wäre ein gebrochener Anschlag nötig (P2-Prüfpunkt, keine stille Änderung).') if hinz else ''}

## Mutationstest

Jede Mutation verändert eine Kopie des Pakets. Sie gilt nur als erkannt, wenn der Prüfer mit Exitcode 1 endet, „Befunde: n > 0“ meldet
**und** der Befund aus der dafür vorgesehenen Prüfkategorie stammt.

```
{mu.strip()}
```

## Nicht geprüft

Klangbalance, tatsächliche Patchumfänge (z. B. Trompeten in MIDI 78–85 bei B06), Lautstärkeverhältnisse und die musikalische Qualität im Spiel –
das bleibt der Hörabnahme in Studio One vorbehalten.
""")

# ======================================================================= 07
w('07_Codex_Uebergabe.md', f"""
# Übergabe an Codex

## Datenvertrag

- `daten/piano_module.json`: Module → Zellen → `haende.RH/LH` → Ereignisse `{{at, dauer, vel, ref{{basis, oktave, diatonisch}}, absicht, ziel, herkunft, quelle}}`.
  `periode` in Ticks (960 PPQ), `zyklisch`, optional `unruhe_zwilling`, `lh_nur_bei_uebernahme`, `bindungsform_morricone`.
- `daten/blechsaetze.json`: Sätze → Formen → Sektionen mit `stimmen`, `plan` (Rollenalternativen je Stimme), `register`, `zentrum`, `gebunden`,
  `angriffe` (mit `quelle` und `quell_dauer`), Sonderfelder `linie`, `bass_linie`, `posaune`, `halte_plan`, `quellstimmen`, `staffel`, `auswahl`.
- `daten/piano_ereignisse.csv`, `daten/blech_angriffe.csv`: symbolische Tabellen derselben Daten.
- `daten/studien.json` + `daten/studien_noten.csv` + `midi/`: Referenzrealisierungen (zweite Darstellung desselben Satzes, kein zusätzliches Material),
  jede mit vollständiger Harmoniezeitachse.

## Abbildung auf bestehende Verträge (LayerPlan.h, 600748d)

| P1 | LayerPlan |
|---|---|
| `ref.basis` B / Q / A1…A3, A* / V / V- | `PitchReference::bass` / `nearestBassFifth` / `voicingTone` (Index 0,1,2,−1) / `chord` / `chordWithoutTop` |
| `ref.oktave` | Tonhöhenversatz in Halbtönen ×12 (z. B. B+12 = `bass`, pitch 12 – wie Figur 111144) |
| `ref.diatonisch` | **neu**: Schritt im Modelltonvorrat (A*+1 aus der AM-Konvention); bisher kein PitchReference – für OC-P06 nötig |
| `absicht` A/V + `ziel` | `ToneIntent{{function, targetEvent}}`; V-Ziele liegen innerhalb `duration + quarter` wie in `valid()` |
| Hände | **neu**: zwei Teilspuren eines FigurePart mit gemeinsamer Periode; Note-offs je Hand unabhängig |
| Blech-Funktionsplan | **neu**: Rollenauswahl aus dem gemeinsamen Voicing + Stimmführung je Sektion; keine zweite Harmonieauswahl |
| NX | Bass-Schritt im Modelltonvorrat zum Bass am Ende der Note; A, wenn Akkordton, sonst V mit Ziel |

Bestehende Laufzeit-IDs bleiben die Quelle: 121084, 121094/121093 (+ Zwillinge 121594/121593), 121101/121102, 121114 (+121614), 121224, 111144,
101261 (HS-R26-Projektion), 80180 (HE-R18). Die PIANO-/BRASS-Verbraucher lesen dieselben Daten; AR/KB/KF/LB schweigen nur für den übernommenen Gedanken.

## Empfohlene Integrationsreihenfolge

1. Layout 9 → 13 Ausgänge, Farben standardmäßig aus, Nachweis identischer Ausgabe bei AUS (alle elf Profile, CUSTOM).
2. PIANO-Verbraucher mit Handvertrag: zuerst P01, P02a/P02b, P03 (reine Quellprojektionen), dann P04 (LH-Übernahmeform), P05 (eigene Periode), P07.
3. Tastenbesitz und Griffweitenregel aus 05 als feste Ausführungsregel im Performer.
4. Blech: B08 (exakter Quellsatz), B05, B01, B07, dann B03/B04 (kurze Trompeten), B02 (Hornruf statt zurückgestellter ST-Spur), B06 (zwei Komponenten).
5. P06 und P08 zuletzt: sie brauchen HM-Antwortfenster bzw. Gedankenbeginn als Ereignis.
6. Prüfer und Mutationstest als Regressionswerkzeuge übernehmen; die Studien sind Referenzrealisierungen für Vergleiche mit dem Prozessor-MIDI.

## Offen / zurückgestellt

- XM-R18 (Zielauflösung), JW-R10 (keine Tonhöhen), Trompeten als Haltestimme/Ruf (benötigt Long/Legato → P2), HE-R09 auf Low Brass (kein Satzauftrag),
  JG-Q-003 Reihenklavier, Pop-Bläserantworten, Morricone-Blech.
- Griffweite über einer Dezime in AM-H06 (siehe 06).
- Registerprüfung am Patch: B06 obere Komponente MIDI 78–85.
- CC64, Keyswitches, Swell/SFZ, Tremolo, Glissando: nicht Teil von P1.
""")
print('Dokumentation geschrieben')
