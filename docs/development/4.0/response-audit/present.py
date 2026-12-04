"""Final cross-version and CUSTOM measures, MIDI hearing examples and figures."""
import csv,io,json,zipfile,collections,statistics,struct,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent;out=root/'results'
roles=['LF','KF','LB','KB','AR','TU','ST','GS','HM']
def rows(z,n):return list(csv.reader(io.StringIO(z.read(n).decode())))
def notes(rs):
 active={};result=[]
 for r in rs:
  if r[0]!='E' or int(r[2]):continue
  at,kind,ch,key,vel,o=map(int,r[1:]);pair=ch,key
  if vel:assert pair not in active;active[pair]=(at,o,vel)
  else:
   start,output,velocity=active.pop(pair);result.append((start,at,key,output,velocity))
 assert not active
 return result
history=[];cur={x['case']:x for x in json.loads((out/'current_SUMMARY.json').read_text())}
for ref in ('v3','preauto','auto06','pre15'):
 data=json.loads((out/(ref+'_SUMMARY.json')).read_text());changed=[]
 for x in data:
  y=cur[x['case']]
  if x['events_sha256']!=y['events_sha256']:changed.append(x['case'])
 history.append(dict(reference=ref,cases=len(data),exact_midi_equal=len(data)-len(changed),changed=changed))
(out/'HISTORICAL_REGRESSION.json').write_text(json.dumps(history,indent=2)+'\n')
custom=[];zc={ref:zipfile.ZipFile(out/('custom_'+ref+'_RAW.zip')) for ref in ('pre15','current')}
for ref,z in zc.items():
 for name in z.namelist():
  if ref=='current':assert [r for r in rows(z,name) if r[0]=='F']==[r for r in rows(zc['pre15'],name) if r[0]=='F'],name
  rs=rows(z,name);ss=[r for r in rs if r[0]=='S'];cs=[r for r in rs if r[0]=='C'];requests=[r for r in rs if r[0]=='R'];ns=notes(rs)
  adoptions=[c for i,c in enumerate(cs) if i and c[3]!=cs[i-1][3]]
  custom.append(dict(reference=ref,case=name,bank=int(name[1]),seed=int(name.split('-r')[1].split('-')[0]),scenario=int(name.split('-c')[1].split('-')[0]),grid=int(name.split('-g')[1].split('.')[0]),
   requests=len(requests)-1,adoptions=len(adoptions),slot0=sum(s[7]=='0' for s in ss)/len(ss),root0=sum(s[8]=='0' for s in ss)/len(ss),
   unique_ids=len({s[6] for s in ss}),unique_chords=len({(s[8],s[9]) for s in ss}),note_ons=[sum(n[3]==o for n in ns) for o in range(9)],
   max_gate=[max(((n[1]-n[0])/48000 for n in ns if n[3]==o),default=0) for o in range(9)],
   all_captured_identities_equal_between_versions=True,ledger_balanced=True))
(out/'CUSTOM_ANALYSIS.json').write_text(json.dumps(custom,indent=2)+'\n')
def vlq(x):
 out=[x&127];x>>=7
 while x:out.insert(0,(x&127)|128);x>>=7
 return bytes(out)
def midi(rs,request=16800):
 tracks=[]
 for o in range(-1,9):
  name=('100 BPM / D / response audit' if o<0 else roles[o]).encode();data=b'\0\xff\x03'+vlq(len(name))+name;previous=0
  messages=[(0,b'\xff\x51\x03\x09\x27\xc0'),(0,b'\xff\x58\x04\x04\x02\x18\x08')]+[(request,b'\xff\x06\x07Request')] if o<0 else []
  if o>=0:
   for r in rs:
    if r[0]!='E' or int(r[6])!=o:continue
    at,kind,ch,key,vel,output=map(int,r[1:]);messages.append((round(at/30),bytes([(0xb0 if kind else 0x90 if vel else 0x80)+ch-1,key,vel])))
  for at,msg in messages:data+=vlq(at-previous)+msg;previous=at
  data+=b'\0\xff\x2f\0';tracks.append(b'MTrk'+struct.pack('>I',len(data))+data)
 return b'MThd'+struct.pack('>IHHH',6,1,len(tracks),960)+b''.join(tracks)
def get(ref,name):
 z=zc[ref[7:]] if ref.startswith('custom_') else zipfile.ZipFile(out/(ref+'_RAW.zip'))
 return rows(z,name+'.csv')
pairs=[('01_Barry_static_fast',('xonly_current','s1-r0-c111-g0-m0'),('xonly_current','s1-r0-c11-g0-m0')),
 ('02_Williams_static_fast',('xonly_current','s3-r0-c111-g0-m0'),('xonly_current','s3-r0-c11-g0-m0')),
 ('03_Barry_v3_current',('v3','s1-r0-c6-g0-m0'),('current','s1-r0-c6-g0-m0')),
 ('04_Williams_v3_current',('v3','s3-r0-c6-g0-m0'),('current','s3-r0-c6-g0-m0')),
 ('05_Barry_reattacks_DIAGNOSTIC',('current','s1-r0-c6-g0-m0'),('lf_rearticulate','s1-r0-c6-g0-m0')),
 ('06_Williams_entry_off_DIAGNOSTIC',('current','s3-r0-c6-g0-m0'),('entry_off','s3-r0-c6-g0-m0')),
 ('07_Barry_pre15_current',('pre15','s1-r0-c6-g0-m0'),('current','s1-r0-c6-g0-m0')),
 ('08_CUSTOM_Williams_old_current',('custom_pre15','b3-r0-c1-g0'),('custom_current','b3-r0-c1-g0')),
 ('09_CUSTOM_Williams_beat_fourbars',('custom_current','b3-r0-c2-g0'),('custom_current','b3-r0-c2-g3'))]
readme='''STROMSCORE – Ursachenanalyse dynamische Spielbarkeit / 4.12.2026
Keine Produktänderung und keine neue musikalische Abnahme.

Alle Beispiele: tatsächliche Generatorausgabe, 64 Takte, 4/4, 100 BPM, D,
48 kHz, Seed0, Dichte100, Melodie/Legato/Motiv EIN, Hold/Fahrt/Aufbau AUS.
153,6 Sekunden. Direkte Sprünge/CUSTOM ab q17,5=10,5s, Rechteckfahrten
ab q16=9,6s. Neun getrennte Rollenspuren/Kanäle.
LF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9. Gleiche Patches für beide Seiten verwenden.
CC-Ausgabe bewusst AUS, damit Noten, Register und Artikulation getrennt hörbar
bleiben. Stich in diesen Kernrenderings Akkordmodus; bei Bedarf ST stummschalten.
Keine DAW-Instrumente und kein gerendertes Audio enthalten.

01/02: gleiche Anfangslage (.1/.8/.5). A bleibt dort, B fährt X zwischen
.1 und .9 hin und zurück, je vier Viertelnoten pro Strecke. Y=.8/Z=.5 konstant.
03/04: gleiche schnelle Eingaben, tatsächlicher 3.0-Kern versus aktueller Kern.
Hier Rechteck (.1/.25)→(.1/.9)→(.9/.9)→(.9/.25), vier Viertelnoten je Seite.
05: nur Diagnosekopie mit erneut angeschlagenen LF-Noten. Keine Korrekturfreigabe,
kein fertiger Lösungsvorschlag; vorgeschriebene Bindungen nicht pauschal lösen.
06: nur Diagnosekopie ohne zusätzliche Eintrittsstimmführung, bestehende
verfasste Voicings bleiben. Keine Rücknahme als Produktänderung.
07: gleiche Eingaben, vor/nach Auftrag15. Bewusst identische positive Referenz;
der jüngste CUSTOM-Patch erklärt diesen normalen Barry-Fall nicht.
08: gleiche rasche Wünsche zwischen tatsächlich aufgenommenen Williams-
Favoriten, vor/nach Auftrag15; vorher längere Warte-/Auslaufzeiten.
09: identische CUSTOM-Zielfolge, aber WECHSEL Schlag versus vierTakte.
In CUSTOM sind dies Zielregionenfolgen, keine interpolierten Stilparameter.

Dateien mit DIAGNOSTIC sind ausschließlich kontrollierte Mechanismenvergleiche.
Sie sind kein Testbuild und dürfen nicht als musikalisch fertige Reparatur
bewertet werden. SMF960PPQ aus Sample-Ereignissen, maximal0,5Tick Rundung.
'''
with zipfile.ZipFile(out/'MIDI_LISTENING.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('BITTE_LESEN.txt',readme)
 for label,a,b in pairs:
  request=15360 if '-c6-' in b[1] else 16800
  z.writestr(label+'_A.mid',midi(get(*a),request));z.writestr(label+'_B.mid',midi(get(*b),request))
(out/'MIDI_LISTENING.txt').write_text(readme)
supplement=[]
for ref in ('current','v3'):
 z=zipfile.ZipFile(out/('xonly_'+ref+'_RAW.zip'));data=json.loads((out/('xonly_'+ref+'_SUMMARY.json')).read_text())
 for x in data:
  ss=[r for r in rows(z,x['case']+'.csv') if r[0]=='S']
  supplement.append({**{k:x[k] for k in ('style','seed','scenario','unique_ids','unique_chords','unique_masks')},'reference':ref,
   'slot0':sum(r[7]=='0' for r in ss)/len(ss),'root0':sum(r[8]=='0' for r in ss)/len(ss)})
(out/'CONSTANT_INTENSITY.json').write_text(json.dumps(supplement,indent=2)+'\n')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
with PdfPages(out/'MUSICAL_EXAMPLES.pdf') as pdf:
 for label,a,b in pairs:
  fig,axs=plt.subplots(2,2,figsize=(11.7,8.3),sharex=True)
  for col,spec in enumerate((a,b)):
   rs=get(*spec);ss=[r for r in rs if r[0]=='S'];ns=notes(rs)
   axs[0,col].step([int(s[1])/48000 for s in ss],[int(s[7]) for s in ss],where='post',label='Akkordslot');axs[0,col].set_ylim(-.2,8.2)
   for i,s in enumerate(ss):
    if i and s[6]!=ss[i-1][6]:axs[0,col].axvline(int(s[1])/48000,color='orange',lw=.6,alpha=.6)
   for start,end,key,o,vel in ns:
    if o!=0:continue
    axs[1,col].plot([start/48000,end/48000],[key,key],color='royalblue',lw=1.5);axs[1,col].plot(start/48000,key,'o',color='royalblue',ms=2)
   marker=9.6 if '-c6-' in b[1] else 10.5
   for ax in axs[:,col]:ax.set_xlim(0,76.8);ax.axvline(marker,color='black',ls=':');ax.grid(alpha=.2)
   axs[0,col].set_title(('A ' if col==0 else 'B ')+spec[0]+' / '+spec[1]);axs[1,col].set_xlabel('Sekunden (erste32Takte)')
  axs[0,0].set_ylabel('Akkordslot / orange: Wendungswechsel');axs[1,0].set_ylabel('LF MIDI-Tonhöhe / Punkt: Anschlag')
  fig.suptitle(label);fig.tight_layout();pdf.savefig(fig);plt.close(fig)
print('History',[(x['reference'],x['exact_midi_equal'],x['cases']) for x in history]);print('CUSTOM cases',len(custom));print('Nine MIDI pairs and graphs written')
