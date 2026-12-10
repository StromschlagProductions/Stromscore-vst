"""Resolve existing trace stacks and account for every archived physical zero gate."""
from pathlib import Path
import json,gzip,csv,subprocess,re,collections,difflib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-restfehler-4.1';A=R/'docs/development/4.1/musical-painter';W=Path('/workspace/work/null-gates-diagnostics');repro=json.loads((D/'evidence/REPRODUCTION.json').read_text());assert len(repro)==202 and all(x['notes_equal']for x in repro);targets=json.loads((A/'REMAINING_NULL_GATES.json').read_text());cases={x['id']:x for x in json.loads((A/'CASES.json').read_text())};byid={x['id']:x for x in repro};logs={};symbols={}
for r in targets:
 text=gzip.open(D/'evidence/traces'/(r['id']+'.log.gz'),'rt').read();records=[]
 for l in text.splitlines():
  if l.startswith('EVENT '):records.append(dict(kind='event',**{k:int(v)for k,v in re.findall(r'(\w+)=(-?\d+)',l)},pc=[]))
  elif l.startswith('PC '):records[-1]['pc'].append(l[3:])
  elif l.startswith('CLAIM '):records.append(dict(kind='claim',**{k:float(v)if'.'in v else int(v)for k,v in re.findall(r'(\w+)=(-?[\d.]+)',l)}))
  elif l.startswith('ATTEMPT '):records.append(dict(kind='attempt',**{k:int(v)for k,v in re.findall(r'(\w+)=(-?\d+)',l)}))
 logs[r['id']]=records
for variant in ['probe','probe-host']:
 addresses=sorted({a for id,rs in logs.items()if byid[id]['trace_binary']==variant for r in rs if r['kind']=='event'for a in r['pc']});out=subprocess.check_output(['addr2line','-C','-f','-e',str(W/variant),*addresses],text=True).splitlines();symbols[variant]={a:dict(function=out[2*i],location=out[2*i+1])for i,a in enumerate(addresses)}
(D/'evidence/SYMBOLS.json').write_text(json.dumps(symbols,indent=2)+'\n')
findings=[]
for target in targets:
 id=target['id'];c=cases[id];events=list(csv.DictReader(gzip.open(A/'validation/final/recordings'/id/'events.csv.gz','rt')));notes=[];active={};zero=[]
 for ix,r in enumerate(events):
  at,st,n,v=[int(r[k])for k in ['sample','status','note','value']];kind=st&240
  if kind not in[128,144]:continue
  ch=(st&15)+1;note=dict(index=ix,sample=at,channel=ch,note=n,velocity=v if kind==144 else 0);notes.append(note);key=ch,n
  if note['velocity']:active[key]=note
  elif key in active:
   attack=active.pop(key)
   if attack['sample']==at:zero.append((attack,note))
 expected=collections.Counter(tuple(x)for x in target['events']);actual=collections.Counter((a['sample'],a['channel'],a['note'],a['velocity'])for a,b in zero);assert expected==actual,(id,expected,actual)
 trace=logs[id];variant=byid[id]['trace_binary']
 for attack,off in zero:
  hits=[(i,r)for i,r in enumerate(trace)if r['kind']=='event'and all(r[k]==attack[k]for k in ['sample','channel','note','velocity'])];assert len(hits)==1,(id,attack,hits)
  onIndex,on=hits[0];offIndex,stop=next((i,r)for i,r in enumerate(trace[onIndex+1:],onIndex+1)if r['kind']=='event'and r['sample']==attack['sample']and r['channel']==attack['channel']and r['note']==attack['note']and r['velocity']==0)
  onStack=[symbols[variant][a]for a in on['pc']if symbols[variant][a]['function']!='??'];offStack=[symbols[variant][a]for a in stop['pc']if symbols[variant][a]['function']!='??'];before=[r for r in trace[:onIndex]if r['kind']=='attempt'and r['sample']==attack['sample']and r['out']==on['out']];claim=next(r for r in reversed(trace[:offIndex])if r['kind']=='claim'and r['sample']==attack['sample']and r['out']==stop['out']and r['note']==stop['note']);attempt=before[-1]if before else None
  originalOffs=[r for r in trace[:onIndex]if r['kind']=='event'and r['sample']==attack['sample']and r['out']==on['out']and r['velocity']==0]
  nextOn=next((r for r in notes if r['index']>off['index']and r['channel']==attack['channel']and r['velocity']>0),None)
  prevOn=next((r for r in reversed(notes)if r['index']<attack['index']and r['channel']==attack['channel']and r['velocity']>0),None)
  item=dict(case=id,profile=target['profile'],**attack,output=on['out'],role='GS'if on['out']==7 else'HM'if on['out']==8 else'OTHER',host_quarter=attack['sample']/(c['sr']*60/c['bpm']),on_stack=onStack,off_stack=offStack,attempt=attempt,claim=claim,retired_originals=originalOffs,previous_channel_on=prevOn,next_channel_on=nextOn,silence_until_next_on_samples=None if nextOn is None else nextOn['sample']-attack['sample'])
  spq=c['sr']*60/c['bpm'];elapsedQ=attack['sample']/spq;hostQ=elapsedQ;passed=0
  for part in c.get('sections',[]):
   duration=part['duration']
   if elapsedQ<passed+duration-1e-10:
    hostQ=part['hostQ']+(elapsedQ-passed if part.get('playing',True)else 0);break
   passed+=duration
  item['elapsed_quarters']=elapsedQ;item['host_quarter']=hostQ
  snapshots=[json.loads(line)for line in gzip.open(A/'validation/final/recordings'/id/'states.jsonl.gz','rt')]
  previous=next((x for x in reversed(snapshots)if x['sample']<=attack['sample']),None)
  if previous:item['actual_processor_snapshot']=dict(sample=previous['sample'],exact_at_zero_sample=previous['sample']==attack['sample'],host_q=previous['q'],harmony=previous['harmony'])
  item['type']='N01_DIALOGUE_RETIREMENT' if any('::render('in x['function']for x in offStack)else'N02_ACTIVITY_RETIREMENT'
  item['planned_remaining_ticks']=claim['end']-claim['now']
  item['on_path']=' > '.join(x['function'].split('(')[0].split('::')[-1]for x in onStack[1:5]);item['off_path']=' > '.join(x['function'].split('(')[0].split('::')[-1]for x in offStack[1:6]);findings.append(item)
(D/'FINDINGS.json').write_text(json.dumps(findings,indent=2)+'\n');groups=collections.Counter((x['on_path'],x['off_path'])for x in findings);print('all',len(findings),'roles',collections.Counter(x['role']for x in findings));print('groups:');[print(k,v)for k,v in groups.items()]
(D/'evidence/PATH_COUNTS.json').write_text(json.dumps([dict(on=a,off=b,count=n)for(a,b),n in groups.items()],indent=2)+'\n')
