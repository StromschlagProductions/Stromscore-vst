"""Independent exact-source contracts and deliberate invalid inputs; no research scripts executed."""
import unittest,json,copy,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import generate_harmony_catalog as g
class XmasData(unittest.TestCase):
 @classmethod
 def setUpClass(c):
  c.data=g.load(ROOT/'data/harmony');c.raw=json.loads((ROOT/'docs/research/xmas/canonical/daten/harmonische_modelle.json').read_text())['modelle'];c.vocabulary=json.loads((ROOT/'data/xmas/vocabulary.json').read_text());c.types={t['id']:t for t in c.data['chord_types.json']['types']};c.by={t['id']:t for t in c.data['catalog.json']['templates']};c.colour=next(t['id']for t in c.by.values()if 'unrest_colours'in t)
 def reject(self,edit):
  d=copy.deepcopy(self.data);t=next(t for t in d['catalog.json']['templates']if t['id']==self.colour);edit(t)
  with self.assertRaises(g.ValidationError):g.validate(d)
 def test_all_fifty_complete(self):
  self.assertEqual(len(self.vocabulary['harmonies']),50)
  for h in self.raw:
   t=self.by[110000+int(h['id'][1:])];self.assertEqual(len(t['chords']),len(h['akkorde']));self.assertEqual(sum(c['bars']/c.get('bar_divisor',1)for c in t['chords']),h['periode_takte'])
   for a,b,v in zip(h['akkorde'],t['chords'],t['voicings']):
    self.assertEqual(set(a['tonklassen']),{(b['root']+p)%12 for p in self.types[b['type']]['intervals']});self.assertEqual(a['bass_tonklasse'],b['bass']);self.assertEqual(a['voicing_ober'],[p+12 for p in v['notes']]);self.assertEqual(a['dauer_viertel'],4*b['bars']/b.get('bar_divisor',1))
 def test_all_thirtytwo_twins(self):
  count=0
  for h in self.raw:
   t=self.by[110000+int(h['id'][1:])]
   if not h['zwillinge']:continue
   for name,f in zip(('leicht','stark'),t['unrest_colours']['frames']):
    count+=1
    for a,c,typ,v in zip(h['zwillinge'][name],t['chords'],f['types'],f['voicings']):
     self.assertEqual(a['voicing_ober'],[p+12 for p in v['notes']]);self.assertEqual(set(a['tonklassen']),{(c['root']+p)%12 for p in self.types[typ]['intervals']});self.assertEqual(a['voicing_bass'],v['bass']+12)
  self.assertEqual(count,32)
 def test_nine_slot_and_half_spans(self):
  self.assertEqual(len(self.by[110046]['chords']),9);self.assertEqual(sum(any(c.get('bar_divisor',1)==2 for c in h['template']['chords'])for h in self.vocabulary['harmonies']),19)
 def test_all_projected_roles_fit_duration_contract(self):
  cap={'harmonyLong':10**10,'bassLong':10**10,'harmonyShort':1920,'bassShort':1920,'movement':7680,'impulse':1920}
  for f in self.vocabulary['figures']:
   for e in f['events']:self.assertLessEqual(e['duration'],cap[f['part']],f['source'])
 def test_complete_native_cells(self):self.assertEqual(self.vocabulary['native_motif_cells'],['M01','M04','M05'])
 def test_complete_motifs(self):
  self.assertEqual(len(self.vocabulary['motifs']),20)
  by={m['id']:m for m in json.loads((ROOT/'docs/research/xmas/canonical/daten/motive.json').read_text())['motive']}
  for m in self.vocabulary['motifs']:self.assertEqual(m['notes'],by[m['source'][3:]]['noten']);self.assertEqual(m['unit'],3840//by[m['source'][3:]]['raster_pro_takt'])
 def test_invalid_frame_note(self):self.reject(lambda t:t['unrest_colours']['frames'][0]['voicings'][0]['notes'].__setitem__(0,42))
 def test_invalid_hold_type(self):self.reject(lambda t:t['unrest_colours']['frames'][0]['voicings'][0].update(held=[0.0]))
 def test_invalid_frame_bass(self):self.reject(lambda t:t['unrest_colours']['frames'][0]['voicings'][0].update(bass=-11))
 def test_invalid_frame_type(self):self.reject(lambda t:t['unrest_colours']['frames'][0]['types'].__setitem__(0,'NearlyMaj'))
 def test_invalid_frame_duration(self):self.reject(lambda t:t['chords'][0].update(bar_divisor=3))
 def test_incomplete_frame(self):self.reject(lambda t:t['unrest_colours']['frames'][0]['types'].pop())
 def test_invalid_colour_thresholds(self):self.reject(lambda t:t['unrest_colours'].update(strong_at=.01))
 def test_nonintegral_collection(self):self.reject(lambda t:t.update(melodic_collection=[0,1.5]))
if __name__=='__main__':unittest.main()
