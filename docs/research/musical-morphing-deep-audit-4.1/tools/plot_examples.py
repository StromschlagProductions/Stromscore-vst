from pathlib import Path
import json,gzip,csv,collections
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-morphing-deep-audit-4.1';O=D/'figures';O.mkdir(exist_ok=True)
e=json.load(open(D/'evidence/MUSICAL_EXAMPLES.json'))
def cc(id,ch,number):
 return[(int(r['sample'])/28800,int(r['value']))for r in csv.DictReader(gzip.open(D/'recordings'/id/'timing/events.csv.gz','rt'))if int(r['status'])==176+ch-1 and int(r['note'])==number]
def roll(ax,id,ch,end=32):
 for n in e[id]['notes']:
  if n['channel']!=ch or n['begin']/28800>end:continue
  ax.plot([n['begin']/28800,min(end,n['end']/28800)],[n['note']]*2,lw=3,color='#e08a24')
 ax.set_ylabel('MIDI-Note');ax.grid(alpha=.22);ax.set_xlim(0,end)
for name,id,ch in [('BARRY_COLOUR','effective-minor_colour_reference',1),('BARRY_BASS','effective-tonic_motion_reference',3)]:
 fig,axs=plt.subplots(2,1,figsize=(11,4.7),sharex=True);roll(axs[0],id,ch);axs[0].set_title('Barry: tatsächliche Noten und CC-Ausgabe – UNRUHE 0')
 for num,col in [(1,'#3664a1'),(11,'#31805b')]:
  pairs=cc(id,ch,num);axs[1].step([p[0]for p in pairs],[p[1]for p in pairs],where='post',label='CC'+str(num),color=col)
 axs[1].set_ylim(55,130);axs[1].set_xlim(0,32);axs[1].set_ylabel('Controllerwert');axs[1].set_xlabel('Viertelnoten seit Start');axs[1].grid(alpha=.22);axs[1].legend();fig.tight_layout();fig.savefig(O/(name+'.svg'));fig.savefig(O/(name+'.png'),dpi=120);plt.close(fig)
fig,axs=plt.subplots(3,1,figsize=(11,6),sharex=True)
for ax,id,title in [(axs[0],'CUSTOM-colour-unprepared','A – regulärer Wechsel'),(axs[1],'CUSTOM-colour-prepared','B – vorhandene harmonische Vorbereitung')]:roll(ax,id,1,128);ax.set_title(title)
for num,col in [(1,'#3664a1'),(11,'#31805b')]:
 pairs=cc('CUSTOM-colour-prepared',1,num);axs[2].step([p[0]for p in pairs],[p[1]for p in pairs],where='post',label='CC'+str(num)+' (A und B identisch)',color=col)
axs[2].set_ylim(55,130);axs[2].set_ylabel('Controllerwert');axs[2].set_xlabel('Viertelnoten seit Start');axs[2].grid(alpha=.22);axs[2].legend();fig.tight_layout();fig.savefig(O/'CUSTOM_COLOUR_AB.svg');fig.savefig(O/'CUSTOM_COLOUR_AB.png',dpi=120);plt.close(fig)

# Normalize generated SVG layout whitespace for clean repository diffs.
for p in O.glob("*.svg"):p.write_text("\n".join(line.rstrip()for line in p.read_text().splitlines())+"\n")
