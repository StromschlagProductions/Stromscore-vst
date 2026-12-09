"""Vollständige gemessene CC1/CC11-Verläufe; keine erfundenen Zwischenwerte."""
from pathlib import Path
import csv, collections, json, os
os.environ.setdefault('MPLCONFIGDIR', '/workspace/work/cache/matplotlib')
os.environ.setdefault('XDG_CACHE_HOME', '/workspace/work/cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from package_evidence import BEFORE, AFTER, HERE, rows

out = HERE / 'cc'
out.mkdir(exist_ok=True)
table = [['Fall', 'Version', 'Kanal', 'CC', 'Ereignisse', 'Verschiedene Werte',
          'Minimum', 'Maximum', 'Startwert', 'Letzter Wert']]
all_cases = json.loads((AFTER / 'RESULTS.json').read_text())
for case in all_cases:
    for version, folder in [('97f5f0f', BEFORE), ('58791c6', AFTER)]:
        curves = collections.defaultdict(list)
        for at, status, controller, value in rows(folder / case['case']):
            if status & 240 == 176 and controller in (1, 11):
                curves[status % 16 + 1, controller].append(value)
        for (ch, cc), values in sorted(curves.items()):
            table.append([case['case'], version, ch, cc, len(values), len(set(values)),
                          min(values), max(values), values[0], values[-1]])
with (out / 'CC_COMPLETE_SUMMARY.csv').open('w') as f:
    csv.writer(f).writerows(table)

examples = [
    ('Neutral_Horns_256_Takte', 's0-p2-z0.5-seed23-b256-j0', 12, 'Neutral – Horns, XY/Z 50/50/50'),
    ('Herrmann_LowBrass_64_Takte', 's3-p6-z0-seed23-b64-j0', 14, 'Herrmann – Low Brass, vertikale Fahrt, UNRUHE 0 %'),
]
for label, name, ch, title in examples:
    fig, axes = plt.subplots(3, 1, figsize=(13, 7), sharex=True,
                             gridspec_kw={'height_ratios': [3, 3, 1]})
    for version, folder, colour in [('97f5f0f', BEFORE, '#a95818'), ('58791c6', AFTER, '#167990')]:
        data = rows(folder / name)
        end = max(x[0] for x in data) / 48000
        for index, cc in enumerate((1, 11)):
            points = [(a / 48000, v) for a, s, c, v in data if s == 176 + ch - 1 and c == cc]
            if points:
                xs, ys = zip(*points)
                axes[index].step([*xs, end], [*ys, ys[-1]], where='post', color=colour,
                                 linewidth=.9, alpha=.9, label=version)
            axes[index].set_ylim(55, 130)
            axes[index].set_ylabel(f'CC{cc}')
            axes[index].grid(alpha=.18)
        if version == '58791c6':
            active = {}
            spans = []
            for a, s, n, v in data:
                if s % 16 != ch - 1 or n <= 6:
                    continue
                if s & 240 == 144 and v:
                    active[n] = a
                elif s & 240 in (128, 144) and n in active:
                    spans.append((active.pop(n) / 48000, a / 48000))
            for start, stop in spans:
                axes[2].axvspan(start, stop, color='#167990', alpha=.18, linewidth=0)
            assert not active
    axes[0].set_title(title + '\nVollständiger gemessener Verlauf, 100 BPM / 4/4 / D')
    axes[0].legend(loc='upper right')
    axes[2].set_yticks([])
    axes[2].set_ylabel('Noten B')
    axes[2].set_xlabel('Zeit in Sekunden; CC-Werte werden zwischen Ereignissen gehalten, auch in Pausen')
    axes[2].set_xlim(0, end)
    fig.tight_layout()
    fig.savefig(out / (label + '.png'), dpi=150)
    plt.close(fig)
print('Full CC summary and two complete controller plots written.')
