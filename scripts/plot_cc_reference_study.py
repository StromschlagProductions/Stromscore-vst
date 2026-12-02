"""Full measured step-held CC curves; no reconstructed/invented CC11."""
import argparse,bisect,csv,gzip,io,json,math,statistics
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from analyze_cc_references import pearson,quantiles
p=argparse.ArgumentParser();p.add_argument('--analysis',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--baseline',type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
traces=json.loads((a.analysis/'TRACES.json').read_text());corpus=json.loads((a.analysis/'CORPUS_ANALYSIS.json').read_text())
selected=[('Robin_Hoffmann-Into_the_Light.mid',5),('Robin_Hoffmann-Into_the_Light.mid',12),('Guillaume_Cochard-Lemoine-Starlight_Over_Riverbend.mid',71),('Guillaume_Cochard-Lemoine-Starlight_Over_Riverbend.mid',79),('Benny_Oschmann-Defiance.mid',1),('Benny_Oschmann-Defiance.mid',14),('Tilman_Sillescu-A_Hollywood_Dream.mid',1),('Spitfire-back_to_school_getting_started_2023.mid',1),('Spitfire-back_to_school_getting_started_2023.mid',3),('Spitfire-back_to_school_getting_started_2023.mid',7)]
colors={1:'#2c7fb8',11:'#d95f0e'};summary=[];csvrows=[];examples=[]
def temporal(trace,q):
 ts=trace['tempo'];last=0;seconds=0
 for (start,tempo),(end,_) in zip(ts,ts[1:]+[[float('inf'),0]]):
  if q<=start:return seconds
  seconds+=(min(q,end)-start)*tempo/1e6
  if q<=end:return seconds
 return seconds
with PdfPages(a.output/'REFERENCE_CC_CURVES.pdf') as pdf:
 for index,(file,track) in enumerate(selected):
  t=next(t for t in traces if t['file']==file and t['track']==track);c=next(t for f in corpus['files'] if f['file']==file for t in f['tracks'] if t['track']==track)
  fig,(ax,gate)=plt.subplots(2,1,figsize=(11.7,5.6),sharex=True,gridspec_kw={'height_ratios':[4,1]},layout='constrained')
  maximum=max(n[1] for n in t['notes']);xmax=temporal(t,max([maximum]+[q for cs in t['cc'].values() for q,v in cs]))+1
  for k in (1,11):
   cs=t['cc'][str(k)];effective=[]
   for q,v in cs:
    csvrows.append(dict(file=file,track=track,channel=t['channel'],controller=k,quarter=q,seconds=round(temporal(t,q),9),value=v))
    if not effective or v!=effective[-1][1]:effective.append([q,v])
   if effective:
    ps=[*effective,[max(maximum,effective[-1][0]),effective[-1][1]]]
    ax.step([temporal(t,q) for q,v in ps],[v for q,v in ps],where='post',color=colors[k],lw=1,label=f'CC{k} (gemessen, gehalten)')
   else:ax.text(.01,.08,f'CC{k}: nicht vorhanden; kein Ersatzwert',transform=ax.transAxes,color=colors[k])
  for start,end,pitch in t['notes']:gate.broken_barh([(temporal(t,start),temporal(t,end)-temporal(t,start))],(.1,.8),facecolors='#888888',alpha=.3)
  ax.set(ylim=(-3,130),ylabel='Tatsächlicher MIDI-Wert (0–127)',title=file+'\n'+str(track)+': '+t['name']+' · Ziel: Spur + Kanal '+str(t['channel']))
  ax.grid(alpha=.2);ax.legend(loc='upper right',fontsize=8);gate.set(xlim=(0,xmax),ylim=(0,1),yticks=[],ylabel='Notengates',xlabel='Sekunden aus originaler Tempokarte; tiefe Noten <36 für Gateanalyse ausgeklammert')
  name=f'{index+1:02d}-reference-cc.svg';fig.savefig(a.output/name)
  if index in (0,2):fig.savefig(a.output/name.replace('.svg','.png'),dpi=140)
  pdf.savefig(fig);plt.close(fig)
  # Lag scan of changes, sampled in quarters using held observations, not interpolation.
  def value(k,q):
   cs=t['cc'][str(k)];i=bisect.bisect_right(cs,[q,1000])-1
   return cs[i][1] if i>=0 else None
  scans=[]
  for lag in range(-16,17):
   pairs=[]
   for i in range(1,math.ceil(maximum*16)):
    q=i/16;previous=q-1/16;shift=lag/16
    if not any(start<=previous<q<=end for start,end,pitch in t['notes']):continue
    vals=[value(1,q),value(1,previous),value(11,q+shift),value(11,previous+shift)]
    if all(v is not None for v in vals):pairs.append((vals[0]-vals[1],vals[2]-vals[3],1))
   scans.append(dict(cc11_lag_quarters=lag/16,change_correlation=pearson(pairs) if len(pairs)>=32 else None,samples=len(pairs)))
  candidates=[s for s in scans if s['change_correlation'] is not None]
  best=max(candidates,key=lambda s:(s['change_correlation'],-abs(s['cc11_lag_quarters']))) if candidates else None
  summary.append(dict(file=file,track=track,name=t['name'],figure=name,cc1=c['controllers']['1'],cc11=c['controllers']['11'],sounding_level_correlation=c['cc1_cc11_sounding_level_correlation'],lag_scan_method='1/16-quarter held increments; positive lag compares later CC11; correlation is not causal timing proof',lag_scan=scans,peak_change_correlation=best))
  # One real multi-note span with sampled CC points; no source pitches reproduced.
  if len(t['notes'])>=3:
   ns=t['notes'];first=next((i for i in range(len(ns)-2) if ns[i+2][1]-ns[i][0]<=16),0);ns=ns[first:first+4]
   start=ns[0][0];end=max(n[1] for n in ns)
   points=[]
   for n in range(math.ceil((end-start)*4)+1):
    q=start+n/4;points.append(dict(quarter=round(q,6),cc1=value(1,q),cc11=value(11,q)))
   examples.append(dict(file=file,track=track,name=t['name'],start_quarter=start,end_quarter=end,note_gates_quarters=[[n[0],n[1]] for n in ns],measured_step_hold_points=points))
 if a.baseline:
  rows=list(csv.reader(a.baseline.open()));fig,axes=plt.subplots(2,1,figsize=(11.7,5.6),sharex=True,layout='constrained')
  for ax,ch,label in zip(axes,(1,8),('LF (lange Fläche)','GS (Dialog)')):
   for cc in (1,11):
    ps=[(int(t)/960*.6,int(v)) for t,kind,c,n,v in rows if int(kind)==1 and int(c)==ch and int(n)==cc]
    if ps:ax.step([x for x,v in ps],[v for x,v in ps],where='post',lw=1,color=colors[cc],label=f'CC{cc}')
   ax.set(ylim=(-3,130),ylabel='MIDI-Wert',title='Unveränderte STROMSCORE-Ausgabe 74e7db5: '+label);ax.grid(alpha=.2);ax.legend()
  axes[-1].set_xlabel('Sekunden · Neutral · XYZ .45/.8/.65 · 100 BPM · 40 Takte · 0–127 Bereiche · keine Fahrt')
  fig.savefig(a.output/'11-current-engine-cc.svg');fig.savefig(a.output/'11-current-engine-cc.png',dpi=140);pdf.savefig(fig);plt.close(fig)
(a.output/'SELECTED_TRACKS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
(a.output/'MEASURED_EXAMPLES.json').write_text(json.dumps(examples,ensure_ascii=False,indent=2)+'\n')
s=io.StringIO();w=csv.DictWriter(s,fieldnames=list(csvrows[0]));w.writeheader();w.writerows(csvrows)
with (a.output/'SELECTED_CC.csv.gz').open('wb') as f:
 with gzip.GzipFile(fileobj=f,mode='wb',mtime=0) as z:z.write(s.getvalue().encode())
# Note length bins are descriptive only, not a proposed articulation rule.
notes=list(csv.DictReader((a.analysis/'NOTE_CC.csv').open()));bins={}
for label,lo,hi in [('under_0.5q',0,.5),('0.5_to_2q',.5,2),('2_to_8q',2,8),('8q_plus',8,float('inf'))]:
 ns=[n for n in notes if lo<=float(n['off_quarter'])-float(n['on_quarter'])<hi]
 bins[label]=dict(notes=len(ns))
 for cc in (1,11):
  ds=[]
  for n in ns:
   vs=[float(n[k]) for k in (f'cc{cc}_before_on',f'cc{cc}_at_quarter',f'cc{cc}_at_mid',f'cc{cc}_at_three_quarters',f'cc{cc}_before_off') if n[k]!='']
   if len(vs)>=2:ds.append(max(vs)-min(vs))
  bins[label][f'cc{cc}_sampled_within_note_spread']=quantiles(ds)
(a.output/'NOTE_LENGTH_BINS.json').write_text(json.dumps(bins,indent=2)+'\n')
print('Ten real reference curves, current-engine curve, controller CSV, timing scans and note-length bins saved.')
