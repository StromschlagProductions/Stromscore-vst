"""Paired actual-processor checks. No filtering, sorting or MIDI tolerance."""
import argparse,subprocess,os,json,hashlib,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('baseline');p.add_argument('current');p.add_argument('output');p.add_argument('--field',required=True);p.add_argument('--repeats',type=int,default=3);p.add_argument('--reference',default='e7748438c');p.add_argument('--start-style',type=int,default=0);a=p.parse_args()
out=Path(a.output).resolve();out.mkdir(parents=True,exist_ok=True)
rows=json.loads((out/'RESULTS.json').read_text())['comparisons'] if a.start_style else [];exports=[]
def case(style,path,block,sr,bars,repeat):
    results=[];canonical=None
    for label,binary,record in [('4.1',a.baseline,False),('4.2-off',a.current,False),('4.2-rec',a.current,True)]:
        target=out/f'{style}-{path}-{block}-{sr}-{bars}-{repeat}-{label}.csv'
        env=dict(os.environ);env['STROMSCORE_RT_CUSTOM_FILE']=str(Path(a.field).resolve());env.pop('STROMSCORE_CAPTURE42',None)
        if record:env['STROMSCORE_CAPTURE42']='1'
        r=subprocess.run([binary,str(style),str(path),str(block),str(sr),str(bars),'23','.35',str(target)],env=env,capture_output=True,text=True,check=True)
        d=json.loads(r.stdout);data=target.read_bytes()
        if canonical is None:canonical=data
        assert data==canonical,(style,path,block,sr,bars,label,'ordered output differs')
        d.update(mode=label,ordered_bytes=len(data),ordered_sha256=hashlib.sha256(data).hexdigest());results.append(d)
        if label!='4.1':target.unlink()
        if record:
            midi=Path(str(target)+'.mid')
            assert midi.is_file() and midi.stat().st_size>22,'capture MIDI missing'
            if bars!=75:midi.unlink()
    rows.append({'style':style,'path':path,'block':block,'sr':sr,'bars':bars,'repeat':repeat,'all_ordered_bytes_equal':True,'results':results})
    (out/'RESULTS.json').write_text(json.dumps({'complete':False,'comparisons':rows},indent=2)+'\n')
    print('Exact:',style,path,block,sr,bars,repeat,flush=True)
for style in range(a.start_style,12):
    case(style,5,128,48000,8,0)
    for sr in (44100,48000):
        for block in (64,128):
            for repeat in range(a.repeats):case(style,0,block,sr,1,repeat)
case(4,6,128,48000,75,0)
(out/'RESULTS.json').write_text(json.dumps({'complete':True,'reference':a.reference,'all_ordered_bytes_equal':True,'comparisons':rows},indent=2)+'\n')

for style in range(12):
    for variant in range(3):
        canonical=None
        for label,binary in [('4.1',a.baseline),('4.2',a.current)]:
            target=out/f'export-{style}-{variant}-{label}.csv'
            env=dict(os.environ,STROMSCORE_RT_CUSTOM_FILE=str(Path(a.field).resolve()),STROMSCORE_EXPORT42=str(variant));env.pop('STROMSCORE_CAPTURE42',None)
            result=subprocess.run([binary,str(style),'0','128','48000','2','23','.35',str(target)],env=env,capture_output=True,text=True,check=True)
            data=target.read_bytes()
            if canonical is None:canonical=data
            assert data==canonical,('export',style,variant,'ordered musical bytes differ')
            if label=='4.2':target.unlink()
        exports.append(dict(style=style,variant=variant,ordered_sha256=hashlib.sha256(canonical).hexdigest(),events=json.loads(result.stdout)['export_events']))
(out/'EXPORT_RESULTS.json').write_text(json.dumps(dict(complete=True,all_ordered_bytes_equal=True,cases=exports),indent=2)+'\n')
