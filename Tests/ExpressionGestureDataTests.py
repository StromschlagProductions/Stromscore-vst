"""Validate measured origin, normalization and abstraction, not a movement quota."""
import copy,importlib.util,json,unittest,bisect
from pathlib import Path
root=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('bank',root/'scripts/build_expression_gestures.py');bank=importlib.util.module_from_spec(spec);spec.loader.exec_module(bank)
class MeasuredData(unittest.TestCase):
 def setUp(self):self.data=json.loads((root/'data/expression/gestures.json').read_text())
 def test_actual_quoted_sources(self):
  refs={g['id']:g for g in self.data['gestures']}
  for ident,first,last,duration in ((12001,0,47,10.6926349625),(12002,47,17,8.48211769375),(12003,55,96,2.58042427708)):
   g=refs[ident];self.assertEqual((g['points'][0]['cc1'],g['points'][-1]['cc1']),(first,last));self.assertAlmostEqual(g['source']['duration_seconds'],duration,8)
 def test_real_gate_context_and_strings(self):
  names={g['source']['name'] for g in self.data['gestures']};self.assertTrue(any('Viola' in n for n in names));self.assertTrue(any('Celli' in n for n in names))
  for g in self.data['gestures']:
   self.assertTrue(g['source']['gate_windows_relative_quarters']);self.assertNotIn('pitch',str(g.keys()))
   for a,b in g['source']['gate_windows_relative_quarters']:self.assertTrue(0<=a<b<=g['duration_quarters']+1e-8)
 def test_abstraction_error(self):
  for g in self.data['gestures']:
   points=g['points'];phases=[p['phase'] for p in points]
   for row in g['measured_points']:
    t=row['quarter']/g['duration_quarters'];i=max(0,min(len(points)-2,bisect.bisect_right(phases,t)-1));a,b=points[i:i+2];u=(t-a['phase'])/(b['phase']-a['phase'])
    for key in ('cc1','cc11'):self.assertLessEqual(abs(row[key]-(a[key]+u*(b[key]-a[key]))),1.0001)
 def test_unknown_cc11_is_not_invented(self):
  self.data['gestures'][0]['known_controllers'][1]=False
  with self.assertRaises(AssertionError):bank.generate(self.data)
 def test_invalid_controller(self):
  self.data['gestures'][0]['points'][0]['cc1']=128
  with self.assertRaises(AssertionError):bank.generate(self.data)
 def test_duplicate_identity(self):
  self.data['gestures'].append(copy.deepcopy(self.data['gestures'][0]))
  with self.assertRaises(AssertionError):bank.generate(self.data)
 def test_bad_time(self):
  self.data['gestures'][0]['points'][1]['phase']=0
  with self.assertRaises(AssertionError):bank.generate(self.data)
 def test_generated_header_current(self):self.assertEqual(bank.generate(self.data),(root/'Source/ExpressionGestures.generated.h').read_text())
if __name__=='__main__':unittest.main()
