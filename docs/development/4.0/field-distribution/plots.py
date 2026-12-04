"""Standalone scientific figures, not plugin GUI changes."""
from pathlib import Path
import json,gzip,statistics,collections
import numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.colors import ListedColormap,BoundaryNorm
here=Path(__file__).resolve().parent;out=here/'results';figures=out/'figures';figures.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.titlesize':10,'figure.constrained_layout.use':True})
names=['Neutral','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Carpenter / Dark Synth','Jerry Goldsmith','Pop/Rock']
def load(stem):return json.load(gzip.open(out/(stem+'.json.gz'),'rt'))
cat=pd.read_csv(out/'CATALOG.csv');grid=pd.read_csv(out/'SELECTION_GRID.csv.gz');summary=json.loads((out/'SUMMARY.json').read_text());unrest=json.loads((out/'UNREST_SUMMARY.json').read_text())
figlist=[]
def save(fig,filename,title):
 fig.suptitle(title,fontsize=15);fig.savefig(figures/(filename+'.png'),dpi=120);pdf.savefig(fig);plt.close(fig);figlist.append(dict(file=filename+'.png',title=title))
def axes8():return plt.subplots(2,4,figsize=(16,8.5),squeeze=False)
def setup(ax,s):
 ax.set_title(names[s]);ax.set_xlim(0,1);ax.set_ylim(0,1);ax.set_xlabel('Färbung X');ax.set_ylabel('Intensität Y');ax.axhline(.1,color='white',lw=.7,ls='--');ax.axhline(.14,color='white',lw=.7,ls=':')
def heat(data_by_style,key,filename,title,vmin=None,vmax=None,cmap='viridis'):
 fig,aa=axes8();images=[]
 for s,ax in enumerate(aa.flat):
  d=data_by_style[s];p=d.pivot(index='y',columns='x',values=key).sort_index().sort_index(axis=1)
  im=ax.pcolormesh(p.columns,p.index,p.to_numpy(),shading='nearest',vmin=vmin,vmax=vmax,cmap=cmap,rasterized=True);images.append(im);setup(ax,s)
  if vmax is None:fig.colorbar(im,ax=ax,shrink=.8)
 if vmax is not None:fig.colorbar(images[0],ax=list(aa.flat),shrink=.7,pad=.02)
 save(fig,filename,title)
with PdfPages(out/'FIELD_AND_UNREST_MAPS.pdf') as pdf:
 fig,aa=axes8()
 for s,ax in enumerate(aa.flat):
  d=cat[cat['style']==s]
  for stationary,marker in ((0,'^'),(1,'o')):
   r=d[d.stationary==stationary];im=ax.scatter(r.x,r.y,c=r.z,cmap='magma',vmin=0,vmax=1,s=18+r.first_bars*4,marker=marker,edgecolor='black',linewidth=.3,label='stationär' if stationary else 'mehrakkordig')
  setup(ax,s);ax.legend(fontsize=6,loc='upper left');ax.add_patch(plt.Rectangle((0,0),.35,.35,fill=False,color='steelblue',lw=1.5))
 fig.colorbar(im,ax=list(aa.flat),shrink=.7,pad=.02,label='Z-Anker');save(fig,'01_anchors','Tatsächliche Kataloganker – Punktgröße: Dauer des ersten Akkordslots')
 theoretical={s:grid[(grid['style']==s)&(grid.z==0)] for s in range(8)}
 heat(theoretical,'candidates','02_candidates','Zulässige Auswahlkandidaten bei Unruhe 0 – 1-%-Raster unten links',1,12)
 fig,aa=axes8()
 for s,ax in enumerate(aa.flat):
  d=theoretical[s];ids=sorted(d.dominant.unique());colors=plt.cm.turbo(np.linspace(0,1,len(ids)));p=d.pivot(index='y',columns='x',values='dominant');mapped=p.replace({v:i for i,v in enumerate(ids)})
  ax.pcolormesh(p.columns,p.index,mapped,shading='nearest',cmap=ListedColormap(colors),vmin=-.5,vmax=len(ids)-.5,rasterized=True);setup(ax,s)
  for id in d.dominant.value_counts().index[:6]:
   region=d[d.dominant==id];x=region.x.median();y=region.y.median();r=region.iloc[((region.x-x)**2+(region.y-y)**2).argmin()];ax.text(r.x,r.y,str(int(id)),fontsize=6,bbox=dict(facecolor='white',alpha=.8,pad=1,edgecolor='none'))
 save(fig,'03_dominant_ids','Dominierende Kaltstart-ID bei Unruhe 0 – 32 Seeds je Position; Farben kennzeichnen IDs')
 heat(theoretical,'dominant_fraction','04_dominance','Anteil der häufigsten Kaltstart-ID in 32 Seeds – keine Live-Reaktionsmessung',0,1,'magma')
 heat(theoretical,'origin_retained','05_retention','Geometrische Beibehaltung der Ursprungswahl: relative Passung ≥ 0,5 (ohne Ruhemodus)',0,1,'magma')
 actual={s:pd.DataFrame(load(f'map-s{s}-z0')) for s in range(8)}
 heat(actual,'defined_chords','06_actual_chords','Tatsächlich geplante Akkordfarben in 16 Takten – Kaltstart, Unruhe 0',0,12)
 heat(actual,'distinct_carrier_masks','07_sounding_colours','Tatsächlich klingende LF/KF-Tonklassensätze in 16 Takten (≥ 150 ms kumuliert)',0,12)
 heat(actual,'slot0_fraction','08_opening_slot','Verweildauer im ersten Akkordslot – Kaltstart, 16 Takte, Unruhe 0',0,1,'magma')
 heat(actual,'still_fraction','09_still','Anteil im gemeinsamen Ruhemodus – Kaltstart, 16 Takte, Unruhe 0',0,1,'magma')
 for role in ('Harmonie','Bass','AR','GS','HM'):
  ds={}
  for s in range(8):
   rows=load(f'map-s{s}-z0');ds[s]=pd.DataFrame([{'x':r['x'],'y':r['y'],'gate':next(t['gate'] for t in r['roles'] if t['role']==role)} for r in rows])
  heat(ds,'gate','10_role_'+role,f'Physisch klingender Zeitanteil {role} – Kaltstart, Unruhe 0, keine Qualitätsquote',0,1)
 fig,aa=plt.subplots(2,3,figsize=(13,8))
 for col,s in enumerate((1,3,6)):
  for row,stem in ((0,f'map-s{s}-z0'),(1,f'warm-map-s{s}')):
   d=pd.DataFrame(load(stem));p=d.pivot(index='y',columns='x',values='defined_chords');im=aa[row,col].pcolormesh(p.columns,p.index,p,shading='nearest',vmin=1,vmax=8,rasterized=True);aa[row,col].set_xlim(0,.35);aa[row,col].set_ylim(0,.35);aa[row,col].axhline(.1,color='white',ls='--');aa[row,col].axhline(.14,color='white',ls=':');aa[row,col].set_title(names[s]+(' – Kaltstart' if row==0 else ' – Einstieg aus 0/0'));aa[row,col].set_xlabel('X');aa[row,col].set_ylabel('Y')
 fig.colorbar(im,ax=list(aa.flat),shrink=.8,label='geplante Akkordfarben');save(fig,'11_history','Pfadabhängigkeit unten links – gleiche Zielposition, andere musikalische Vorgeschichte')
 fig,aa=plt.subplots(3,3,figsize=(15,9))
 for col,s in enumerate((1,3,6)):
  r=next(r for r in load(f'trajectories-s{s}') if r['seed']==0 and r['scenario']==3 and r['grid']==0 and r['z']==0);t=r['timeline'];time=np.array([v['sample']/48000 for v in t]);aa[0,col].step(time,[v['y']*100 for v in t],where='post');aa[0,col].axhline(14,color='red',ls=':');aa[0,col].set_title(names[s]);aa[0,col].set_ylabel('Y (%)');aa[1,col].step(time,[v['id'] for v in t],where='post');aa[1,col].set_ylabel('gewählte ID');aa[2,col].step(time,[v['slot'] for v in t],where='post');aa[2,col].set_ylabel('Akkordslot');aa[2,col].set_xlabel('Sekunden')
 save(fig,'12_low_diagonal','Langsam von 0/0 nach 20/20 – 64 Takte, Unruhe 0, Schlagraster, Seed 0')
 u=pd.DataFrame(unrest['static'])
 for key,filename,title in [('riss_notes','13_riss','Tatsächlich erzeugte Noten des vorhandenen Riss-Mechanismus – 64 Takte, Median 3 Seeds'),('dissonant_pair_share','14_intervals','Zeitgewichteter Anteil dissonanter Tonklassenpaare (1/2/6 HT) – keine Atonalitätsbewertung')]:
  fig,aa=axes8()
  for s,ax in enumerate(aa.flat):
   for x,y,label in ((.2,.08,'leise Y=.08'),(.5,.5,'mittel Y=.5'),(.8,.8,'kräftig Y=.8')):
    r=u[(u['style']==s)&(abs(u.x-x)<1e-6)&(abs(u.y-y)<1e-6)].sort_values('z');ax.plot(r.z*100,r[key],marker='o',ms=3,label=label)
   ax.axvspan(80,100,color='red',alpha=.08);ax.set_title(names[s]);ax.set_xlabel('UNRUHE (%)');ax.set_ylabel('Note-ons aus Riss' if key=='riss_notes' else 'Intervallanteil');ax.legend(fontsize=6);ax.grid(alpha=.2)
  save(fig,filename,title)
 d=pd.DataFrame(unrest['diagnostic']);labels=['guard-only','neutral-cell','templates-open','open-release'];fig,aa=plt.subplots(1,2,figsize=(14,6))
 for ax,key,title in zip(aa,('riss_pitch_pass','riss_notes'),('Tonprüfung passiert','Physische MIDI-Note-ons')):
  matrix=[]
  for s in range(8):
   base=u[(u['style']==s)&(u.z==1)&(u.x==.5)&(u.y==.5)][key].iloc[0];matrix.append([base]+[d[(d['style']==s)&(d.z==1)&(d.x==.5)&(d.y==.5)&(d.label==l)][key].iloc[0] for l in labels])
  matrix=np.array(matrix);im=ax.imshow(matrix,aspect='auto',cmap='YlOrRd');ax.set_yticks(range(8),names);ax.set_xticks(range(5),['Ist','nur Start-\nsperre weg','Neutral-Zelle\nnur Diagnose','Vorlagen-\nschutz weg','Schutz/Ruhe/\nRetention weg'],rotation=15);ax.set_title(title)
  for y in range(8):
   for x in range(5):ax.text(x,y,f'{matrix[y,x]:.0f}',ha='center',va='center',fontsize=8)
 save(fig,'15_unrest_gates','Kontrollierte Gegenproben: vorhandener Riss bei X/Y=.5, Z=1 – keine freigegebene Produktänderung')
 c=pd.DataFrame(unrest['custom']);fig,aa=axes8()
 for s,ax in enumerate(aa.flat):
  for x,y in ((.2,.3),(.7,.7)):
   r=c[(c['style']==s)&(c.x==x)&(c.y==y)].sort_values('display');ax.plot(r.display,r.riss_notes,marker='o',label=f'Quelle X/Y={x}/{y}')
  ax.set_title(names[s]);ax.set_xlabel('CUSTOM-UNRUHE (Anzeige 80–100)');ax.set_ylabel('Riss-Note-ons / 64 Takte');ax.legend(fontsize=6);ax.grid(alpha=.2)
 save(fig,'16_custom','CUSTOM: unverändertes aufgenommenes Material, Extra-Unruhe 80–100 – Median 3 Seeds')
 heat(theoretical,'distance','17_absolute_distance','Absolute gewichtete XYZ-Entfernung zum nächsten geeigneten Anker – Unruhe 0',0,1,'magma')
 heat(theoretical,'distinct_harmonies','18_distinct_harmonies','Musikalisch verschiedene harmonische Inhalte im zulässigen Pool – Unruhe 0',1,12)
 heat(theoretical,'distinct_recipes','19_distinct_recipes','Verschiedene Harmonie-/Begleitrezepte im zulässigen Pool – Unruhe 0',1,12)
(out/'FIGURES.json').write_text(json.dumps(figlist,ensure_ascii=False,indent=2)+'\n');print('Saved',len(figlist),'figures/pages')
