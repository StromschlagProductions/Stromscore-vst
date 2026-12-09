"""Cause investigation on private exact 600748d header copies, not product mutations."""
from pathlib import Path
import subprocess,shutil,json,csv,gzip,collections
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());O=R/'docs/development/4.1/musical-painter/validation/old-zeros';O.mkdir(exist_ok=True,parents=True);W=Path('/workspace/work/painter-trace-600');W.mkdir(exist_ok=True)
for p in (R/'Source').glob('*.h'):(W/p.name).write_bytes(subprocess.check_output(['git','show',f'600748d:Source/{p.name}'],cwd=R))
p=W/'ScoreEngine.h';s=p.read_text();needle='''    void removeActive (int i, int offset, EventList& out)
    {
        const auto a = active[(size_t) i];''';assert needle in s
s=s.replace(needle,needle+'''\n        if(a.attack==dispatchIdentity){fprintf(stderr,"FRESH q=%g out=%d channel=%d note=%d velocity=%d end=%g\\n",currentPerformanceQuarter,a.out,a.channel,a.note,a.velocity,musicaltime::toQuarters(a.endTime));void* frames[18];int count=backtrace(frames,18);backtrace_symbols_fd(frames,count,2);}\n''');needle2="""    {
        if(favoriteSwitchAt""" # noteOn has this unique immediate guard in 4.x.
attack=s.index('    void noteOn (');opening=s.index('\n    {',attack)+len('\n    {')
s=s[:opening]+'''
        if(o==OutBassLong){fprintf(stderr,"LONG ATTACK q=%g note=%d velocity=%d end=%g\\n",currentPerformanceQuarter,note,velocity,musicaltime::toQuarters(endTime));void* frames[18];int count=backtrace(frames,18);backtrace_symbols_fd(frames,count,2);}
'''+s[opening:];p.write_text(s)
cmd=['g++','-std=c++17','-O0','-g1','-fno-inline','-rdynamic','-I'+str(W),str(R/'docs/development/4.1/musical-painter/tools/CoreTrace.cpp'),'-o',str(W/'probe')];subprocess.run(cmd,check=True)
A=Path('/workspace/work/stromscore-final/docs/research/base-orchestra-preservation');analysis=json.loads((A/'ANALYSIS.json').read_text());cases={c['id']:c for n in ['CASES.json','SUPPLEMENTAL_CASES.json','SPECIAL_CASES.json']for c in json.loads((A/n).read_text())};results=[]
for row in analysis:
 if not row['after_zeros']:continue
 c=cases[row['id']];cmd=[str(W/'probe'),str(c['style']),str(c['path']),str(c['bars']),str(c['z']),str(c['seed']),str(int(c.get('params',{}).get('melodie',1)))]
 if c.get('sections'):cmd+=[';'.join(','.join(map(str,[x['duration'],x['hostQ'],int(x.get('playing',True)),int(x['hold'])if'hold'in x else -1]))for x in c['sections'])]
 elif c['block']!=256:cmd+=[';'.join(map(str,[c['bars']*4,0,1,-1]))]
 if len(cmd)>7:cmd+=[str(c['block'])]
 with(O/(c['id']+'.csv')).open('w')as f,(O/(c['id']+'.log')).open('w')as log:subprocess.run(cmd,stdout=f,stderr=log,check=True)
 def notes(file):
  op=gzip.open if str(file).endswith('.gz')else open
  return collections.Counter(tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(op(file,'rt'))if int(r['status'])&240 in[128,144])
 before=notes(A/'measurements/600748d'/c['id']/'events.csv.gz');trace=notes(O/(c['id']+'.csv'));result=dict(id=c['id'],notes_equal_to_actual_processor=before==trace,removed=sum((before-trace).values()),added=sum((trace-before).values()),zeros=row['after_zeros'],command=cmd);results.append(result);print(result,flush=True)
 for ext in ['.csv','.log']:
  p=O/(c['id']+ext)
  with gzip.open(str(p)+'.gz','wb')as f:f.write(p.read_bytes())
  p.unlink()
(O/'REPRODUCTION.json').write_text(json.dumps(results,indent=2)+'\n')
