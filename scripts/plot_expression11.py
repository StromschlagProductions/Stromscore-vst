"""Plot complete actual before/after engine curves, with identical note gates."""
import argparse,csv,json,math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
p=argparse.ArgumentParser();p.add_argument('directory',type=Path);a=p.parse_args();d=a.directory
examples=json.loads((d/'EXAMPLE_SUMMARY.json').read_text());codes=['LF','KF','LB','KB','AR','TU','ST','GS','HM'];colors={1:'#2878b5',11:'#d95f02'}
metrics=[]
def load(name,label):
 return [{k:int(v) for k,v in row.items()} for row in csv.DictReader((d/(name+'-'+label+'.csv')).open())]
def gate(rows,o):
 active={};spans=[]
 for r in rows:
  if r['type'] or r['output']!=o:continue
  key=r['channel'],r['number']
  if r['value']:active[key]=r['sample']
  elif key in active:spans.append((active.pop(key)/48000,r['sample']/48000))
 return spans
with PdfPages(d/'EXPRESSION11_FULL_CURVES.pdf') as pdf:
 for example in examples:
  name=example['name'];before,after=load(name,'before'),load(name,'after')
  roles=[o for o in range(9) if gate(after,o)]
  prefer=[0,2] if 'held' in name or 'pedal' in name else [7,8] if 'melodic' in name else [o for o in (1,3,4,7,8) if o in roles]
  prefer=[o for o in prefer if o in roles][:3]
  for o in prefer:
   fig,(ax,g)=plt.subplots(2,1,figsize=(11.7,5.6),sharex=True,gridspec_kw={'height_ratios':[4,1]},layout='constrained')
   metric=dict(example=name,output=codes[o],gate_spans_seconds=gate(after,o),curves={})
   for label,rows in [('before',before),('after',after)]:
    controls={cc:[r for r in rows if r['type']==1 and r['output']==o and r['number']==cc] for cc in (1,11)}
    for cc,rs in controls.items():
     if not rs:continue
     ax.step([r['sample']/48000 for r in rs],[r['value'] for r in rs],where='post',color=colors[cc],ls='--' if label=='before' else '-',alpha=.45 if label=='before' else 1,lw=.8 if label=='before' else 1.2,label=f'CC{cc} '+('vorher' if label=='before' else 'nachher'))
     sample=[]
     for start,end in metric['gate_spans_seconds'][:3]:
      samples={}
      for relative in (0,.25,.5,.75,.98):
       t=start+(end-start)*relative;known=[r for r in rs if r['sample']/48000<=t];samples[str(relative)]=known[-1]['value'] if known else None
      sample.append(dict(start_second=start,end_second=end,at_relative_gate=samples))
     metric['curves'][f'{label}_cc{cc}']=dict(first_value=rs[0]['value'],last_value=rs[-1]['value'],gate_examples=sample)
   for start,end in metric['gate_spans_seconds']:g.broken_barh([(start,end-start)],(.1,.8),facecolors='#888888',alpha=.3)
   duration=example['args'][5]*4*.6
   ax.set(ylim=(0,130),ylabel='Tatsächlicher MIDI-Wert',title=name+' · '+codes[o]+' · XYZ '+str(example['args'][3])+'/'+str(example['args'][1])+'/'+str(example['args'][2]));ax.axhline(60,color='#888888',lw=.6);ax.grid(alpha=.2);ax.legend(loc='lower right',ncol=2,fontsize=9)
   g.set(xlim=(0,duration),ylim=(0,1),yticks=[],ylabel='Gates',xlabel='Sekunden · 100 BPM · CC-Bereiche 60–127 · unveränderte Noten/Velocity/Längen')
   filename=name+'-'+codes[o]+'-curves';fig.savefig(d/(filename+'.svg'));pdf.savefig(fig)
   if name in ('neutral-held-quiet','neutral-held-intense','williams-melodic') and o in (0,7,8):fig.savefig(d/(filename+'.png'),dpi=135)
   plt.close(fig);metrics.append(metric)
(d/'FULL_CURVE_METRICS.json').write_text(json.dumps(metrics,indent=2)+'\n')
print('Complete actual engine curves saved for',len(metrics),'role/context combinations.')
