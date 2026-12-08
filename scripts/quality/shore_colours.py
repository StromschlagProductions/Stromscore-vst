"""Prepared U03 third-colour examples from the four canonical UNRUHE studies.
No U05 extra voice is replaced, lowered or invented to fit the frame contract.
"""
import copy
THIRDS={'H22':{1:-1,5:-1},'H36':{1:-1},'H18':{1:-1},'H08':{1:1,2:1,3:1}}
def frames(h):
 if h['id']not in THIRDS:return []
 result=[]
 for all_chords in [False,True]:
  cs=copy.deepcopy(h['akkorde'])
  for ordinal,(i,d)in enumerate(THIRDS[h['id']].items()):
   if ordinal and not all_chords:break
   c=cs[i];old=(c['grundton']+(4 if d<0 else 3))%12
   c['tonklassen']=sorted((p+d)%12 if p==old else p for p in c['tonklassen'])
   c['voicing_ober']=[p+d if p%12==old else p for p in c['voicing_ober']]
  result.append(cs)
 return result
