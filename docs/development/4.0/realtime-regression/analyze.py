"""Rebuild the report tables from preserved, uninstrumented processor measurements."""
from pathlib import Path
import csv
import json
import math
import statistics as stats

root = Path(__file__).resolve().parent
data = root / 'results'
names = ['Neutral', 'John Barry', 'Bernard Herrmann', 'John Williams',
         'Ennio Morricone', 'Dark Synth', 'Jerry Goldsmith', '80s Pop-Rock', 'CUSTOM']
datasets = [('Linux', 'linux/PAIRED.jsonl', 'cpu'),
            ('Windows', 'windows/PAIRED.jsonl', 'wall'),
            ('Linux lang', 'LONG_PAIRED.jsonl', 'cpu')]
quantiles = ['mean', 'median', 'p95', 'p99', 'p999', 'max', 'over_budget']
summary = []
lines = ['# Auswertung der gespeicherten Prozessormessungen', '',
         'Durch `analyze.py` aus den Rohdaten erzeugt. Alle Zeitwerte in µs. '
         'Pro Fall sind sämtliche Statistiken in `BLOCK_METRICS.csv` enthalten. '
         'Keine Zusammenlegung unterschiedlicher Blockgrößen zu einem scheinbaren Perzentil.', '',
         'Die Tabellen zeigen den **Median der pro Lauf gemessenen** Mittelwerte und '
         'Perzentile, das größte Einzelblockmaximum und die **Summe** der '
         'Budgetüberschreitungen. Die Eingaben unterscheiden sich zwischen den Fällen; '
         '„vor → nach“ vergleicht jeweils exakt dieselben Eingaben. '
         'Windows: hochauflösende Wandzeit, nicht die grob quantisierte GetThreadTimes-Uhr.', '']
with (data / 'BLOCK_METRICS.csv').open('w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['dataset', 'style', 'path', 'samples', 'rate', 'bars', 'seed', 'unrest',
                     'version', 'clock', 'unit', 'blocks', 'budget_us', *quantiles, 'midi_cc_equal'])
    for label, relative, clock in datasets:
        rows = [json.loads(s) for s in (data / relative).read_text().splitlines()]
        assert all(r['midi_cc_equal'] and r['before']['digest'] == r['after']['digest'] for r in rows)
        lines += [f'## {label}: {len(rows)} gepaarte Fälle', '',
                  '| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |',
                  '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
        for r in rows:
            style, path, block, rate, bars, seed, z = r['input']
            blocks = math.ceil(bars * 4 * rate * .6 / block)
            for version in ['before', 'after']:
                for kind in ['cpu', 'wall', 'cpu_cycles']:
                    if kind not in r[version]:
                        continue
                    writer.writerow([label, names[style], path, block, rate, bars, seed, z,
                                     version, kind, 'cycles' if kind == 'cpu_cycles' else 'us',
                                     blocks, r[version]['budget_us'],
                                     *[r[version][kind][q] for q in quantiles], r['midi_cc_equal']])
        for style in sorted({r['input'][0] for r in rows}):
            group = [r for r in rows if r['input'][0] == style]
            record = {'dataset': label, 'style': names[style], 'cases': len(group), 'clock': clock}
            entries = []
            for q in quantiles:
                combine = sum if q == 'over_budget' else max if q == 'max' else stats.median
                pair = [combine(r[v][clock][q] for r in group) for v in ['before', 'after']]
                record[q] = pair
                entries.append(' → '.join(f'{v:,}' if q == 'over_budget' else f'{v:.2f}' for v in pair))
            record['median_paired_mean_ratio'] = stats.median(r['after'][clock]['mean'] / r['before'][clock]['mean'] for r in group)
            record['median_paired_p999_ratio'] = stats.median(r['after'][clock]['p999'] / r['before'][clock]['p999'] for r in group)
            summary.append(record)
            lines.append(f'| {names[style]} | {len(group)} | ' + ' | '.join(entries) + ' |')
        lines += ['']

history = [json.loads(s) for s in (data / 'HISTORY_CONTROLLED.jsonl').read_text().splitlines()]
lines += ['## Historie: 128 Samples / 48 kHz, hektischer unterer Feldweg, Z0, Seed23', '',
          'Zwei Wiederholungen je Stand. Darstellung beider Werte, keine Vermischung der Historienstände.', '',
          '| Profil | Stand | p99,9 CPU | Maximum CPU | Überschreitungen |',
          '|---|---|---:|---:|---:|']
with (data / 'HISTORY_METRICS.csv').open('w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['style', 'ref', 'repeat', 'path', 'clock', *quantiles])
    for r in history:
        for clock in ['cpu', 'wall']:
            writer.writerow([names[r['style']], r['version'], r['repeat'], r['path'], clock, *[r[clock][q] for q in quantiles]])
    for style in [2, 3]:
        for ref in ['M3', 'M4', 'M5', 'M6']:
            group = sorted([r for r in history if r['style'] == style and r['version'] == ref and r['path'] == 2], key=lambda r:r['repeat'])
            assert len(group) == 2
            lines.append(f'| {names[style]} | {ref} | ' + ' | '.join(' / '.join(str(r['cpu'][q]) for r in group) for q in ['p999', 'max', 'over_budget']) + ' |')
(data / 'ANALYSIS.json').write_text(json.dumps(summary, indent=2) + '\n')
(root / 'MEASUREMENTS.md').write_text('\n'.join(lines) + '\n')
print('Paired metrics, historical metrics and report tables regenerated.')
