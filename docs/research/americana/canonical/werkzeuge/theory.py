"""Musiktheoretische Grundfunktionen (STROMSCORE-Werkzeugkette, gemeinsam für Shore, X-MAS und AMERICANA).
Konventionen:
  * Tonhöhen relativ zum Tonzentrum in Halbtönen. Referenz: Tonzentrum 0 = MIDI 48 (Beispieltonart C).
  * Akkord = Grundton-Offset (0..11) + Qualitätscode; Bass explizit als Tonhöhe.
  * Dauern harmonischer Modelle in Viertelschlägen (4/4).
"""
import itertools, re

QUAL = {
    'M': [0, 4, 7], 'm': [0, 3, 7], '5': [0, 7], 'sus2': [0, 2, 7], 'sus4': [0, 5, 7],
    'add9': [0, 2, 4, 7], 'madd9': [0, 2, 3, 7], 'maj7': [0, 4, 7, 11], 'm7': [0, 3, 7, 10],
    '7': [0, 4, 7, 10], '7sus4': [0, 5, 7, 10], 'm6': [0, 3, 7, 9], 'M6': [0, 4, 7, 9],
    'mMaj7': [0, 3, 7, 11], 'o': [0, 3, 6], 'o7': [0, 3, 6, 9], 'ø7': [0, 3, 6, 10],
    'aug': [0, 4, 8], 'tt': [0, 6],
    '69': [0, 2, 4, 7, 9], 'maj9': [0, 2, 4, 7, 11], '9': [0, 2, 4, 7, 10], '7b9': [0, 1, 4, 7, 10],
    'm9': [0, 2, 3, 7, 10], 'maj7#5': [0, 4, 8, 11], '7#5': [0, 4, 8, 10], 'maj7#11': [0, 4, 6, 7, 11],
    'add#11': [0, 4, 6, 7],
    '9sus4': [0, 2, 5, 7, 10], 'sus24': [0, 2, 5, 7], 'm11': [0, 3, 5, 7, 10], 'm69': [0, 2, 3, 7, 9],
    'maj7sus2': [0, 2, 7, 11], 'add4': [0, 4, 5, 7], 'Q3': [0, 5, 10], 'Q4': [0, 3, 5, 10],
}
QUAL_DE = {
    'M': 'Dur-Dreiklang', 'm': 'Moll-Dreiklang', '5': 'terzloser Quintklang', 'sus2': 'Sekundvorhalt-Klang (sus2)',
    'sus4': 'Quartvorhalt-Klang (sus4)', 'add9': 'Dur mit hinzugefügter None', 'madd9': 'Moll mit hinzugefügter None',
    'maj7': 'Dur mit großer Septime', 'm7': 'Moll mit kleiner Septime', '7': 'Dominantseptakkord',
    '7sus4': 'Quartvorhalt mit kleiner Septime', 'm6': 'Moll mit großer Sexte', 'M6': 'Dur mit großer Sexte',
    'mMaj7': 'Moll mit großer Septime', 'o': 'verminderter Dreiklang', 'o7': 'vollverminderter Septakkord',
    'ø7': 'halbverminderter Septakkord', 'aug': 'übermäßiger Dreiklang', 'tt': 'Tritonus-Dyade',
    '69': 'Dur mit Sexte und None (6/9)', 'maj9': 'Dur mit großer Septime und None', '9': 'Dominantseptnonakkord',
    '7b9': 'Dominantseptakkord mit kleiner None', 'm9': 'Moll mit kleiner Septime und None',
    'maj7#5': 'übermäßiger Dreiklang mit großer Septime', '7#5': 'übermäßiger Dreiklang mit kleiner Septime',
    'maj7#11': 'Dur mit großer Septime und übermäßiger Undezime (lydisch)', 'add#11': 'Dur mit hinzugefügter ♯11 (lydisch)',
    '9sus4': 'Quartvorhalt mit kleiner Septime und None (9sus4)', 'sus24': 'Sekund- und Quartklang ohne Terz (sus2/4)',
    'm11': 'Moll mit kleiner Septime und Undezime', 'm69': 'Moll mit großer Sexte und None (dorisch)',
    'maj7sus2': 'große Septime mit Sekunde statt Terz', 'add4': 'Dur mit hinzugefügter Quarte (add4/add11)',
    'Q3': 'Quartenklang aus drei Tönen (Grundton = tiefster Quartton)', 'Q4': 'Quartenklang aus vier Tönen (Grundton = tiefster Quartton)',
    'CL': 'Cluster (Tonmenge explizit)', 'POLY': 'Polyakkord (zwei Dreiklänge explizit)',
}
SUFFIX = {'M': '', 'm': 'm', '5': '5', 'sus2': 'sus2', 'sus4': 'sus4', 'add9': 'add9', 'madd9': 'm(add9)',
          'maj7': 'maj7', 'm7': 'm7', '7': '7', '7sus4': '7sus4', 'm6': 'm6', 'M6': '6', 'mMaj7': 'm(maj7)',
          'o': '°', 'o7': '°7', 'ø7': 'ø7', 'aug': '+', 'tt': '(♭5-Dyade)',
          '69': '6/9', 'maj9': 'maj9', '9': '9', '7b9': '7(♭9)', 'm9': 'm9', 'maj7#5': 'maj7(♯5)', '7#5': '7(♯5)',
          'maj7#11': 'maj7(♯11)', 'add#11': '(add♯11)', '9sus4': '9sus4', 'sus24': 'sus2/4', 'm11': 'm11', 'm69': 'm6/9',
          'maj7sus2': 'maj7sus2', 'add4': '(add4)', 'Q3': '(Quarten³)', 'Q4': '(Quarten⁴)'}
MINORISH = {'m', 'madd9', 'm7', 'm6', 'mMaj7', 'o', 'o7', 'ø7', 'tt', 'm9', 'm11', 'm69'}
SYMMETRIC = {'aug', 'o7'}
FLAT = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B']
SHARP = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']
MINR = ['C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B']

SCALES = {
    'ionisch': [0, 2, 4, 5, 7, 9, 11], 'dorisch': [0, 2, 3, 5, 7, 9, 10], 'phrygisch': [0, 1, 3, 5, 7, 8, 10],
    'lydisch': [0, 2, 4, 6, 7, 9, 11], 'mixolydisch': [0, 2, 4, 5, 7, 9, 10], 'äolisch': [0, 2, 3, 5, 7, 8, 10],
    'harmonisch-moll': [0, 2, 3, 5, 7, 8, 11], 'harmonisch-dur': [0, 2, 4, 5, 7, 8, 11],
    'hijaz': [0, 1, 4, 5, 7, 8, 10], 'pentatonik-dur': [0, 2, 4, 7, 9], 'pentatonik-moll': [0, 3, 5, 7, 10],
    'oktatonisch-HG': [0, 1, 3, 4, 6, 7, 9, 10], 'hexatonisch': [0, 3, 4, 7, 8, 11], 'dur-moll': [0, 2, 3, 4, 5, 7, 8, 9, 10, 11],
    'chromatisch': list(range(12)),
}


def pname(pc, minorish=False):
    return (MINR if minorish else FLAT)[pc % 12]


class Chord:
    def __init__(self, root, q, beats=4, bass=None, pcs=None, parts=None, label=None):
        self.root, self.q, self.beats = root % 12, q, beats
        self.parts = parts  # POLY: [(root,q),(root,q)]
        if q == 'CL':
            self.pcs = sorted(set(p % 12 for p in pcs))
        elif q == 'POLY':
            s = set()
            for r, qq in parts:
                s |= {(r + i) % 12 for i in QUAL[qq]}
            self.pcs = sorted(s)
        else:
            if q not in QUAL:
                raise ValueError('Unbekannte Qualität ' + q)
            self.pcs = sorted({(self.root + i) % 12 for i in QUAL[q]})
        self.bass_pc = self.root if bass is None else bass % 12
        self.label = label

    def code(self):
        if self.q == 'CL':
            c = 'CL[' + ','.join(map(str, self.pcs)) + ']'
        elif self.q == 'POLY':
            c = 'POLY[' + '+'.join(f'{r}:{q}' for r, q in self.parts) + ']'
        else:
            c = f'{self.root}:{self.q}'
        if self.bass_pc != self.root:
            c += f'/{self.bass_pc}'
        return c

    def name_c(self):
        """Akkordsymbol in der Beispieltonart C."""
        if self.q == 'CL':
            s = 'Cluster{' + ' '.join(pname(p) for p in self.pcs) + '}'
        elif self.q == 'POLY':
            s = ' über '.join(pname(r, qq in MINORISH) + SUFFIX[qq] for r, qq in reversed(self.parts))
            s = 'Poly(' + s + ')'
        elif self.q == 'tt':
            s = f'{pname(self.root)}–{pname(self.root + 6, True)} (Tritonus)'
        else:
            s = pname(self.root, self.q in MINORISH) + SUFFIX[self.q]
        if self.bass_pc != self.root:
            s += '/' + pname(self.bass_pc)
        return s

    def quality_de(self):
        return QUAL_DE[self.q]


TOK = re.compile(r'^(?:(?P<cl>CL\[[0-9,]+\])|(?P<poly>POLY\[[^\]]+\])|(?P<root>\d+):(?P<q>[A-Za-zø0-9#]+))(?:/(?P<bass>\d+))?@(?P<beats>\d+(?:\.\d+)?)$')


def parse(seq):
    out = []
    for t in seq.split():
        m = TOK.match(t)
        if not m:
            raise ValueError('Token nicht lesbar: ' + t)
        beats = float(m['beats'])
        beats = int(beats) if beats == int(beats) else beats
        bass = int(m['bass']) if m['bass'] else None
        if m['cl']:
            pcs = [int(x) for x in m['cl'][3:-1].split(',')]
            out.append(Chord(pcs[0], 'CL', beats, bass if bass is not None else pcs[0], pcs=pcs))
        elif m['poly']:
            parts = []
            for p in m['poly'][5:-1].split('+'):
                r, q = p.split(':')
                parts.append((int(r), q))
            out.append(Chord(parts[0][0], 'POLY', beats, bass, parts=parts))
        else:
            out.append(Chord(int(m['root']), m['q'], beats, bass))
    return out


def third_pcs(ch):
    if ch.q in ('M', 'add9', 'maj7', '7', 'M6', 'aug', '69', 'maj9', '9', '7b9', 'maj7#5', '7#5', 'maj7#11', 'add#11', 'add4'):
        return {(ch.root + 4) % 12}
    if ch.q in ('m', 'madd9', 'm7', 'm6', 'mMaj7', 'o', 'o7', 'ø7', 'm9', 'm11', 'm69'):
        return {(ch.root + 3) % 12}
    return set()


def gen_upper(ch, n, prev=None, lo=-3, hi=26, target=10, mode='eng', maxgap=12, pull=0.0):
    """Erzeugt Oberstimmen-Voicing (aufsteigend) mit n Stimmen, das alle Tonklassen enthält.
    Kosten: Stimmbewegung zum Vorgänger bzw. Lagenziel; Strafen für Terzverdopplung, Halbtonnachbarn
    (außer Cluster) und große Lücken."""
    pcs = set(ch.pcs)
    if len(pcs) > n:
        n = len(pcs)
    cands = [p for p in range(lo, hi + 1) if p % 12 in pcs]
    best, bestc = None, 1e9
    thirds = third_pcs(ch)
    for combo in itertools.combinations(cands, n):
        if {c % 12 for c in combo} != pcs:
            continue
        gaps = [combo[i + 1] - combo[i] for i in range(n - 1)]
        if mode == 'quartal':
            # nur reine Quarten zwischen den unteren Stimmen zulassen, oberste Stimme darf Oktavdopplung sein
            if any(g != 5 for g in gaps[:len(pcs) - 1]):
                continue
        if max(gaps) > maxgap:
            continue
        c = 0.0
        if prev is not None and len(prev) == n:
            mv = [abs(a - b) for a, b in zip(combo, prev)]
            c += sum(mv) + 0.6 * max(mv)
        elif prev is not None:
            small, large = (prev, combo) if len(prev) < len(combo) else (combo, prev)
            bestm = None
            for idx in itertools.combinations(range(len(large)), len(small)):
                mv = [abs(small[i] - large[j]) for i, j in enumerate(idx)]
                rest = [min(abs(large[j] - x) for x in small) for j in range(len(large)) if j not in idx]
                cm = sum(mv) + 0.6 * max(mv) + 0.5 * sum(rest)
                if bestm is None or cm < bestm:
                    bestm = cm
            c += bestm
        else:
            c += abs(sum(combo) / n - target) * 1.5 + (combo[-1] - combo[0]) * (0.3 if mode == 'eng' else -0.1)
        if prev is not None and pull:
            c += pull * abs(sum(combo) / n - target)
        if ch.q != 'CL':
            c += 4 * sum(1 for g in gaps if g == 1)
        # Verdopplungen
        from collections import Counter
        cnt = Counter(x % 12 for x in combo)
        for pc, k in cnt.items():
            if k > 1 and pc in thirds:
                c += 3 * (k - 1)
            if k > 2:
                c += 2 * (k - 2)
        c += 0.5 * sum(1 for g in gaps if g > 9)
        if c < bestc:
            best, bestc = list(combo), c
    if best is None:
        raise ValueError(f'Kein Voicing für {ch.code()} mit {n} Stimmen')
    return best


def gen_poly(ch):
    (r1, q1), (r2, q2) = ch.parts
    low = sorted(((r1 + i) % 12) + 0 for i in QUAL[q1])
    low = [p if p >= 0 else p + 12 for p in low]
    low = sorted(low)
    # untere Triade in enger Lage ab Grundton r1 (0..11)
    base = r1 if r1 <= 5 else r1 - 12
    lowv = sorted(base + i for i in QUAL[q1])
    top = lowv[-1]
    b2 = r2
    while b2 <= top:
        b2 += 12
    upv = sorted(b2 + i for i in QUAL[q2])
    return lowv + upv


def place_bass(pc, prev=None, lo=-19, hi=-6):
    cands = [p for p in range(lo, hi + 1) if p % 12 == pc]
    if prev is None:
        return min(cands, key=lambda p: abs(p + 12))
    return min(cands, key=lambda p: (abs(p - prev), p))


def motion(a, b):
    """Stimmweise Bewegung zwischen zwei gleich großen Voicings."""
    return [y - x for x, y in zip(a, b)]


def pc_dist(a, b):
    d = abs(a - b) % 12
    return min(d, 12 - d)


def set_vl_distance(A, B):
    """Minimale Stimmführungsdistanz zwischen zwei Tonklassenmengen (Auffüllen durch Verdopplung)."""
    A, B = list(A), list(B)
    n = max(len(A), len(B))
    best = 99
    def fills(S):
        if len(S) == n:
            yield tuple(S)
            return
        for extra in itertools.combinations_with_replacement(S, n - len(S)):
            yield tuple(S) + extra
    for fa in fills(A):
        for fb in fills(B):
            for perm in set(itertools.permutations(fb)):
                d = sum(pc_dist(x, y) for x, y in zip(fa, perm))
                if d < best:
                    best = d
    return best


def match_voices(a, b):
    """Optimale Zuordnung zwischen zwei Voicings unterschiedlicher Größe.
    Rückgabe: Liste (alt, neu) – None steht für 'endet' bzw. 'setzt ein'."""
    if len(a) == len(b):
        return list(zip(a, b))
    small, large, flip = (a, b, False) if len(a) < len(b) else (b, a, True)
    best, bc = None, 1e9
    for idx in itertools.combinations(range(len(large)), len(small)):
        c = sum(abs(small[i] - large[j]) for i, j in enumerate(idx))
        if c < bc:
            best, bc = idx, c
    pairs = []
    used = set(best)
    for i, j in enumerate(best):
        pairs.append((large[j], small[i]) if flip else (small[i], large[j]))
    for j in range(len(large)):
        if j not in used:
            pairs.append((large[j], None) if flip else (None, large[j]))
    return sorted(pairs, key=lambda p: (p[0] if p[0] is not None else p[1]))
