"""Offline comparison of archived production streams; never an acoustic approval."""
import csv, io, json, zipfile, hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
v=root/'validation'
before=json.loads((v/'before/SUMMARY.json').read_text())
after=json.loads((v/'SUMMARY.json').read_text())
b={x['case']:x for x in before};a={x['case']:x for x in after}
assert len(a)==len(b)==79 and a.keys()==b.keys()
zb=zipfile.ZipFile(root.parent/'auftrag14/validation/RAW_TRACES.zip')
zx=zipfile.ZipFile(v/'before/ADDITIONAL_RAW.zip');za=zipfile.ZipFile(v/'RAW_TRACES.zip')
def raw(name,suffix,old=False):
 z=(zx if name.startswith('c18-') else zb) if old else za
 return z.read(name+'-'+suffix+'.csv')
def rows(name,suffix,old=False):return list(csv.DictReader(io.StringIO(raw(name,suffix,old).decode())))
def attacks(name,old=False):
 es=rows(name,'events',old)
 return [sum(int(e['type'])==0 and int(e['value'])>0 and int(e['output'])==o for e in es) for o in range(9)]
results=[]
for name in a:
 assert a[name]['midi_ledger_balanced'] and b[name]['midi_ledger_balanced']
 assert raw(name,'material')==raw(name,'material',True),(name,'stored material changed')
 results.append(dict(case=name,events_equal=raw(name,'events')==raw(name,'events',True),
  original_material_equal=True,note_ons_before=attacks(name,True),note_ons_after=attacks(name),
  before=b[name]['requests'],after=a[name]['requests']))
normal=[x for x in results if not a[x['case']]['custom']]
assert len(normal)==36
changed=[x['case'] for x in normal if not x['events_equal']]
assert changed==['c02-g1','c02-g2','c02-g3'],changed
for case in (6,7,8,9,18):
 for grid,delay in enumerate((.3,1.5,3.9,8.7)):
  r=a[f'c{case:02}-g{grid}']['requests'][0]
  assert abs(r['delay_seconds']-delay)<1e-8,(case,grid,r)
for z in (zb,zx,za):assert z.testzip() is None
report=dict(baseline='c59ccbd',renders_per_side=79,bars_per_render=24,
 normal_streams_equal=33,normal_streams_total=36,normal_intentional_changes=changed,
 complete_physical_ledgers_balanced=158,all_captured_material_unchanged=True,
 state_observation_resolution_ms=10,raw_events_sample_exact=True,comparisons=results)
(v/'COMPARISON.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
cc_continuity={}
for label,old in [('before',True),('after',False)]:
 cc_continuity[label]={}
 for cc in (1,11):
  points=[(int(e['sample']),int(e['value'])) for e in rows('c06-g3','events',old) if int(e['type']) and int(e['output'])==0 and int(e['note'])==cc]
  last=[p for p in points if p[0]<=921600][-1]
  span=[last]+[p for p in points if 921600<p[0]<945600]
  cc_continuity[label][cc]=dict(last_at_or_before=last,min_next_half_second=min(p[1] for p in span),max_next_half_second=max(p[1] for p in span),changes_next_half_second=len(span)-1)
(v/'CC_CONTINUITY.json').write_text(json.dumps(cc_continuity,indent=2)+'\n')
chosen=['c06-g0','c06-g3','c07-g0','c18-g0','c18-g3','c09-g0','c02-g3','c05-g0','c17-g3']
readme='''STROMSCORE 4.0 DEV / Auftrag 15 – MIDI-A/B-Hörvergleich

Jeweils BEFORE (c59ccbd) und AFTER in getrennte DAW-Bereiche importieren.
100 BPM, 4/4, 24 Takte = 57,6 Sekunden. Erste Anfrage nach 10,5 Sekunden.
Die Marker kennzeichnen tatsächliche Benutzeranfragen, keine erfundenen Übergangsnoten.
Gleiche Instrumente, Lautstärke und CC-Zuordnung für beide Versionen verwenden.
Neun Rollen-/Kanalspuren: LF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9.
ST ist ein fester Trigger. CC1/CC11 sind enthalten. Hauptmelodie in diesen Paaren AUS.
Zum Vergleich von Voice Leading LF/LB zuerst isoliert, danach alle Rollen hören.
Nicht passende Noten müssen nicht künstlich durchgehalten werden.

c06-g0: Barry→Herrmann, Schlag; frühere vollständige Wartezeit entfällt.
c06-g3: derselbe Wechsel mit vier Takten; A4 kann tatsächlich liegen bleiben.
c07-g0: Williams→Goldsmith, Schlag; Zielrhythmus statt neun erzwungener Einsätze.
c18-g0: tatsächlich klingende Barry-Fläche→Dark Synth, kurzer bewusster Kontrast.
c18-g3: derselbe Wechsel mit vier Takten; C4 ohne Neuanschlag.
c09-g0: dramatisch→ruhig, Schlag; geordnete Ablösung statt Zwangsbrücke.
c02-g3: normales Dark-Synth-XYZ; Bass und Harmonie nun gemeinsamer Termin.
c05-g0: Morricone, bewusst unveränderte positive Referenz.
c17-g3: schnelle Wünsche über drei Regionen, jeweils neuestes gültiges Ziel.

Dies sind zusammenhängende tatsächliche Generatorausgaben, keine separat
abgespielten Vorlagen und kein Nachweis einer akustischen Anwenderabnahme.
Offline-SMF: 960 PPQ, maximal 0,5 Tick Rundung gegenüber Sample-Traces.
Der reale Plugin-MIDI-Export wird unabhängig im ProcessorCustomStyle-Test geprüft.
'''
(v/'MIDI_AB_README.txt').write_text(readme)
with zipfile.ZipFile(v/'MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('BITTE_LESEN.txt',readme)
 for name in chosen:
  for tag,folder in [('BEFORE','before/midi'),('AFTER','midi')]:
   path=v/folder/(name+'.mid');assert path.exists(),path
   z.write(path,tag+'_'+name+'.mid')
assert zipfile.ZipFile(v/'MIDI_AB.zip').testzip() is None
try:
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 from matplotlib.backends.backend_pdf import PdfPages
 def gates(name,old):
  active={};out=[]
  for e in rows(name,'events',old):
   if int(e['type']):continue
   key=int(e['channel']),int(e['note']);t=int(e['sample'])/48000
   if int(e['value']):active[key]=(t,int(e['output']))
   else:
    start,o=active.pop(key);out.append((start,t,key[1],o))
  assert not active
  return out
 with PdfPages(v/'TRANSITIONS_AB.pdf') as pdf:
  for name in chosen:
   fig,axs=plt.subplots(2,2,figsize=(11.7,8.3),sharex=True)
   for col,old in enumerate((True,False)):
    es=rows(name,'events',old);gs=gates(name,old)
    r=(b if old else a)[name]['requests'][0];end=max(20,r.get('adopt_sample',504000)/48000+4.8)
    for start,stop,key,o in gs:
     if o in (0,2):
      color='royalblue' if o==0 else 'darkorange'
      axs[0,col].plot([start,stop],[key,key],lw=2,color=color)
      axs[0,col].plot(start,key,'o',ms=4,color=color)
      axs[0,col].plot(stop,key,'x',ms=4,color=color)
    for ctrl,color in ((1,'purple'),(11,'green')):
     pts=[(int(e['sample'])/48000,int(e['value'])) for e in es if int(e['type']) and int(e['output'])==0 and int(e['note'])==ctrl]
     if pts:axs[1,col].step(*zip(*pts),where='post',color=color,label=f'LF CC{ctrl}')
    for ax in axs[:,col]:
     ax.set_xlim(8,end);ax.axvline(10.5,color='black',ls=':',label='Anfrage')
     if 'adopt_sample' in r:ax.axvline(r['adopt_sample']/48000,color='red',ls='--',label='Übernahme')
     ax.grid(alpha=.2)
    axs[0,col].set_title('BEFORE c59ccbd' if old else 'AFTER Auftrag 15')
    axs[1,col].set_ylim(0,130);axs[1,col].set_xlabel('Sekunden');axs[1,col].legend(fontsize=8)
   axs[0,0].set_ylabel('MIDI-Tonhöhe LF blau / LB orange');axs[1,0].set_ylabel('Controllerwert')
   fig.suptitle(name+' – '+a[name]['label']+' / '+a[name]['grid']+'\nKreis = Note-on, Kreuz = Note-off');fig.tight_layout();pdf.savefig(fig);plt.close(fig)
except ImportError:
 raise SystemExit('matplotlib required for reproducible plots')
print('79 pairs checked; 33/36 normal streams unchanged; 9 MIDI pairs and plots written')
