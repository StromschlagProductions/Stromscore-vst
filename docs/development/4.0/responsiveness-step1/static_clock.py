"""Attribute every changed static control to the actual same-ID restart defect."""
import sys,subprocess,csv,io,json,zipfile,itertools
from pathlib import Path
here=Path(__file__).resolve().parent;out=here/'results'
before=zipfile.ZipFile(here.parent/'response-audit/results/current_RAW.zip');after=zipfile.ZipFile(out/'A_RAW.zip')
cases=[c for r in json.loads((out/'STATIC_REGRESSION.json').read_text()) if r['reference']=='A' for c in r['changed']]
results=[]
def rows(data):return list(csv.reader(io.StringIO(data.decode())))
def events(data):return [r for r in rows(data) if r[0]=='E']
with zipfile.ZipFile(out/'STATIC_CLOCK_RAW.zip','w',zipfile.ZIP_DEFLATED) as z:
    for case in cases:
        parts=case.split('-');style,seed,sc,grid,mode=[int(p[1:]) for p in parts]
        raw=subprocess.check_output([sys.argv[1],str(style),str(seed),str(sc),str(grid),str(mode),'64'])
        old=events(before.read(case+'.csv'));new=events(after.read(case+'.csv'))
        assert events(raw)==old,case
        restarts=[dict(tick=int(r[1]),quarter=int(r[1])/960,harmony=int(r[2])) for r in rows(raw) if r[0]=='D']
        a,b=next((a,b) for a,b in itertools.zip_longest(old,new) if a!=b)
        at=min(int(r[1]) for r in (a,b) if r)
        assert restarts and any(r['tick']*30<=at for r in restarts),(case,restarts,at)
        results.append(dict(case=case,baseline_logging_midi_neutral=True,restarts=restarts,
            first_midi_difference_seconds=at/48000,baseline_event=a,A_event=b))
        z.writestr(case+'.csv',raw)
(out/'STATIC_CLOCK.json').write_text(json.dumps(results,indent=2)+'\n')
print('All',len(results),'changed static cases traced to real baseline same-ID restarts')
