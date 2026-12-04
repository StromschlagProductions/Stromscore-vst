"""Reproduce isolated expected contract failures against the original e407a07."""
from pathlib import Path
import subprocess,argparse,json
here=Path(__file__).resolve().parent;repo=here.parents[3]
p=argparse.ArgumentParser();p.add_argument('scratch',type=Path);a=p.parse_args();a.scratch.mkdir(parents=True,exist_ok=True)
subprocess.run(['python3',str(here/'prepare.py'),'e407a07',str(a.scratch)],check=True)
s=(repo/'Tests/RoleReentryTests.cpp').read_text();s=s[:s.index('int main(){NoDenormals')]+'''int main(int argc,char** argv){if(argc!=2)return 2;switch(argv[1][0]){case 's':sameHarmonyNewCarrier();break;case 'p':profileEntry();break;case 'w':pendingAccompaniment();break;case 'u':unchangedCarrier();break;}return 0;}\n'''
source=a.scratch/'BaselineContracts.cpp';source.write_text(s);binary=a.scratch/'baseline-contracts'
subprocess.run(['c++','-std=c++17','-O0','-I'+str(a.scratch),'-I'+str(repo/'Tests'),str(source),'-o',str(binary)],check=True)
rows=[]
for case in ('same-harmony','profile-entry','waiting-accompaniment','unchanged-carrier'):
 r=subprocess.run([str(binary),case],capture_output=True,text=True);rows.append(dict(case=case,baseline_exit=r.returncode,output=r.stdout+r.stderr))
 assert (r.returncode==0)==(case=='unchanged-carrier'),(case,r.returncode)
(here/'results/BASELINE_CONTRACTS.json').write_text(json.dumps(rows,indent=2)+'\n')
print('Three expected baseline failures, unchanged-carrier control passed')
