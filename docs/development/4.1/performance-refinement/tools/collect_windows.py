from pathlib import Path
import subprocess,json,gzip
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/performance-refinement';W=Path('/workspace/work/refinement-windows-download');W.mkdir(exist_ok=True);repo='StromschlagProductions/Stromscore-vst';run='48502840785'
with(W/'watch.log').open('w')as f:subprocess.run(['gh','run','watch',run,'--repo',repo,'--exit-status','--interval','30'],stdout=f,stderr=f,check=True)
for name,folder in [('Stromscore-4.1-Testbuild-Windows','testbuild'),('Stromscore-4.0-DEV-Targeted-Checks','checks'),('Stromscore-pluginval-logs','pluginval')]:
 r=subprocess.run(['gh','run','download',run,'--repo',repo,'--name',name,'--dir',str(W/folder)],capture_output=True)
 if r.returncode:raise SystemExit('CLI artifact transfer unavailable in this network. Use GitHub download_workflow_artifact; do not print temporary signed redirect URLs. Build/test status is independent.')
 print('downloaded',name,flush=True)
for endpoint,file in [(f'repos/{repo}/actions/runs/{run}','WINDOWS_RUN.json'),(f'repos/{repo}/actions/runs/{run}/jobs','WINDOWS_JOBS.json'),(f'repos/{repo}/actions/runs/{run}/artifacts','WINDOWS_ARTIFACTS.json')]:
 (D/'evidence'/file).write_bytes(subprocess.check_output(['gh','api',endpoint]))
r=subprocess.run(['gh','run','view',run,'--repo',repo,'--log'],capture_output=True)
if r.returncode:raise SystemExit('CLI log transfer unavailable; use GitHub fetch_workflow_job_logs without exposing redirect URLs.')
log=r.stdout
with gzip.open(D/'evidence/WINDOWS_RUN.log.gz','wb')as f:f.write(log)
print('collected successful native validation',flush=True)
