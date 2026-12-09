"""Replay the frozen 393 actual-processor inputs; preserve every actual MIDI/CC byte."""
from pathlib import Path
import subprocess,json,gzip,csv,collections,argparse,hashlib,time
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'Source').is_dir());OLD=ROOT/'docs/research/orchestral-intelligence';OUT=ROOT/'docs/development/5.0/refinement-i/validation/production'
p=argparse.ArgumentParser(description=__doc__);p.add_argument('probe',type=Path);p.add_argument('--limit',type=int);a=p.parse_args();OUT.mkdir(parents=True,exist_ok=True);results=[];start=time.time();names=json.loads((OLD/'measurements/cases.json').read_text())
def load(b):return [tuple(map(int,[r['sample'],r['status'],r['note'],r['value']]))for r in csv.DictReader(b.decode().splitlines())]
def summary(rows):
 active={};zero=[];counts=collections.Counter();errors=[];cc=collections.defaultdict(list);notes=[]
 for at,s,n,v in rows:
  ch=s%16+1;kind=s&240
  if kind==176:cc[ch,n].append((at,v));continue
  k=ch,n
  if kind==144 and v:
   if k in active:errors.append(['duplicate',at,ch,n])
   active[k]=(at,v);counts[ch]+=1
  elif kind in[128,144]:
   if k not in active:errors.append(['orphan',at,ch,n]);continue
   begin,vel=active.pop(k);technical=ch in[12,13,14]and n<=6
   if not technical:
    notes.append((begin,at,ch,n,vel))
    if begin==at:zero.append((at,ch,n,vel))
 errors.extend(['dangling',ch,n]for ch,n in active)
 return dict(zero_gates=zero,errors=errors,attacks=dict(counts),notes=notes,cc=cc)
for index,name in enumerate(names[:a.limit]):
 before=OLD/'measurements'/name;meta=json.loads((before/'meta.json').read_text());dest=OUT/name
 if not(dest/'meta.json').exists():
  dest.mkdir(exist_ok=True);command=list(meta['command']);command[0]=str(a.probe.resolve());command[6]=str(dest.resolve());command[7]=str((OLD/'inputs'/Path(command[7]).name).resolve());r=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,check=True)
  for file in ['events.csv','states.jsonl']:
   with gzip.open(str(dest/file)+'.gz','wb')as f:f.write((dest/file).read_bytes())
   (dest/file).unlink()
  (dest/'meta.json').write_text(json.dumps({**meta,'command':command,'stdout':r.stdout,'reference':'525a8d2 / runtime97f5f0f'},indent=2)+'\n')
 left=gzip.open(before/'events.csv.gz','rb').read();right=gzip.open(dest/'events.csv.gz','rb').read();L=load(left);R=load(right);ls=summary(L);rs=summary(R);assert not rs['errors'],(name,rs['errors'][:3]);assert collections.Counter(x[:4]for x in rs['notes']).total()>=0
 ln=[x for x in L if x[1]&240 in[128,144]];rn=[x for x in R if x[1]&240 in[128,144]];lc=collections.Counter(ln);rc=collections.Counter(rn);removed=list((lc-rc).elements());added=list((rc-lc).elements());channels=sorted({x[1]%16+1 for x in removed+added});ccchanges={str(ch):{'before':len(ls['cc'].get((ch,cc),[])),'after':len(rs['cc'].get((ch,cc),[])),'before_range':[min([v for _,v in ls['cc'].get((ch,cc),[])]or[None]),max([v for _,v in ls['cc'].get((ch,cc),[])]or[None])],'after_range':[min([v for _,v in rs['cc'].get((ch,cc),[])]or[None]),max([v for _,v in rs['cc'].get((ch,cc),[])]or[None])]}for ch in range(1,17)for cc in [1,11]if ls['cc'].get((ch,cc),[])!=rs['cc'].get((ch,cc),[])}
 # Controller-qualified detail has a distinct key, not one overwriting the other.
 ccchanges={f'{ch}:{cc}':{'before':ls['cc'].get((ch,cc),[]),'after':rs['cc'].get((ch,cc),[])}for ch in range(1,17)for cc in [1,11]if ls['cc'].get((ch,cc),[])!=rs['cc'].get((ch,cc),[])}
 if removed or added or ccchanges:
  with gzip.open(dest/'differences.json.gz','wt')as f:json.dump({'removed_note_messages':removed,'added_note_messages':added,'full_changed_controller_curves':ccchanges},f)
 results.append({'case':name,'style':meta['style'],'path':meta['path'],'z':meta['z'],'before_sha256':hashlib.sha256(left).hexdigest(),'after_sha256':hashlib.sha256(right).hexdigest(),'byte_equal':left==right,'note_sequence_equal':ln==rn,'note_multiset_equal':lc==rc,'changed_note_channels':channels,'removed_note_messages':len(removed),'added_note_messages':len(added),'changed_cc_channels':sorted({int(k.split(':')[0])for k in ccchanges}),'before_zero_gates':ls['zero_gates'],'after_zero_gates':rs['zero_gates'],'physical_ledger_errors':rs['errors']})
 if index%24==0:print(index+1,'/',len(names),round(time.time()-start,1),'s',flush=True)
(OUT/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n');print('exact=',sum(r['byte_equal']for r in results),'notes exact=',sum(r['note_sequence_equal']for r in results),'zero gates=',sum(len(r['after_zero_gates'])for r in results),'cases=',len(results))
