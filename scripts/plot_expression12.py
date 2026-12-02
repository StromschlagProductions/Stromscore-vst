"""Whole stationary engine performances AND source-supported gestures, never just extrema."""
import argparse,csv,json,statistics,bisect
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
p=argparse.ArgumentParser();p.add_argument('directory',type=Path);a=p.parse_args();d=a.directory
root=Path(__file__).resolve().parents[1];bank={g['id']:g for g in json.loads((root/'data/expression/gestures.json').read_text())['gestures']};examples=json.loads((d/'STATIONARY_PROOF.json').read_text());roles=['LF','KF','LB','KB','AR','TU','ST','GS','HM'];colors={1:'#2166ac',11:'#c95c12'};evidence=[]
def load(name,label,trace=False):
 path=d/(name+'-'+label+('-trace' if trace else '')+'.csv');return [{k:int(v) for k,v in row.items()} for row in csv.DictReader(path.open())]
def controls(rows,o,k):return [(r['sample']/48000,r['value']) for r in rows if r['type']==1 and r['output']==o and r['number']==k]
def held(cs,second):
 at=bisect.bisect_right([t for t,v in cs],second)-1;return cs[at][1] if at>=0 else None
with PdfPages(d/'ENGINE_STATIONARY_CURVES.pdf') as pdf:
 for example in examples:
  name=example['name'];before,after=load(name,'before'),load(name,'after');traces=load(name,'after',True)
  prefer=[0,2] if any(v in name for v in ('held','pedal','anchor')) else [7,8] if 'lines' in name else [0,1,3,4]
  prefer=[o for o in prefer if str(o) in example['versions']['after']['outputs']][:2]
  for o in prefer:
   noteWindows=example['versions']['after']['outputs'][str(o)]['note_windows'];own=[r for r in traces if r['output']==o];byGeneration={}
   for r in own:byGeneration.setdefault(r['generation'],r)
   windows=[]
   for g in byGeneration.values():
    if g['reference'] not in bank:continue
    ref=bank[g['reference']];start=g['curve_begin']/1600;end=g['curve_end']/1600 # 960 PPQ / .6 seconds at100BPM
    c={cc:controls(after,o,cc) for cc in (1,11)}
    values={str(cc):[held(c[cc],start+(end-start)*p) for p in (0,.1,.25,.5,.75,.98)] for cc in (1,11)}
    reason={0:'erster Gedanke',1:'Phrasengrenze',2:'gebundene Fortsetzung',3:'explizites Pedal',4:'kurze Artikulation',5:'erreichbares gemessenes Ziel / Rücknahme'}[g['reason']]
    rule='steigende Kontur' if g['contour']>0 else 'fallende Kontur' if g['contour']<0 else 'Dauer/Rolle und laufender Gedanke'
    windows.append(dict(reference=g['reference'],name=ref['name'],kind=ref['kind'],start_second=start,end_second=end,reason=reason,selection_rule=rule,contour=g['contour'],generation=g['generation'],samples_0_10_25_50_75_98=values,original_reference_seconds=ref['source']['duration_seconds'],original_reference_quarters=ref['duration_quarters'],cc11_scope=ref['cc11_scope']))
   fig,(cc,note,selection)=plt.subplots(3,1,figsize=(13,7.6),sharex=True,gridspec_kw={'height_ratios':[3,1.4,1]},layout='constrained')
   for label,rs in [('before',before),('after',after)]:
    for k in (1,11):
     cs=controls(rs,o,k)
     if cs:cc.step([t for t,v in cs],[v for t,v in cs],where='post',color=colors[k],alpha=.4 if label=='before' else 1,ls='--' if label=='before' else '-',lw=.9 if label=='before' else 1.4,label=f'CC{k} '+('vorher' if label=='before' else 'nachher'))
   cc.set(ylabel='MIDI-Controllerwert',ylim=(0,130),title=f'{name} · {roles[o]} · 32 Takte stationäres XYZ {example["args"][3]}/{example["args"][1]}/{example["args"][2]}');cc.axhline(60,color='gray',lw=.6);cc.grid(alpha=.2);cc.legend(ncol=4,loc='lower right',fontsize=9)
   for gate in noteWindows:note.broken_barh([(gate['start']/48000,(gate['end']-gate['start'])/48000)],(gate['note']-.35,.7),facecolors='#425b66')
   note.set(ylabel='Noten (MIDI)');note.grid(alpha=.2)
   for w in windows:
    start,end=w['start_second'],w['end_second'];selection.broken_barh([(start,end-start)],(.2,.6),facecolors='#ef8c2f',alpha=.15);selection.text(start+.1,.5,str(w['reference']),fontsize=8,va='center');selection.axvline(start,lw=.5,color='gray')
   selection.set(xlim=(0,76.8),ylim=(0,1),yticks=[],ylabel='Referenz-ID',xlabel='Sekunden · 100 BPM · CC-Bereiche60–127 · ohne Szene/Aufbau/Fahrt/Abschlussblende · identische Noten')
   pdf.savefig(fig);fig.savefig(d/(name+'-'+roles[o]+'.svg'))
   if o==0 and name in ('neutral-held-low','neutral-held-high','williams-held-low','herrmann-anchor-auto'):fig.savefig(d/(name+'-'+roles[o]+'.png'),dpi=130)
   plt.close(fig)
   if noteWindows:
    first=min(g['start'] for g in noteWindows)/48000;end=min(76.8,first+4.8);fig,ax=plt.subplots(figsize=(12,4),layout='constrained')
    for k in (1,11):
     cs=controls(after,o,k)
     if cs:ax.step([t for t,v in cs],[v for t,v in cs],where='post',color=colors[k],label=f'CC{k} tatsächlich')
    for gate in noteWindows:
     t=gate['start']/48000
     if first<=t<=end:ax.axvline(t,alpha=.25,color='black')
    ax.set(xlim=(first,end),ylim=(0,130),ylabel='MIDI-Wert',xlabel='Sekunden · schwarze Linien: tatsächliche Note-ons',title=name+' · '+roles[o]+' · Detail des ersten Einsatzes');ax.grid(alpha=.2);ax.legend();pdf.savefig(fig);plt.close(fig)
   arts=sorted({(r['articulation_reference'],r['articulation_begin'],r['articulation_end']) for r in own if r.get('articulation_reference',0)})
   evidence.append(dict(example=name,role=roles[o],gesture_windows=windows,note_windows=len(noteWindows),articulation_windows=[dict(reference=i,start_second=b/1600,end_second=e/1600) for i,b,e in arts]))
(d/'GESTURE_TIMELINES.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n')
with PdfPages(d/'MEASURED_GESTURE_BASIS.pdf') as pdf:
 for g in bank.values():
  fig,(ax,gate)=plt.subplots(2,1,figsize=(12,5),sharex=True,gridspec_kw={'height_ratios':[4,1]},layout='constrained')
  for k in (1,11):
   raw=g['measured_points'];pts=g['points'];ax.step([p['quarter'] for p in raw],[p[f'cc{k}'] for p in raw],where='post',color=colors[k],alpha=.55,label=f'CC{k} gemessen');ax.plot([p['phase']*g['duration_quarters'] for p in pts],[p[f'cc{k}'] for p in pts],color=colors[k],ls='--',lw=1,label=f'CC{k} abstrahierte Stützpunkte')
  ax.set(ylim=(0,130),ylabel='Originaler MIDI-Wert',title=f'{g["id"]} · {g["kind"]} · {g["source"]["name"]} · {g["source"]["duration_seconds"]:.3f}s Originaldauer');ax.grid(alpha=.2);ax.legend(ncol=2,fontsize=9)
  for a,b in g['source']['gate_windows_relative_quarters']:gate.broken_barh([(a,b-a)],(.2,.6),alpha=.25,facecolors='gray')
  gate.set(yticks=[],ylim=(0,1),ylabel='Gates',xlabel='Relative Viertelnoten der Quelle · keine Tonhöhen oder fremden Themen übernommen');fig.suptitle(g['source']['file']+f' / Track{g["source"]["track"]} · Einordnung durch STROMSCORE, keine Quellenannotation',fontsize=9);pdf.savefig(fig);plt.close(fig)
print('Full stationary curves, actual note gates, onset details, selected-source timelines and measured gesture basis saved.')
