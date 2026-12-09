"""Gemeinsamer Satzkern: Harmoniezeitachse, Tonreferenzen, Funktionsrollen und Blech-Stimmführung.

Alle Tonhöhen werden aus genau EINER harmonischen Zeitachse aufgelöst (keine zweite Harmonieauswahl).
"""
from itertools import permutations, product

Q, S16, BAR = 960, 240, 3840


class Harmonie:
    def __init__(self, h, transposition=0, wiederholungen=1):
        self.quelle = h
        self.id = h['id']
        self.trans = transposition
        self.periode = sum(a['dauer'] for a in h['akkorde'])
        self.akkorde = []
        for w in range(wiederholungen):
            for a in h['akkorde']:
                b = dict(a)
                b['start'] = a['start'] + w * self.periode
                b['tonklassen'] = sorted((p + transposition) % 12 for p in a['tonklassen'])
                b['grundton'] = (a['grundton'] + transposition) % 12
                b['bass'] = a['bass'] + transposition
                b['ober'] = [p + transposition for p in a['ober']]
                b['gehalten_aus_vorgaenger'] = [p + transposition for p in a.get('gehalten_aus_vorgaenger', [])]
                b['wiederholung'] = w
                self.akkorde.append(b)
        self.ende = self.periode * wiederholungen
        self.tonvorrat = sorted((p + transposition) % 12 for p in h['tonvorrat'])
        self.komponenten = None
        if h.get('komponenten'):
            self.komponenten = {k: {'tonklassen': sorted((p + transposition) % 12 for p in v['tonklassen']),
                                    'toene': [p + transposition for p in v['toene']], 'symbol': v['symbol']}
                                for k, v in h['komponenten'].items()}

    def bei(self, t):
        for a in self.akkorde:
            if a['start'] <= t < a['start'] + a['dauer']:
                return a
        raise ValueError(f'kein Akkord bei {t}')

    def nach(self, a):
        i = self.akkorde.index(a)
        return self.akkorde[i + 1] if i + 1 < len(self.akkorde) else None

    @staticmethod
    def akkordtoene(a):
        return set(a['tonklassen']) | {a['bass'] % 12}


def diatonisch(p, schritte, tonvorrat):
    if schritte == 0:
        return p
    if p % 12 not in tonvorrat:
        raise ValueError('diatonischer Nachbar nur von Tönen des Modelltonvorrats')
    q = p
    richtung = 1 if schritte > 0 else -1
    for _ in range(abs(schritte)):
        q += richtung
        while q % 12 not in tonvorrat:
            q += richtung
    return q


def naechste_quinte(a):
    ziel = a['bass'] + 7
    if ziel % 12 in a['tonklassen']:
        return ziel
    kand = [p for p in range(ziel - 12, ziel + 13) if p % 12 in a['tonklassen']]
    return min(kand, key=lambda p: (abs(p - ziel), p))


def aufloesen(ref, a, harm, folgeakkord=None):
    """Tonreferenz -> Liste von MIDI-Tonhöhen. ref = {'basis','oktave','diatonisch'}"""
    b = ref['basis']
    if b == 'B':
        ps = [a['bass']]
    elif b == 'Q':
        ps = [naechste_quinte(a)]
    elif b == 'A*':
        ps = [a['ober'][-1]]
    elif b.startswith('A') and b[1:].isdigit():
        i = int(b[1:]) - 1
        if i >= len(a['ober']):
            raise ValueError(f'{b} fehlt im Voicing {a["symbol"]}')
        ps = [a['ober'][i]]
    elif b == 'V':
        ps = list(a['ober'])
    elif b == 'V-':
        ps = list(a['ober'][:-1])
    elif b == 'NX':
        f = folgeakkord
        if f is None:
            ps = [a['bass']]
        else:
            nb = f['bass']
            if nb == a['bass']:
                ps = [a['bass']]
            else:
                r = -1 if nb > a['bass'] else 1
                ps = [diatonisch(nb, r, harm.tonvorrat)]
    elif b in ('K-unten', 'K-oben'):
        ps = list(harm.komponenten[b[2:]]['toene'])
    elif b.startswith('K-oben-') or b.startswith('K-unten-'):
        k, i = b[2:].rsplit('-', 1)
        ps = [harm.komponenten[k]['toene'][int(i) - 1]]
    else:
        raise ValueError(f'unbekannte Tonreferenz {b}')
    ps = [p + 12 * ref.get('oktave', 0) for p in ps]
    d = ref.get('diatonisch', 0)
    if d:
        ps = [diatonisch(p, d, harm.tonvorrat) for p in ps]
    return ps


def ref_text(ref):
    s = ref['basis']
    if ref.get('oktave'):
        s += f" {'+' if ref['oktave'] > 0 else ''}{ref['oktave']} Okt."
    if ref.get('diatonisch'):
        s += f" {'+' if ref['diatonisch'] > 0 else ''}{ref['diatonisch']} diat."
    return s


# ---------------------------------------------------------------- Funktionsrollen
def rollen(a):
    """Intervall über Grundton -> Funktionsrolle. R, T, Q, S, N, SUS, SX, X (sonstige autorisierte Farbe)."""
    r = a['grundton']
    iv = {(p - r) % 12: p for p in a['tonklassen']}
    has3 = 3 in iv or 4 in iv
    dim7 = {3, 6, 9} <= set(iv)
    out = {}
    for i, pc in iv.items():
        if i == 0:
            role = 'R'
        elif i == 4:
            role = 'T'
        elif i == 3:
            role = 'T' if 4 not in iv else 'X'
        elif i == 7:
            role = 'Q'
        elif i == 6:
            role = 'Q' if 7 not in iv else 'X'
        elif i == 8:
            role = 'Q' if 7 not in iv else 'X'
        elif i in (10, 11):
            role = 'S'
        elif i == 9:
            role = 'S' if dim7 else 'SX'
        elif i == 2:
            role = 'N' if has3 else 'SUS'
        elif i == 5:
            role = 'SUS' if not has3 else 'X'
        elif i == 1:
            role = 'N'
        else:
            role = 'X'
        out.setdefault(role, []).append(pc)
    return out


def charakteristisch(a):
    ro = rollen(a)
    pcs = set()
    for k, v in ro.items():
        if k in ('T', 'S', 'N', 'SUS', 'SX', 'X'):
            pcs |= set(v)
    r = a['grundton']
    for pc in ro.get('Q', []):
        if (pc - r) % 12 != 7:
            pcs.add(pc)
    return pcs


def rollen_waehlen(a, plan, verdopplung_erlaubt=False):
    """plan: Liste je Stimme mit Rollenalternativen. Ergibt Tonklassen je Stimme (Reihenfolge = Plan)."""
    ro = rollen(a)
    gewaehlt = [None] * len(plan)
    benutzt = set()
    for i, alt in enumerate(plan):
        for r in alt:
            if r == 'B':
                kand = [a['bass'] % 12]
            else:
                kand = ro.get(r, [])
            kand = [pc for pc in kand if verdopplung_erlaubt or pc not in benutzt]
            if kand:
                gewaehlt[i] = (kand[0], r)
                benutzt.add(kand[0])
                break
    for i, alt in enumerate(plan):
        if gewaehlt[i] is None:  # Rückfall: Verdopplung der ersten verfügbaren Alternative
            for r in alt + ['R', 'Q']:
                kand = [a['bass'] % 12] if r == 'B' else ro.get(r, [])
                if kand:
                    gewaehlt[i] = (kand[0], r + '(verdoppelt)')
                    break
    return gewaehlt


def stimmfuehrung(pcs, vorher, register, zentrum, max_abstand=12):
    """Lage je Stimme: kleinste Bewegung zur Vorgängernote derselben Stimme, aufsteigend ohne Kreuzung."""
    lo, hi = register
    n = len(pcs)
    if vorher is None:
        ziele = [zentrum - 4 * (n - 1) / 2 + 4 * i for i in range(n)]
    else:
        ziele = list(vorher)
    best = None
    for perm in set(permutations(pcs)):
        optionen = []
        for i, pc in enumerate(perm):
            c = sorted([p for p in range(lo, hi + 1) if p % 12 == pc], key=lambda p: (abs(p - ziele[i]), p))[:2]
            if not c:
                break
            optionen.append(c)
        if len(optionen) < n:
            continue
        for wahl in product(*optionen):
            if any(wahl[i] >= wahl[i + 1] for i in range(n - 1)):
                continue
            if any(wahl[i + 1] - wahl[i] > max_abstand for i in range(n - 1)):
                continue
            kosten = sum(abs(wahl[i] - ziele[i]) for i in range(n))
            if best is None or kosten < best[0]:
                best = (kosten, wahl)
    if best is None:
        raise ValueError(f'keine Stimmführung für {pcs} in {register}')
    return list(best[1])
