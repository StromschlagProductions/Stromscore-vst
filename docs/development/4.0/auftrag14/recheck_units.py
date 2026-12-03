"""Five observational replay checks; existing baseline traces are required."""
import argparse, subprocess, csv, json, hashlib, tempfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('probe');p.add_argument('raw',type=Path);a=p.parse_args()
out=Path(__file__).resolve().parent/'validation/unit_recheck';out.mkdir(exist_ok=True)
checks=[]
with tempfile.TemporaryDirectory(prefix='transition14-units-') as temporary:
    for case,melody in ((6,False),(6,True),(7,False),(8,False),(9,False)):
        name=f'c{case:02}-g0'+('-melody' if melody else '')
        prefix=Path(temporary)/name
        subprocess.run([a.probe,str(case),'0',str(prefix),'480','0',str(int(melody))],check=True)
        baseline=(a.raw/(name+'-events.csv')).read_bytes()
        observed=Path(str(prefix)+'-events.csv').read_bytes()
        assert baseline==observed,name
        source=Path(str(prefix)+'-units.csv');(out/source.name).write_bytes(source.read_bytes())
        rows=list(csv.DictReader(source.open()))
        units=[(r['output'],int(r['unit_begin_tick'])/960,int(r['unit_end_tick'])/960) for r in rows if r['qualifies_for_wait']=='1']
        checks.append(dict(case=name,ordered_event_bytes_equal=True,sha256=hashlib.sha256(observed).hexdigest(),entered_units=units))
(out/'RESULT.json').write_text(json.dumps(checks,indent=2)+'\n')
print('5/5 observation replays have unchanged ordered events.')
