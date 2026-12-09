"""Offline-Ablationen im privaten Header-Fixture; verändert niemals Produktquellen.
Aus Repo-Wurzel: python3 docs/research/orchestral-intelligence/tools/run_causes.py /tmp/stromscore-audit-causes
Ergebnisse sind Ursachenexperimente, keine zulässigen musikalischen Produktänderungen.
"""
from pathlib import Path
import argparse,subprocess,hashlib,json,csv,collections
ROOT=Path(__file__).resolve().parents[4]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('destination',type=Path);p.add_argument('--prepare-only',action='store_true');a=p.parse_args();dest=a.destination.resolve()
if dest==ROOT or ROOT in dest.parents:raise SystemExit('Fixture muss außerhalb des Repositorys liegen')
dest.mkdir(parents=True,exist_ok=True);fixture=dest/'headers'
original=(ROOT/'Source/ScoreEngine.h').read_bytes();expected='e13cf5e1beb37c40eb814bb924f23494108bb0e90e2430e2862d5ee824f7594a'
if hashlib.sha256(original).hexdigest()!=expected:raise SystemExit('Abweichender Runtime-Stand: keine ungeprüfte Übertragung der Ablation')
subprocess.run(['python3',str(ROOT/'Tests/ExecutionFixtures.py'),str(fixture)],check=True)
f=fixture/'ScoreEngine.h';s=f.read_text()
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new,1)
replace('        const auto a = active[(size_t) i];','''        const auto a = active[(size_t) i];
#ifdef OI_TRACE
        if(a.attack==dispatchIdentity && currentPerformanceQuarter<40){fprintf(stderr,"fresh release q=%.8f output=%d note=%d end=%lld morph=%d field=%d\\n",currentPerformanceQuarter,int(a.out),int(a.note),(long long)a.endTime.value,int(musicalMorph.active),int(cur&&fieldAccompaniment(*cur)));void* frames[9];backtrace_symbols_fd(frames,backtrace(frames,9),2);}
#endif''')
replace('if(cur&&fieldAccompaniment(*cur)&&((o==OutPadShort&&cur->padPattern==PadAuto)', 'if(!OI_SWAP_OFF&&cur&&fieldAccompaniment(*cur)&&((o==OutPadShort&&cur->padPattern==PadAuto)')
needle='    void riss ('
start=s.index(needle);brace=s.index('{',start);s=s[:brace+1]+'\n        if(OI_RISS_OFF)return;'+s[brace+1:];f.write_text(s)
commands=[]
for variant,riss,swap in [('base',0,0),('noriss',1,0),('noswap',0,1)]:
 exe=dest/('cause-'+variant);cmd=['g++','-std=c++17','-O0','-g1','-rdynamic','-DOI_TRACE',f'-DOI_RISS_OFF={riss}',f'-DOI_SWAP_OFF={swap}','-I'+str(fixture),str(Path(__file__).with_name('CauseProbe.cpp')),'-o',str(exe)];commands.append(cmd)
 if a.prepare_only:continue
 subprocess.run(cmd,check=True)
 for style in [0,1]:
  with (dest/f'{style}-{variant}.csv').open('w')as out,(dest/f'{style}-{variant}.log').open('w')as log:subprocess.run([str(exe),str(style)],stdout=out,stderr=log,check=True)
 if variant=='base':
  with (dest/'0-nomorph.csv').open('w')as out,(dest/'0-nomorph.log').open('w')as log:subprocess.run([str(exe),'0','0'],stdout=out,stderr=log,check=True)
(dest/'BUILD.json').write_text(json.dumps({'source_sha256':expected,'commands':commands,'output_numbers':'zero-based Generator output tags; not one-based MIDI channels'},indent=2)+'\n')
if not a.prepare_only:
 results=[]
 for file in sorted(dest.glob('*.csv')):
  opened={};zero=collections.Counter();attacks=collections.Counter();times=collections.Counter()
  for row in csv.DictReader(file.open()):
   at,o,n,v=map(int,[row['sample'],row['output'],row['note'],row['velocity']]);key=o,n
   if v:opened[key]=at;attacks[o]+=1
   else:
    begin=opened.pop(key);zero[o]+=at==begin;times[o]+=(at-begin)/28800
  assert not opened
  results.append({'file':file.name,'zero':{k:v for k,v in zero.items()if v},'attacks':dict(attacks),'note_time_quarters':dict(times)})
 (dest/'SUMMARY.json').write_text(json.dumps(results,indent=2)+'\n')
assert hashlib.sha256((ROOT/'Source/ScoreEngine.h').read_bytes()).hexdigest()==expected
print('Private Diagnose vorbereitet; Produktquellen unverändert.',dest)
