from pathlib import Path
import json,csv,sys,collections,re
root=Path(__file__).resolve().parents[2];types={t['value']:t['intervals']for t in json.load(open(root/'data/harmony/chord_types.json'))['types']}
# Explicit additional upper pedals are independent of the current chord mask.
# Parse the generated, validated bindings; columns begin harmony/source/bass-pedal/high-pedal.
licensed={}
for name in ['Shore','Xmas','Americana']:
 for h,source,pedal,high in re.findall(r'^\{(\d+),(\d+),(-?\d+),(-?\d+),', (root/'Source'/f'{name}Vocabulary.generated.h').read_text(),re.M):
  if int(high)>=0:licensed[int(h)]=(int(high)+2)%12
for folder in sys.argv[1:]:
 total=0;bad=0;authorized=0;examples=[]
 for stp in Path(folder).glob('*-state.csv'):
  if not any(stp.name.startswith('p'+str(p)+'-')for p in [8,9,11]):continue
  rows=list(csv.DictReader(stp.open()));ev=list(csv.DictReader(stp.with_name(stp.name.replace('-state','-events')).open()));i=0;active={}
  for s in rows:
   q=float(s['q'])
   while i<len(ev)and float(ev[i]['q'])<=q+1e-8:
    e=ev[i];i+=1
    if e['type']!='0'or e['out']!='0':continue
    note=int(e['note'])
    if int(e['velocity']):active[note]=(int(e['harmony']),float(e['q']))
    else:active.pop(note,None)
   pcs={(2+int(s['root'])+p)%12 for p in types[int(s['type'])]}
   for n,(h,at)in active.items():
    total+=1
    if n%12 not in pcs and h!=int(s['harmony']):
     if licensed.get(int(s['harmony']))==n%12:authorized+=1;continue
     bad+=1
     if len(examples)<20:examples.append(dict(file=stp.name,q=q,harmony=int(s['harmony']),slot=int(s['slot']),note=n,old_harmony=h,onset=at))
 print(folder,'checked LF snapshots',total,'foreign previous-context snapshots',bad,'examples',examples[:3])
 Path(folder,'OVERLAPS.json').write_text(json.dumps(dict(checked=total,old_context_foreign=bad,authorized_additional_pedal=authorized,examples=examples),indent=2))
