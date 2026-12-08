#!/usr/bin/env python3
"""Read actual production-exported Americana listening files; no synthesized evidence."""
from pathlib import Path
import sys,json,collections,zipfile,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'shore'));from audit import smf,DIR
root=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
records=[]
for p in sorted(root.glob('*.mid')):
 # The shared original-file decoder needs a relative-path root only for provenance.
 import audit
 saved=audit.DIR;audit.DIR=root
 try:r=smf(p)
 finally:audit.DIR=saved
 roles=[]
 for ch,name in enumerate(('LF','KF','LB','KB','AR','TU','ST','GS','HM')):
  ns=sorted(n for n in r['notes']if n[2]==ch);merged=[]
  for n in ns:
   if merged and n[0]<=merged[-1][1]:merged[-1][1]=max(merged[-1][1],n[1])
   else:merged.append(n[:2])
  gaps=[b[0]-a[1]for a,b in zip(merged,merged[1:])];roles.append(dict(role=name,notes=len(ns),active_ticks=sum(b-a for a,b in merged),longest_internal_pause=max(gaps,default=0),first_notes=ns[:16],physically_held_across_bar=[n for n in ns if n[0]//3840!=(n[1]-1)//3840][:16]))
 records.append(dict(file=p.name,sha256=r['sha256'],ppq=r['ppq'],note_ons=r['note_ons'],roles=roles));(out/p.name).write_bytes(p.read_bytes())
(out/'EVENT_SUMMARY.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(out/'AMERICANA_P1_LISTENING.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in sorted(out.iterdir()):
  if p.suffix=='.mid'or p.name in('HOERANLEITUNG.txt','EVENT_SUMMARY.json','MIDI_EXAMPLES.md'):z.write(p,p.name)
print(len(records),'actual exported SMF files; all balanced; total notes',sum(r['note_ons']for r in records))
