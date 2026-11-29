"""Native automatic before/after audit; no forced sources. 100 BPM / 48 kHz."""
from pathlib import Path
import subprocess,json,itertools,collections,sys,csv,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs/research/jerry-goldsmith/P1_CORRECTION';OUT.mkdir(exist_ok=True)
before,after=map(Path,sys.argv[1:3]);roles=['LF','KF','LB','KB','AR','TU','ST','GS','HM']
def args(xyz,v,variety,bass_range,tu_range,voices,bars):return [6,13,voices,512,bars,0,v,0,1,0,4,4,0,0,0,2,0,100,0,0,*xyz,0,variety,0,-1,127,1,0,-2,24 if bass_range else -1,67,0,60 if tu_range else -1,84]
def render(binary,a):
 r=subprocess.run([str(binary),*map(str,a)],capture_output=True,text=True,check=True);notes=[];on=collections.Counter();active={};spans=collections.defaultdict(list);first={};played=collections.Counter();admitted=set();reasons=collections.Counter();bindings=collections.Counter()
 for line in r.stdout.splitlines():
  t,o,ch,n,v,k=map(int,line.split(','))
  if k:continue
  notes.append((t,o,ch,n,v))
  if v:
   assert(ch,n)not in active,(a,ch,n,t);active[ch,n]=(t,o);on[roles[o]]+=1;first.setdefault(roles[o],t)
  else:
   at,owner=active.pop((ch,n));spans[roles[owner]].append((at,t))
 assert not active
 for line in r.stderr.splitlines():
  f=line.split(',')
  if f[0]=='C'and int(f[4])in(2,3,5):
   if int(f[3]):played[f[3]]+=1
  if f[0]=='J':admitted.add(f[3])
  if f[0]=='B':bindings[','.join(f[2:])]+=1
  if f[0]=='T':
   _,t,id,enabled,route,reg,fixed,context,memory,stored,count=f
   if enabled=='0':reasons['role_inactive']+=1
   elif route=='0':reasons['route_collision']+=1
   elif reg=='0':reasons['whole_register_unavailable']+=1
   elif context=='0':reasons['source_context_duration_or_capability']+=1
   else:reasons['suitable_at_context']+=1
   if fixed=='1':reasons['suitable_at_old_fixed_time']+=1
   if memory=='1'and int(count)>1 and stored!=id and context=='1':reasons['other_multitone_blocked_by_old_memory_rule']+=1
 gates={}
 for role in roles:
  merged=[]
  for x,y in sorted(spans[role]):
   if merged and x<=merged[-1][1]:merged[-1][1]=max(y,merged[-1][1])
   else:merged.append([x,y])
  gates[role]=sum(y-x for x,y in merged)/(a[4]*115200)
 protected=[n for n in notes if n[1]not in(2,3,5)]
 return dict(note_ons=dict(on),gate=gates,first_quarters={k:v/28800 for k,v in first.items()},played=dict(played),admitted=sorted(admitted),rejections=dict(reasons),bass_states=dict(bindings),sha256=hashlib.sha256(r.stdout.encode()).hexdigest()),protected
if '--verify-order'in sys.argv:
 d=json.loads((OUT/'PRODUCTION.json').read_text());n=0
 for r in d['cases']:
  identical=r.get('other_role_order_identical',True)
  if not identical:
   ordered=[]
   for binary in(before,after):
    p=subprocess.run([str(binary),*map(str,r['args'])],capture_output=True,text=True,check=True)
    rows=[tuple(map(int,line.split(',')))for line in p.stdout.splitlines()]
    ordered.append([e for e in rows if e[5]!=0 or(e[1]not in(2,3,5)and e[4]>0)])
   identical=ordered[0]==ordered[1];n+=1
  r['protected_note_on_and_cc_order_identical']=identical
  assert identical,('unexpected protected note-on/CC reordering',r['args'])
 d['order_difference_kind']='Only ordering of simultaneous note-offs differs; protected note-ons and all CC retain exact order.'
 (OUT/'PRODUCTION.json').write_text(json.dumps(d,separators=(',',':'))+'\n');print('Verified simultaneous-off ordering cases',n,flush=True);sys.exit(0)
if '--refresh-after'in sys.argv:
 d=json.loads((OUT/'PRODUCTION.json').read_text());records=d['cases']
 for i,r in enumerate(records):
  r['after'],unused=render(after,r['args'])
  if i%250==0:print('Final after',i,len(records),flush=True)
 if not any(r['kind']=='dynamic'for r in records):
  for path,v,reg,voices in itertools.product((11,12),(1,3,9),(False,True),(0,3)):
   a=args((.4,.7,.6),v,.5,True,reg,voices,128);a[1]=path
   old,op=render(before,a);new,np=render(after,a);records.append(dict(kind='dynamic',args=a,before=old,after=new,other_role_notes_identical=sorted(op)==sorted(np)))
 d['cases']=records;d['reference']='6e49982';d['eligibility_sampling']='Read-only musical eligibility snapshots at scene start and every four bars; not a count of actual scheduler calls.'
 (OUT/'PRODUCTION.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
 with (OUT/'MIDI_COMPARISON.csv').open('w')as f:
  f.write('kind,x,y,z,variation,variety,bass_range_low,tu_range_low,voices,role,before_on,after_on,before_gate,after_gate,before_first_q,after_first_q\n')
  for r in records:
   a=r['args']
   for role in('LB','KB','TU'):
    vals=[r['kind'],*a[20:23],a[6],a[24],a[31],a[34],a[2],role,r['before']['note_ons'].get(role,0),r['after']['note_ons'].get(role,0),r['before']['gate'][role],r['after']['gate'][role],r['before']['first_quarters'].get(role,''),r['after']['first_quarters'].get(role,'')];f.write(','.join(map(str,vals))+'\n')
 print('Final musical cases',len(records),flush=True);sys.exit(0)
if '--verify-protected'in sys.argv:
 d=json.loads((OUT/'PRODUCTION.json').read_text());changes=[]
 for i,r in enumerate(d['cases']):
  a=r['args'];results=[]
  for binary in(before,after):
   p=subprocess.run([str(binary),*map(str,a)],capture_output=True,text=True,check=True)
   results.append([tuple(map(int,line.split(',')))for line in p.stdout.splitlines()if int(line.split(',')[5])!=0 or int(line.split(',')[1])not in(2,3,5)])
  r['other_role_order_identical']=results[0]==results[1]
  r['other_role_notes_identical']=sorted(results[0])==sorted(results[1])
  if not r['other_role_notes_identical']:changes.append(dict(case=i,args=a))
  for label,events in zip(('before','after'),results):r[label]['protected_note_sha256']=hashlib.sha256(json.dumps(sorted(events)).encode()).hexdigest()
  if i%500==0:print('Protected',i,len(d['cases']),flush=True)
 d['changed_protected']=changes;d['protected_comparison']='Exact sample/output/channel/pitch/velocity note-event multiset outside LB/KB/TU, plus every controller event; simultaneous ordering recorded separately.'
 (OUT/'PRODUCTION.json').write_text(json.dumps(d,separators=(',',':'))+'\n');print('Protected changes',len(changes),flush=True);sys.exit(0)
cases=[]
for xyz,v,variety,reg in itertools.product(itertools.product([0,.2,.5,1],[0,.05,.1,.15,.2,.25,.3],[0,.25,.6,1]),[1,3,9],[0,.5,1],[False,True]):cases.append(('bass',args(xyz,v,variety,reg,False,0,8)))
for xyz,v,reg,voices in itertools.product(itertools.product([0,.25,.5,.75,1],repeat=3),[1,3,9],[False,True],[0,3]):cases.append(('tupfer',args(xyz,v,.5,True,reg,voices,32)))
records=[];changed_protected=[]
for i,(kind,a)in enumerate(cases):
 old,op=render(before,a);new,np=render(after,a)
 if op!=np:changed_protected.append(dict(case=i,args=a))
 records.append(dict(kind=kind,args=a,before=old,after=new,other_role_notes_identical=op==np))
 if i%250==0:print(i,len(cases),flush=True)
(OUT/'PRODUCTION.json').write_text(json.dumps(dict(reference='6e49982',cases=records,changed_protected=changed_protected),separators=(',',':'))+'\n')
with (OUT/'MIDI_COMPARISON.csv').open('w')as f:
 f.write('kind,x,y,z,variation,variety,bass_range,tu_range,voices,role,before_on,after_on,before_gate,after_gate,before_first_q,after_first_q\n')
 for r in records:
  a=r['args']
  for role in('LB','KB','TU'):
   vals=[r['kind'],*a[20:23],a[6],a[24],a[31],a[34],a[2],role,r['before']['note_ons'].get(role,0),r['after']['note_ons'].get(role,0),r['before']['gate'][role],r['after']['gate'][role],r['before']['first_quarters'].get(role,''),r['after']['first_quarters'].get(role,'')];f.write(','.join(map(str,vals))+'\n')
print('Cases',len(records),'protected changes',len(changed_protected),flush=True)
