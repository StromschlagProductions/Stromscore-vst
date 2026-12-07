"""Standalone figures; each platform keeps its own timing clock and baseline."""
from pathlib import Path
import json,statistics
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
names=['Neutral','Barry','Herrmann','Williams','Morricone','Dark Synth','Goldsmith','80s Pop-Rock','CUSTOM']
for platform,clock in [('linux','cpu'),('windows','wall')]:
 path=root/f'results/{platform}/PAIRED.jsonl'
 if not path.exists():continue
 rows=[json.loads(l)for l in path.read_text().splitlines()]
 fig,axes=plt.subplots(1,2,figsize=(12,5.4),layout='constrained')
 positions=list(range(9))
 ratio=[statistics.median(r['after'][clock]['mean']/r['before'][clock]['mean']for r in rows if r['input'][0]==p)for p in positions]
 axes[0].barh(positions,ratio,color='#347a9b');axes[0].axvline(1,color='#333',linestyle='--',linewidth=1)
 axes[0].set_yticks(positions,names);axes[0].invert_yaxis();axes[0].set_xlim(0,max(1.05,max(ratio)*1.1));axes[0].set_xlabel('Nachher / vorher: Median der paarweisen Mittelwertquotienten')
 axes[0].set_title('Rechenaufwand bei identischen Eingaben')
 for stage,shift,color in [('before',-.18,'#8f9399'),('after',.18,'#347a9b')]:
  values=[max(r[stage][clock]['max']for r in rows if r['input'][0]==p and r['input'][2]==64 and r['input'][3]==48000)/1000 for p in positions]
  axes[1].barh([p+shift for p in positions],values,height=.35,label='71d9673'if stage=='before'else'121671b',color=color)
 axes[1].set_yticks(positions,names);axes[1].invert_yaxis();axes[1].set_xscale('log');axes[1].axvline(64/48,color='#ab4d37',linestyle='--',linewidth=1,label='64-Sample-Budget (1,333 ms)');axes[1].set_xlabel('Größter Einzelblock in ms, logarithmisch')
 axes[1].set_title('Spitzen bei 64 Samples / 48 kHz');axes[1].legend(loc='lower right',fontsize=8)
 for ax in axes:ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
 fig.suptitle(('Linux: Thread-CPU'if platform=='linux'else'Windows: hochauflösende Wandzeit')+' – reale Pluginprozessoren, gleiche MIDI-/CC-Ausgabe')
 for extension in ['svg','png']:fig.savefig(root/f'results/{platform}/COMPARISON.{extension}',dpi=150)
 plt.close(fig)
