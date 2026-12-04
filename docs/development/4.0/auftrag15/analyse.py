"""Analyse actual production MIDI/claims, never acoustic quality. All time units explicit."""
import argparse,csv,json,hashlib,statistics,bisect,itertools,struct,zipfile,gzip,io,fnmatch
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('raw',type=Path);p.add_argument('output',type=Path);p.add_argument('--reference-zip',type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
additional=a.raw
if a.reference_zip:
 archive=zipfile.ZipFile(a.reference_zip)
 class TracePath:
  def __init__(self,name):self.name=name
  def __lt__(self,other):return self.name<other.name
  def read_bytes(self):return (additional/self.name).read_bytes() if (additional/self.name).exists() else archive.read(self.name)
  def open(self):return io.StringIO(self.read_bytes().decode())
 class TraceRoot:
  def __truediv__(self,name):return TracePath(name)
  def glob(self,pattern):return [TracePath(n) for n in sorted(set(archive.namelist())|{p.name for p in additional.glob('*.csv')}) if fnmatch.fnmatch(n,pattern)]
 a.raw=TraceRoot()
roles=['LF','KF','LB','KB','AR','TU','ST','GS','HM'];grids=['Schlag','Takt','2 Takte','4 Takte'];names=['Normal Neutral klein','Normal Neutral Kontrast','Normal Dark Synth LB/KB','Normal Williams ruhig/bewegt','Normal Pop-Rock','Normal Morricone dunkel/hell','CUSTOM Barry/Herrmann','CUSTOM Williams/Goldsmith','CUSTOM Fläche/Dark Synth','CUSTOM Drama/Ruhe','CUSTOM identische Identität','CUSTOM schnelle Richtungswechsel','CUSTOM Harmonie halten','CUSTOM Rücknahme vor Eintritt','Normal Goldsmith','Normal Barry','Normal Herrmann','CUSTOM drei Regionen','CUSTOM tatsächlich gehaltene Fläche/Dark Synth']
root=Path(__file__).resolve().parents[4];catalog={int(t['id']):t for t in json.loads((root/'data/harmony/catalog.json').read_text())['templates']};types={t['value']:t for t in json.loads((root/'data/harmony/chord_types.json').read_text())['types']}
def read(path):return [{k:int(v) if k not in ('x','y','z') else float(v) for k,v in row.items()} for row in csv.DictReader(path.open())]
def before(rows,t):
 i=bisect.bisect_left([r['sample'] for r in rows],t)-1;return rows[max(0,i)]
def noteName(n):return ['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'][n%12]+str(n//12-1)
def vlq(n):
 out=[n&127];n>>=7
 while n:out.insert(0,(n&127)|128);n>>=7
 return bytes(out)
def midi(path,events,req):
 tracks=[]
 markers=[(0,b'\xff\x51\x03\x09\x27\xc0'),(0,b'\xff\x58\x04\x04\x02\x18\x08')]
 for r in req:
  label=f'Request {r["index"]}'.encode();markers.append((round(r['sample']/30),b'\xff\x06'+vlq(len(label))+label))
 for o in range(-1,9):
  rows=markers if o<0 else [(round(e['sample']/30),bytes([(0xb0 if e['type'] else 0x90 if e['value'] else 0x80)+e['channel']-1,e['note'],e['value']])) for e in events if e['output']==o]
  tag=('Production transitions / Auftrag15' if o<0 else roles[o]).encode();data=b'\0\xff\x03'+vlq(len(tag))+tag;prev=0
  for tick,msg in sorted(enumerate(rows),key=lambda x:(x[1][0],x[0])):
   at,message=msg;data+=vlq(at-prev)+message;prev=at
  data+=b'\0\xff\x2f\0';tracks.append(b'MTrk'+struct.pack('>I',len(data))+data)
 path.write_bytes(b'MThd'+struct.pack('>IHHH',6,1,len(tracks),960)+b''.join(tracks))
summary=[];examples={};(a.output/'midi').mkdir(exist_ok=True)
for path in sorted(a.raw.glob('*-events.csv')):
 name=path.name[:-11];case=int(name[1:3]);grid=int(name[5]);events=read(path);states=read(a.raw/(name+'-states.csv'));requests=read(a.raw/(name+'-requests.csv'));claims=read(a.raw/(name+'-claims.csv'))
 intervals=[];active={};unmatched=[];duplicate=[]
 for e in events:
  if e['type']:continue
  key=e['channel'],e['note']
  if e['value']:
   if key in active:duplicate.append(e)
   active[key]=e
  else:
   if key not in active:unmatched.append(e);continue
   old=active.pop(key);intervals.append(dict(start=old['sample'],end=e['sample'],channel=e['channel'],note=e['note'],output=old['output'],velocity=old['value']))
 assert not active and not duplicate and not unmatched,(name,'MIDI ledger',len(active),len(duplicate),len(unmatched))
 custom=case in range(6,14) or case in (17,18);record=dict(case=name,label=names[case],grid=grids[grid],bars=24,bpm=100,ppq=960,custom=custom,note_ons=len(intervals),events=len(events),midi_ledger_balanced=True,event_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),requests=[])
 for i,r in enumerate(requests):
  at=r['sample'];old=before(states,at);end=requests[i+1]['sample'] if i+1<len(requests) else 24*115200
  oldid=old['custom_id'] if custom else old['harmony'];target=r['custom_id'] if custom else None
  kind='custom_id' if custom else 'harmony';same=custom and oldid==target
  adopt=next((x for x in states if at<=x['sample']<end and (x[kind]==target if custom else x[kind]!=oldid)),None)
  if same:adopt=None
  row=dict(sample=at,tick=at/30,quarter=at/28800,requested_identity=target,old_identity=oldid,old_harmony=old['harmony'],old_harmony_name=catalog.get(old['harmony'],{}).get('name'),status='already_current' if same else 'adopted' if adopt else 'superseded_or_no_new_harmony' if i+1<len(requests) else 'not_adopted_in_excerpt',observation='CUSTOM committed identity' if custom else 'first subsequent harmony change, not proof of causal request adoption')
  pending=next((x for x in states if at<=x['sample']<end and x['pending_tick']>=0),None)
  row['first_pending_tick']=pending['pending_tick'] if pending else None
  span=[28800,115200,230400,460800][grid];deadline=(at//span+1)*span;row['next_requested_grid_sample']=deadline
  if adopt:
   tau=adopt['sample'];row.update(adopt_sample=tau,adopt_tick=tau/30,delay_quarters=(tau-at)/28800,delay_seconds=(tau-at)/48000,exceeds_next_grid=tau>deadline,new_harmony=adopt['harmony'],new_harmony_name=catalog.get(adopt['harmony'],{}).get('name'),new_root=adopt['root'],new_type=types[adopt['chord_type']]['id'],old_root=old['root'],old_type=types[old['chord_type']]['id'])
   pre=[n for n in intervals if n['start']<tau<=n['end']];post=[n for n in intervals if n['start']<=tau<n['end']];newons=[e for e in events if e['sample']==tau and e['type']==0 and e['value']];offs={(e['channel'],e['note']) for e in events if e['sample']==tau and e['type']==0 and not e['value']};ons={(e['channel'],e['note']) for e in newons}
   row['before_lf']=[n['note'] for n in pre if n['output']==0];row['after_lf']=[n['note'] for n in post if n['output']==0];row['lf_common_keys']=sorted(set(row['before_lf'])&set(row['after_lf']));row['lf_common_pcs']=sorted({n%12 for n in row['before_lf']}&{n%12 for n in row['after_lf']})
   row['held_keys']=[dict(output=roles[n['output']],note=n['note']) for n in pre if n['end']>tau];row['reattacked_keys']=[dict(channel=ch,note=n) for ch,n in sorted(offs&ons)];row['simultaneous_on_roles']=sorted({roles[e['output']] for e in newons});row['before_bass']=[n['note'] for n in pre if n['output'] in(2,3)];row['after_bass']=[n['note'] for n in post if n['output'] in(2,3)]
   oldclaims=before(claims,tau)['sample'] if claims else 0
   row['ended_before_claim_deadline']=[dict(output=roles[n['output']],note=n['note'],nominal_remaining_quarters=(n['end_tick']-tau/30)/960,pedal=bool(n['pedal']),layer=bool(n['layer'])) for n in claims if n['sample']==oldclaims and (n['channel'],n['note']) in offs and n['end_tick']>tau/30+1]
   last=before(states,tau);row['previous_sequence_phases']=[dict(output=roles[[3,4,7][j]],id=last[f'seq{j}'],cycle_quarters=last[f'cycle{j}']/960,phase_quarters=((tau/30-last[f'origin{j}'])%last[f'cycle{j}'])/960) for j in range(3) if last[f'seq{j}'] and last[f'cycle{j}']]
   row['first_target_attacks']={}
   for o in range(9):
    own=[e for e in events if e['type']==0 and e['value'] and e['output']==o and tau<=e['sample']<min(end,tau+8*28800)]
    row['first_target_attacks'][roles[o]]=[dict(quarter=round((e['sample']-tau)/28800,5),note=e['note'],name=noteName(e['note']),velocity=e['value']) for e in own[:8]]
   row['window_notes']=[dict(n,relative_start_quarters=(n['start']-tau)/28800,relative_end_quarters=(n['end']-tau)/28800,name=noteName(n['note'])) for n in intervals if n['start']<tau+4*28800 and n['end']>tau-4*28800]
  record['requests'].append(row)
 summary.append(record)
 if grid==0 and name in [f'c{i:02}-g0' for i in(0,1,2,5,6,7,8,9,10,11,12,13,17)] or name in ('c06-g3','c02-g3','c17-g3','c18-g0','c18-g3') or name.endswith(('melody','swing')):
  midi(a.output/'midi'/(name+'.mid'),events,requests);examples[name]=dict(events=events,states=states,intervals=intervals,requests=requests)
(a.output/'SUMMARY.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
(a.output/'NOTE_EXAMPLES.json').write_text(json.dumps({x['case']:x['requests'] for x in summary if x['case'] in examples},indent=2,ensure_ascii=False)+'\n')
compact=[]
for x in summary:
 if x['case'].count('-')!=1:continue
 r=x['requests'][0];compact.append(dict(case=x['case'],label=x['label'],grid=x['grid'],delay_seconds=r.get('delay_seconds'),adopt_quarter=r.get('adopt_tick',0)/960 if 'adopt_tick' in r else None,status=r['status'],old=r['old_harmony_name'],new=r.get('new_harmony_name'),lf_before=r.get('before_lf'),lf_after=r.get('after_lf'),held=len(r.get('held_keys',[])),reattacks=len(r.get('reattacked_keys',[])),premature_gates=len(r.get('ended_before_claim_deadline',[]))))
(a.output/'METRICS.json').write_text(json.dumps(compact,indent=2,ensure_ascii=False)+'\n')
# Complete raw evidence compressed, independent of temporary directories.
with zipfile.ZipFile(a.output/('ADDITIONAL_RAW.zip' if a.reference_zip else 'RAW_TRACES.zip'),'w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(additional.glob('*.csv')):z.write(f,f.name)
print('Analysed',len(summary),'renders, all physical ledgers balanced; wrote metrics, MIDI and compressed raw traces.')
for row in compact:
 if row['grid']=='Schlag':print(row['case'],row['label'],row['delay_seconds'],'held',row['held'],'reattacks',row['reattacks'],'shortened',row['premature_gates'])
