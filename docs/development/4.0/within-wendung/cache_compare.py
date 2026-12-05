"""Isolated cache correction against archived actual V9 production renders."""
from pathlib import Path
import sys,subprocess,csv,io,json,zipfile,collections,hashlib
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here.parent/'field-distribution'));from listening import events,midi,readback
exe=Path(sys.argv[1]);out=here/'results';out.mkdir(exist_ok=True)
def ledger(es):
 live={}
 for t,k,ch,n,v,o in es:
  if k:continue
  if v:assert (ch,n) not in live;live[ch,n]=o
  else:live.pop((ch,n))
 assert not live
archive=here.parent/'grid-response-audit/results/RAW.zip';spec=json.loads((archive.parent/'RESULTS.json').read_text())
rows=[];selected={}
with zipfile.ZipFile(archive) as old,zipfile.ZipFile(out/'CACHE_RAW.zip','w',zipfile.ZIP_DEFLATED) as dest:
 for case in spec['results']:
  style,seed,sc,bars,grid=(case[k] for k in ['style','seed','scenario','bars','grid']);name=f'style{style}-seed{seed}-sc{sc}-{bars}bars-grid{grid}.csv'
  before=old.read(name);after=subprocess.check_output([str(exe),*map(str,[style,seed,sc,bars,grid,0,3600])]);a,b=events(before),events(after);ledger(b)
  plain=subprocess.check_output([str(exe.parent/'plain'),*map(str,[style,seed,sc,bars,grid,0,3600])]);assert b==events(plain)
  same=a==b
  if style!=1 or sc==0:assert same,(name,'unaffected output changed')
  if style==1 and sc in [3,4,5,6,7,11] and grid==0:assert same,(name,'confined lower field changed')
  states=[r for r in csv.reader(io.StringIO(after.decode())) if r[0]=='S']
  if style==1:assert all(s[18]==s[19] for s in states),name
  delta=collections.Counter(tuple(x) for x in b);delta.subtract(tuple(x) for x in a);times=[e[0] for e,v in delta.items() if v]
  rows.append(dict(file=name,same=same,first_difference_q=None if not times else min(times)/28800,ledger_balanced=True,instrumentation_neutral=True))
  if not same:dest.writestr(name,after)
  if style==1 and seed==23 and sc==12 and bars==64:selected={'before':before,'after':after}
with zipfile.ZipFile(out/'CACHE_MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as z:
 for label,raw in selected.items():
  data=midi(raw);decoded,_=readback(data);assert sorted(decoded)==sorted((round(t/30),k,ch,n,v,o) for t,k,ch,n,v,o in events(raw));z.writestr(label+'.mid',data)
 z.writestr('BITTE_LESEN.txt','Isolierter Cachefix: V9 vor/nach 126155d. Seed23, 64 Takte, D/100 BPM/4-4, Z0, Dichte100, Auto/Follow, alle Stimmen, Motive, CC60-127. Exakt alte Diagonale 0/0 ->35/35 bis Viertelnote128, kein Szenenlimit. Kein neuer Wurf und keine manuell ergänzten Noten. In 0..20 % bleibt dieser Fall unverändert; die Auswahl der R01 außerhalb davon wird früher aktuell. Kanäle LF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9. Gleiche externen Patches verwenden.')
record={'commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'cases':rows,'equal':sum(x['same'] for x in rows),'changed':sum(not x['same'] for x in rows),'new_cache_matches_fresh_choice':True,'note_ledgers_balanced':True,'new_runtime_change':'XYZ cache key only'}
(out/'CACHE_RESULTS.json').write_text(json.dumps(record,indent=2)+'\n')
print('Cachefix:',len(rows),'cases;',record['equal'],'identical;',record['changed'],'changed; all ledgers and independent render checks passed')
for x in rows:
 if not x['same']:print(x['file'],x['first_difference_q'])
