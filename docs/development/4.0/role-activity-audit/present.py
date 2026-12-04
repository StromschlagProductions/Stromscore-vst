"""Summarize measured physical activity and export real event streams as SMF."""
import csv,io,gzip,json,zipfile,struct,statistics,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent;out=here/'results';names=['Neutral','Barry','Herrmann','Williams','Morricone','Carpenter','Goldsmith','Pop/Rock']
def load(name):return {r['case']:r for r in json.load(gzip.open(out/(name+'_ACTIVITY.json.gz'),'rt'))}
def role(row,name):return next(r for r in row['roles'] if r['role']==name)
fixed=load('FIXED_NORMAL');before={r['case']:r for r in json.load(gzip.open(out/'e407_activity.json.gz','rt'))}
summary={'normal':[],'user_pair':[],'static_equal':[]}
for style in range(8):
 values={}
 for r in ('Harmonie','Bass','AR','GS','HM'):
  values[r]={v:statistics.median(role(data[f's{style}-r{seed}-c6-g0-m0.csv'],r)['gate'] for seed in (0,7,23)) for v,data in [('e407',before),('corrected',fixed)]}
 summary['normal'].append(dict(style=names[style],fast_rectangle=values))
with zipfile.ZipFile(out/'NORMAL_E407_RAW.zip') as a,zipfile.ZipFile(out/'FIXED_NORMAL_RAW.zip') as b:
 for style in range(8):
  case=f's{style}-r0-c0-g0-m0.csv'
  events=lambda data:[r for r in csv.reader(io.StringIO(data.decode())) if r[0]=='E']
  summary['static_equal'].append(dict(style=names[style],equal=events(a.read(case))==events(b.read(case))))
for version in ('current','held','fixed','pre15','v08'):
 for case,row in load('USER_PAIR_'+version).items():
  if case.startswith(('s1-g0-seed0-z0.85','s2-g0-seed0','s3-g0-seed0','s8-g0-seed0')):
   summary['user_pair'].append(dict(version=version,case=case,adoptions=row['adoptions'],roles={r:role(row,r) for r in ('Harmonie','Bass','AR','GS','HM')}))
(out/'COMPARISONS.json').write_text(json.dumps(summary,indent=2)+'\n')
text='| Stil | Harmonie alt / neu | Bass alt / neu | AR alt / neu | GS alt / neu | HM alt / neu |\n|---|---:|---:|---:|---:|---:|\n'
for row in summary['normal']:
 text+='| '+row['style']+' | '+' | '.join(' / '.join(f'{100*v:.1f} %' for v in x.values()) for x in row['fast_rectangle'].values())+' |\n'
(out/'NORMAL_GATE_TABLE.md').write_text(text)
def vlq(n):
 assert n>=0;result=[n&127];n>>=7
 while n:result.insert(0,(n&127)|128);n>>=7
 return bytes(result)
def midi(data):
 rows=list(csv.reader(io.StringIO(data.decode())));tracks=[]
 for output,name in enumerate(['LF','KF','LB','KB','AR','TU','ST','GS','HM']):
  name=name.encode();body=b'\0\xff\x03'+vlq(len(name))+name;previous=0
  if output==0:body+=b'\0\xff\x51\x03\x09\x27\xc0\0\xff\x58\x04\x04\x02\x18\x08'
  for r in rows:
   if r[0]!='E' or int(r[6])!=output:continue
   at,kind,ch,key,vel,o=map(int,r[1:]);tick=round(at/30);body+=vlq(tick-previous)+bytes([(0xb0 if kind else 0x90 if vel else 0x80)+ch-1,key,vel]);previous=tick
  body+=b'\0\xff\x2f\0';tracks.append(b'MTrk'+struct.pack('>I',len(body))+body)
 return b'MThd'+struct.pack('>IHHH',6,1,9,960)+b''.join(tracks)
readme='''STROMSCORE – Rollenübergaben / 4.12.2026\n\nTatsächliche Generatorausgabe, keine erfundenen Reparaturnoten.\n4/4, D, 100 BPM, 960 PPQ, neun getrennte MIDI-Kanäle/Rollen:\nLF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9. Gleiche Patches und Pegel je Paar.\nA=e407a07, B=gezielte Korrekturen dieses Arbeitsbranches.\n01/02: 64 Takte, schnelle Rechteckfahrt, ohne CC; Stich tonal.\n03/04: 32 Takte, echte automatisch gespielte Aufnahmen der vom Anwender\ngenannten Harmonien; CC1/11 EIN, 60–127, Stich fester Trigger.\n03: JG-H-065 → JW-H14, Wunsch bei q17,5=10,5s, Übernahme q18=10,8s.\n04: fortlaufende Bewegung zwischen denselben beiden Zielregionen, vier\nViertelnoten je Strecke, Wechselraster vier Takte.\nDiese Aufnahmen sind eine Rekonstruktion; die originale Anwenderpalette\nmit ihren gespeicherten Rhythmus-/Motivreferenzen liegt nicht vor.\nBei 03 besonders LF an der Übernahme abhören. Der kurze Williams-Bass\nist in dieser konkreten gespeicherten Interpretation eine rhythmische Figur.\nPausen von AR/GS während der HM-Phrase sind kein automatischer Fehler.\nDie MIDI-Dateien enthalten CC-Automation, jedoch keine Instrumente/Audio.\nDie musikalische Bewertung erfolgt durch den Anwender; mehr Gate-Zeit\nist kein Qualitätsziel. Offizielles Release 4.0 bleibt unverändert.\n'''
examples=[('01_Barry_Rechteck','NORMAL_E407','FIXED_NORMAL','s1-r0-c6-g0-m0.csv'),('02_Williams_Rechteck','NORMAL_E407','FIXED_NORMAL','s3-r0-c6-g0-m0.csv'),('03_CUSTOM_Goldsmith_Williams','USER_PAIR_current','USER_PAIR_fixed','s1-g0-seed0-z0.85-cc1-bars32-detail1-controls0.csv'),('04_CUSTOM_langes_Wechselraster','USER_PAIR_current','USER_PAIR_fixed','s3-g3-seed0-z0.85-cc1-bars32-detail1-controls0.csv')]
# The explicit long-grid single transition is present in the common matrix;
# use it rather than silently synthesizing an unmeasured continuous case.
examples[-1]=('04_CUSTOM_langes_Wechselraster','USER_PAIR_current','USER_PAIR_fixed','s1-g3-seed0-z0.85-cc1-bars32-detail1-controls0.csv')
readme=readme.replace('fortlaufende Bewegung zwischen denselben beiden Zielregionen, vier\nViertelnoten je Strecke, Wechselraster vier Takte.','derselbe einzelne Zielwechsel, aber Wechselraster vier Takte;\nÜbernahme bei q32=19,2s. Die Begleitung bleibt bis dahin gültig.')
with zipfile.ZipFile(out/'MIDI_LISTENING.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('BITTE_LESEN.txt',readme)
 for title,left,right,case in examples:
  for side,archive in [('A',left),('B',right)]:
   with zipfile.ZipFile(out/(archive+'_RAW.zip')) as source:z.writestr(title+'_'+side+'.mid',midi(source.read(case)))
(out/'MIDI_LISTENING.txt').write_text(readme)
print(text);print('Static equal:',summary['static_equal'])
