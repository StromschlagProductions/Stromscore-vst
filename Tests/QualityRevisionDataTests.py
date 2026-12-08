"""Independent musical source/legacy-data contracts for the quality revision."""
from pathlib import Path
import unittest,json,subprocess
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
class QualityData(unittest.TestCase):
 @classmethod
 def setUpClass(c):
  c.catalog=read('data/harmony/catalog.json');c.types={t['id']:t for t in read('data/harmony/chord_types.json')['types']};c.shore=read('data/shore/vocabulary.json');c.raw=read('docs/research/howard-shore/canonical-phase2/daten/harmonische_modelle.json')['modelle'];c.transitions=read('data/harmony/transitions.json')
 def test_shore_complete_78(self):
  hs={h['source'][3:]:h['template']for h in self.shore['harmonies']};self.assertEqual(len(hs),78)
  for h in self.raw:
   if h['id']in ('H64','H66'):self.assertNotIn(h['id'],hs);continue
   t=hs[h['id']];self.assertEqual(t['id'],100000+int(h['id'][1:]));self.assertEqual(len(t['chords']),len(h['akkorde']))
   for a,b,v in zip(t['chords'],h['akkorde'],t['voicings']):
    self.assertEqual(Fraction(a['bars']*4,a.get('bar_divisor',1)),b['dauer_viertel']);self.assertEqual(a['root'],b['grundton']);self.assertEqual(a['bass'],b['bass_tonklasse']);self.assertEqual(v['notes'],[p-12 for p in b['voicing_ober']]);self.assertEqual(v['bass'],b['voicing_bass']-12);self.assertEqual({(a['root']+p)%12 for p in self.types[a['type']]['intervals']},set(b['tonklassen']))
 def test_u03_only_explicit_examples(self):
  h={x['source'][3:]:x['template']for x in self.shore['harmonies']};self.assertEqual({k for k,t in h.items()if'unrest_colours'in t},{'H08','H18','H22','H36'})
  for t in h.values():
   if'unrest_colours'not in t:continue
   u=t['unrest_colours'];self.assertEqual((u['mild_at'],u['strong_at']),(.3,.45))
   for f in u['frames']:
    for i,(typ,v)in enumerate(zip(f['types'],f['voicings'])):
     self.assertEqual(len(v['notes']),len(t['voicings'][i]['notes']));self.assertTrue(all(abs(a-b)<=1 for a,b in zip(v['notes'],t['voicings'][i]['notes'])));self.assertEqual(v['bass'],t['voicings'][i]['bass']);self.assertEqual({n%12 for n in v['notes']},{(t['chords'][i]['root']+n)%12 for n in self.types[typ]['intervals']})
 def test_whole_researched_bundles(self):
  for profile in ['shore','xmas','americana']:
   d=read('data/'+profile+'/vocabulary.json');fs={f['id']:f for f in d['figures']};families={f['id']:f for f in self.transitions['families']}
   for f in fs.values():self.assertGreater(f['bundle'],0);self.assertEqual(f['group'],0);self.assertTrue(0<=f['x']<=1)
   for row in d['morphing']:
    if row['mode']=='regular'or row['mode'].endswith('minor_sus_colour'):continue
    family=families[row['mode']]
    for state in family['layer_states']:
     used=[fs[id]for id in state['sources']if id];self.assertTrue(used);self.assertEqual({f['bundle']for f in used},{state['group']});self.assertEqual(len({f['source']for f in used}),1)
 def test_old_eight_data_unchanged(self):
  for name,key,idkey in [('catalog','templates','id'),('profiles','profiles','id'),('arrangements','recipes','id'),('transitions','families','id'),('transitions','applications','id')]:
   old=json.loads(subprocess.check_output(['git','show','397b6d1:data/harmony/'+name+'.json'],cwd=ROOT,text=True,encoding='utf-8'));new=read('data/harmony/'+name+'.json');by={x[idkey]:x for x in new[key]}
   for x in old[key]:
    if name=='catalog'and 100000<x['id']<130000:continue
    if name=='profiles'and x['id']in (8,9,11):continue
    if name=='arrangements'and x['id'].startswith(('shore_','xmas_','americana_')):continue
    if name=='transitions'and (str(x['id']).startswith(('shore_','xmas_','americana_'))or x.get('profile')in ('howardShore','xmas','americana')):continue
    self.assertEqual(x,by[x[idkey]])
 def test_only_exact_new_tritone_shape(self):
  old=json.loads(subprocess.check_output(['git','show','397b6d1:data/harmony/chord_types.json'],cwd=ROOT,text=True,encoding='utf-8'))['types'];new=read('data/harmony/chord_types.json')['types'];self.assertEqual(new[:len(old)],old);self.assertEqual([t['intervals']for t in new[len(old):]],[[0,6]])
if __name__=='__main__':unittest.main()
