"""Additional non-beat grid controls, using the existing actual MIDI probe."""
import sys,subprocess,csv,io,zipfile,json,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent;out=here/'results'
before=zipfile.ZipFile(here.parent/'response-audit/results/current_RAW.zip')
cases={};results=[]
with zipfile.ZipFile(out/'GRID_CONTROL_RAW.zip','w',zipfile.ZIP_DEFLATED) as z:
    for style in (1,3):
        for seed in (0,7,23):
            for grid in (1,2,3):
                for sc in (3,4,103,104):
                    case=f's{style}-r{seed}-c{sc}-g{grid}-m0.csv'
                    data=subprocess.check_output([sys.argv[1],str(style),str(seed),str(sc),str(grid),'0','64'])
                    z.writestr(case,data);cases['AB',case]=data;cases['before',case]=before.read(case)
    for style in (1,3):
        for seed in (0,7,23):
            for grid in (1,2,3):
                for sc in (3,4):
                    case=f's{style}-r{seed}-c{sc}-g{grid}-m0.csv';control=case.replace(f'-c{sc}-',f'-c{sc+100}-')
                    for ref in ('before','AB'):
                        rs=list(csv.reader(io.StringIO(cases[ref,case].decode())))
                        cs=[r for r in csv.reader(io.StringIO(cases[ref,control].decode())) if r[0]=='S']
                        ss=[r for r in rs if r[0]=='S'];active=set();ons=[0]*9
                        for r in rs:
                            if r[0]!='E' or int(r[2]):continue
                            pair=int(r[3]),int(r[4])
                            if int(r[5]):assert pair not in active;active.add(pair);ons[int(r[6])]+=1
                            else:assert pair in active;active.remove(pair)
                        assert not active
                        def first(which):
                            return next(((int(s[1])-504000)/48000 for s,c in zip(ss,cs) if int(s[1])>=504000 and which(s)!=which(c)),None)
                        results.append(dict(case=case,reference=ref,first_causal_material_seconds=first(lambda r:r[6]),
                            first_causal_chord_seconds=first(lambda r:tuple(r[8:10])),
                            slot0=sum(r[7]=='0' for r in ss)/len(ss),note_ons=ons,ledger_balanced=True))
(out/'GRID_CONTROL.json').write_text(json.dumps(results,indent=2)+'\n')
print('Grid controls:',len(cases)//2,'new balanced renders;',len(results),'paired causal measurements')
