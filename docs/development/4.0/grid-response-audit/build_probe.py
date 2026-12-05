"""Compile an observation-only V9 fixture. Does not edit production Source/data."""
from pathlib import Path
import subprocess,sys,json,hashlib
here=Path(__file__).resolve().parent;repo=here.parents[3];work=Path(sys.argv[1]);work.mkdir(exist_ok=True,parents=True)
subprocess.run([sys.executable,str(repo/'Tests/ExecutionFixtures.py'),str(work/'headers')],check=True)
s=(work/'headers/ScoreEngine.h').read_text();plain=s
needle='''        if (weight (wendungAt (genre, current,lastProfile), s) >= movementRetention(s) * bestWeight (s)) return false;'''
assert s.count(needle)==1
s=s.replace(needle,'''        std::cout<<"G,"<<time.value<<','<<s.x<<','<<s.y<<','<<s.z<<','<<int(W().id)<<','<<p.chordIdx<<','<<weight(W(),s)/bestWeight(s)<<','<<movementRetention(s)<<','<<liveMovement;
        if (weight (wendungAt (genre, current,lastProfile), s) >= movementRetention(s) * bestWeight (s)) {std::cout<<",keep,0\\n";return false;}''')
s=s.replace('''        const int chosen=interpretationPick(s,k*7+3);''','''        const int chosen=interpretationPick(s,k*7+3);
        std::cout<<",select,"<<int(wendungAt(genre,chosen,lastProfile).id)<<'\\n';''')
needle='''        wendungTime = phraseBegin(phrase);
        if(interpretation.valid''';assert s.count(needle)==1
s=s.replace(needle,'''        wendungTime = phraseBegin(phrase);
        std::cout<<"P,"<<wendungTime.value<<','<<(previous<0?-1:int(wendungAt(genre,previous,lastProfile).id))<<','<<int(W().id)<<'\\n';
        if(interpretation.valid''')
(work/'headers/ScoreEngine.h').write_text('#include <iostream>\n'+s)
cmd=['/usr/bin/c++','-std=c++17','-O2','-I'+str(work/'headers'),str(here/'probe.cpp'),'-o',str(work/'probe')]
subprocess.run(cmd,check=True)
(work/'headers/ScoreEngine.h').write_text(plain)
subprocess.run(cmd[:-1]+[str(work/'plain'),'-DRESPONSE_AUDIT_PLAIN'],check=True)
meta={x:subprocess.check_output(['git','rev-parse',f'HEAD:{x}'],cwd=repo,text=True).strip() for x in ['Source','data']}
meta['head']=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip();meta['instrumentation']='Logging only in copied header; plain fixture compiled from unmodified friend-only header.'
(work/'provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(work/'probe')
