"""Independent canonical archive and runtime projection checks."""
from pathlib import Path
import csv,collections,hashlib,json,subprocess,sys,unittest,zipfile
sys.path.insert(0,str(Path(__file__).parent))
from DarkSynthDataTests import midi
ROOT=Path(__file__).resolve().parents[1];F=ROOT/'docs/research/jerry-goldsmith'
class GoldsmithDataTests(unittest.TestCase):
 def test_originals_and_ids(self):
  for r in json.loads((F/'ARCHIVE_MANIFEST.json').read_text())['files']:
   data=(F/r['file']).read_bytes();self.assertEqual(len(data),r['bytes']);self.assertEqual(hashlib.sha256(data).hexdigest(),r['sha256'])
  inv=json.loads((F/'TECHNICAL_INVENTORY.json').read_text(encoding='utf-8'))['records'];self.assertEqual(len(inv),285);self.assertEqual(len({r['id']for r in inv}),285)
  self.assertTrue(all(r['reason']and r['status']!='deferred'for r in inv))
 def test_studies_exact(self):
  with (F/'JG_Studien_Ereignisse.csv').open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
  by=collections.defaultdict(list)
  for r in rows:by[r['studien_id']].append((int(r['einsatz_ticks']),int(r['einsatz_ticks'])+int(r['dauer_ticks']),int(r['midi_kanal']),int(r['midi_note']),int(r['velocity'])))
  total=0
  with zipfile.ZipFile(F/'JG_Studien_MIDI.zip')as z:
   self.assertIsNone(z.testzip());self.assertEqual(len(z.namelist()),36)
   for name in z.namelist():
    heard,cc=midi(z.read(name));self.assertEqual(heard,sorted(by[name[:8]]),name);self.assertFalse(cc);self.assertTrue(all(p==36 for a,b,ch,p,v in heard if ch==7));total+=len(heard)
  self.assertEqual(total,9252)
 def test_projection(self):
  subprocess.run([sys.executable,str(ROOT/'scripts/build_goldsmith.py'),'--check'],check=True)
  original=json.loads((F/'JG_Vokabular.json').read_text(encoding='utf-8'));by={h['id']:h for h in original['harmony']};d=json.loads((ROOT/'data/goldsmith/vocabulary.json').read_text(encoding='utf-8'))
  self.assertEqual(len(d['harmonies']),63)
  bindings={b['harmony']:b for b in d['harmonic_bindings']}
  self.assertEqual({b['source']for b in bindings.values()if b['pedal']>=0},{2,25,26,27,31,33,43,50,67,77})
  for b in bindings.values():
   if b['pedal']>=0:self.assertTrue(all(n==b['bass_register']+b['pedal']for n in b['bass']))
  types={t['id']:t['intervals']for t in json.loads((ROOT/'data/harmony/chord_types.json').read_text(encoding='utf-8'))['types']}
  for r in d['harmonies']:
   h=by[r['source']];t=r['template'];self.assertEqual([c['bars']*3840 for c in t['chords']],[c['ticks']for c in h['chords']]);self.assertEqual(t['coloration'],'protected')
   for key in range(12):
    for i,c in enumerate(t['chords']):
     expected=set(h['chords'][i]['pcs'])if r['source']!='JG-H-034'else {3,7,10}
     actual={(c['root']+key+iv)%12 for iv in types[c['type']]}
     self.assertEqual(actual,{(pc+key)%12 for pc in expected})
     if r['source']=='JG-H-039':self.assertNotIn((78+key)%12,actual)
   for i,v in enumerate(t['voicings']):
    expected=h['chords'][i]['voicing']
    if r['source']=='JG-H-034':expected=[39,58,63,67]
    if r['source']=='JG-H-039':expected=[p for p in expected if p!=78]
    self.assertEqual([p+60 for p in v['notes']],expected)
    self.assertEqual(v['bass']+60,h['chords'][i]['bass'])
  self.assertNotIn(90076,{r['template']['id']for r in d['harmonies']});self.assertNotIn(90037,{r['template']['id']for r in d['harmonies']})
  for category in ('sequences','events','leads'):
   for v in d[category]:
    for permission in v['permissions']:
     self.assertTrue(all(a==0 or a==1<<(n['note']%12)for a,n in zip(permission['tones'],v['notes'])))
if __name__=='__main__':unittest.main()
