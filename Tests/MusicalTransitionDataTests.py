"""Authoring checks only; generated data is never validated in processBlock."""
import sys,unittest,copy,json,tempfile,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
import generate_musical_transitions as m
class TransitionData(unittest.TestCase):
 def setUp(self):self.data=m.load()
 def reject(self,edit):
  edit(self.data)
  with self.assertRaises((m.ValidationError,m.harmony.ValidationError)):m.validate(self.data)
 def test_valid(self):m.validate(self.data);self.assertEqual(len(self.data['applications']),114);self.assertEqual(sum(a['profile']=='howardShore' for a in self.data['applications']),18);self.assertEqual(m.generate(self.data),(m.ROOT/'Source/MusicalTransitions.generated.h').read_text())
 def test_unknown_layer_source(self):self.reject(lambda d:d['families'][16]['layer_states'][1]['sources'].__setitem__(1,999999))
 def test_wrong_layer_role(self):self.reject(lambda d:d['families'][16]['layer_states'][1]['sources'].__setitem__(1,91013))
 def test_missing_layer_slot(self):self.reject(lambda d:d['families'][16]['layer_states'][1]['sources'].pop())
 def test_invalid_layer_group(self):self.reject(lambda d:d['families'][17]['layer_states'][0].__setitem__('group',99999))
 def test_wrong_layer_consumer(self):self.reject(lambda d:d['applications'][48].__setitem__('profile','johnCarpenter'))
 def test_conflicting_layer_group(self):self.reject(lambda d:d['families'][17]['layer_states'][0]['sources'].__setitem__(1,80150))
 def test_sequence_role(self):self.reject(lambda d:d['families'][11]['sequence_states'][0].__setitem__('bass',1039))
 def test_unknown_sequence(self):self.reject(lambda d:d['families'][11]['sequence_states'][0].__setitem__('arp',99999))
 def test_no_sequence_alias(self):self.reject(lambda d:d['families'][11]['sequence_states'][0].__setitem__('arp','JC-Q039'))
 def test_sequence_consumer(self):self.reject(lambda d:d['applications'][29].__setitem__('profile','johnBarry'))
 def test_no_sequence_bass_double_owner(self):self.reject(lambda d:d['families'][11]['bass_cells'].append({'period_ticks':0,'rest_ticks':0}))
 def test_colour_motion_required(self):self.reject(lambda d:d['families'][4].__setitem__('guide_motion','stepwise'))
 def test_no_invented_colour(self):self.reject(lambda d:d['families'][5]['guide'].__setitem__(1,5))
 def test_late_field_mask(self):
  a=self.data['applications'][3];hd=m.harmony.load(m.ROOT/'data/harmony');self.assertEqual(m.colour_slots(a,hd),4)
 def test_extension_mask(self):
  a=self.data['applications'][5];hd=m.harmony.load(m.ROOT/'data/harmony');self.assertEqual(m.colour_slots(a,hd),1)
 def test_terminal_target_fraction(self):self.reject(lambda d:d['families'][3].__setitem__('target_at',.75))
 def test_unknown_stock(self):self.reject(lambda d:d['families'][6]['stock_styles'][0].__setitem__('bass','BassUnknown'))
 def test_no_competing_bass_emitter(self):self.reject(lambda d:d['families'][6]['bass_cells'].append({'period_ticks':0,'rest_ticks':0}))
 def test_no_bass_source_double_claim(self):self.reject(lambda d:d['families'][6]['stock_styles'][1].__setitem__('rhythm',5))
 def test_no_wrong_meter_source(self):self.reject(lambda d:d['families'][6]['stock_styles'][1].__setitem__('rhythm',4))
 def test_no_unknown_rhythm(self):self.reject(lambda d:d['families'][6]['stock_styles'][1].__setitem__('rhythm',9000))
 def test_unknown_type(self):self.reject(lambda d:d['families'][0]['colours'].__setitem__(1,'AlmostMinor7'))
 def test_colour_policies(self):
  for policy in ('explicit','explicit_with_unrest','source'):
   d=copy.deepcopy(self.data);d['families'][0]['coloration']=policy;m.validate(d)
 def test_no_colour_policy_on_rhythm(self):self.reject(lambda d:d['families'][1].__setitem__('coloration','explicit_with_unrest'))
 def test_unknown_colour_policy(self):self.reject(lambda d:d['families'][0].__setitem__('coloration','flexible-ish'))
 def test_missing_reference(self):self.reject(lambda d:d['families'][0].__setitem__('reference',''))
 def test_duplicate_family(self):self.reject(lambda d:d['families'].append(copy.deepcopy(d['families'][0])))
 def test_unknown_family(self):self.reject(lambda d:d['applications'][0].__setitem__('family','missing'))
 def test_unknown_profile(self):self.reject(lambda d:d['applications'][0].__setitem__('profile','unregistered'))
 def test_ineligible_source(self):self.reject(lambda d:d['applications'][0].__setitem__('from',40001))
 def test_duplicate_application(self):self.reject(lambda d:d['applications'].append(copy.deepcopy(d['applications'][0])))
 def test_reverse_duplicate(self):
  def change(d):a=copy.deepcopy(d['applications'][0]);a['id']='reverse';a['from'],a['to']=a['to'],a['from'];d['applications'].append(a)
  self.reject(change)
 def test_colour_identity(self):self.reject(lambda d:d['families'][0]['common'].append(4))
 def test_guide(self):self.reject(lambda d:d['families'][0]['guide'].__setitem__(1,6))
 def test_colours_count(self):self.reject(lambda d:d['families'][0]['colours'].pop())
 def test_wrong_entry(self):self.reject(lambda d:d['families'][1].__setitem__('entry','wait_eight_bars'))
 def test_unknown_phase(self):self.reject(lambda d:d['families'][1].__setitem__('phase','reset_every_chord'))
 def test_negative_time(self):self.reject(lambda d:d['families'][1]['bass_cells'][1].__setitem__('period_ticks',-1))
 def test_invalid_gate(self):self.reject(lambda d:d['families'][1]['bass_cells'][1].__setitem__('rest_ticks',3840))
 def test_float_tick(self):self.reject(lambda d:d['families'][1]['bass_cells'][1].__setitem__('period_ticks',3840.5))
 def test_missing_hold(self):self.reject(lambda d:d['families'][1]['bass_cells'][0].__setitem__('period_ticks',960))
 def test_regular_no_notes(self):self.reject(lambda d:d['families'][2]['bass_cells'].append({'period_ticks':960,'rest_ticks':0}))
 def test_degenerate_spatial_pair(self):self.reject(lambda d:d['applications'][0].__setitem__('to',d['applications'][0]['from']))
 def test_nonfinite_metric(self):self.reject(lambda d:d['geometry']['weights_squared'].__setitem__(2,float('nan')))
 def test_wrong_meter_type(self):self.reject(lambda d:d['families'][0]['meters'][0].__setitem__(1,4.0))
 def test_typed_input(self):self.reject(lambda d:d.__setitem__('families',[None]))
 def test_state_source_contract(self):self.reject(lambda d:d['applications'][0].__setitem__('to',30007))
 def test_bass_context(self):self.reject(lambda d:d['applications'][1].__setitem__('to',30022))
 def test_duplicate_json_key(self):
  with tempfile.TemporaryDirectory() as temp:
   p=pathlib.Path(temp)/'bad.json';p.write_text('{"schema_version":1,"schema_version":2}')
   with self.assertRaises(m.ValidationError):m.load(p)
 def test_spatial_modes(self):
  for mode in ('xy','xyz'):d=copy.deepcopy(self.data);d['geometry']['selection_space']=mode;m.validate(d)
 def test_generated_capacities_follow_data(self):
  d=copy.deepcopy(self.data);d['families'][1]['bass_cells'].append({'period_ticks':960,'rest_ticks':240});m.validate(d);self.assertIn('std::array<BassCell,4>',m.generate(d))
if __name__=='__main__':unittest.main()
