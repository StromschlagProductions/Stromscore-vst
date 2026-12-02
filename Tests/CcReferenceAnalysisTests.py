"""Targeted verification of the offline measurements, not plugin behavior."""
import importlib.util, tempfile, unittest
from pathlib import Path
import mido
spec=importlib.util.spec_from_file_location('ccstudy',Path(__file__).resolve().parents[1]/'scripts/analyze_cc_references.py')
study=importlib.util.module_from_spec(spec);spec.loader.exec_module(study)
class Measures(unittest.TestCase):
 def analyze(self,tracks):
  with tempfile.TemporaryDirectory() as d:
   m=mido.MidiFile(ticks_per_beat=480)
   for events in tracks:m.tracks.append(mido.MidiTrack(events))
   p=Path(d)/'fixture.mid';m.save(p);return study.analyze(p)
 def test_unknown_does_not_invent_cc11(self):
  r,n,*_=self.analyze([[mido.Message('note_on',note=60),mido.Message('control_change',control=1,value=20,time=240),mido.Message('note_off',note=60,time=240)]])
  self.assertIsNone(n[0]['cc1_before_on']);self.assertEqual(n[0]['cc1_at_mid'],20)
  self.assertIsNone(n[0]['cc11_at_mid']);self.assertEqual(r['tracks'][0]['controllers']['11']['status'],'absent')
 def test_tracks_are_independent_destinations(self):
  ts=[[mido.Message('control_change',control=1,value=v),mido.Message('note_on',note=60),mido.Message('note_off',note=60,time=480)] for v in (20,100)]
  r,n,*_=self.analyze(ts);self.assertEqual([x['cc1_before_on'] for x in n],[20,100]);self.assertEqual(len(r['tracks']),2)
 def test_tempo_and_velocity_zero_note_off(self):
  r,n,*_=self.analyze([[mido.MetaMessage('set_tempo',tempo=500000),mido.Message('note_on',note=60),mido.MetaMessage('set_tempo',tempo=1000000,time=480),mido.Message('note_on',note=60,velocity=0,time=480)]])
  self.assertEqual(r['note_span']['seconds'],1.5);self.assertEqual(len(n),1);self.assertEqual(n[0]['off_quarter'],2)
 def test_same_tick_order_respected(self):
  r,n,*_=self.analyze([[mido.Message('note_on',note=60),mido.Message('control_change',control=1,value=99),mido.Message('note_off',note=60,time=480)]])
  self.assertIsNone(n[0]['cc1_before_on']);self.assertEqual(n[0]['cc1_at_mid'],99)
 def test_metadata_tail_is_not_a_long_musical_phrase(self):
  r,n,*_=self.analyze([[mido.Message('control_change',control=1,value=50),mido.Message('note_on',note=60),mido.Message('note_off',note=60,time=480),mido.MetaMessage('end_of_track',time=48000)]])
  self.assertEqual(r['note_span']['seconds'],.5);self.assertEqual(r['container_duration_seconds'],50.5)
  self.assertEqual(r['tracks'][0]['controllers']['1']['sounding_time_weighted_values']['seconds'],.5)
 def test_overlapping_notes_and_conservative_keyswitch_filter(self):
  r,n,*_=self.analyze([[mido.Message('note_on',note=24),mido.Message('note_off',note=24,time=10),mido.Message('note_on',note=60),mido.Message('note_on',note=62,time=400),mido.Message('note_off',note=60,time=20),mido.Message('note_off',note=62,time=460)]])
  t=r['tracks'][0];self.assertEqual(t['note_ons_below36_excluded'],1);self.assertEqual(len(n),2);self.assertEqual(t['overlap_candidates_not_proven_legato'],1);self.assertEqual(t['dangling_ons'],0)
 def test_runs_and_measured_change_rates(self):
  r,n,arcs,*_=self.analyze([[mido.Message('control_change',control=1,value=20),mido.Message('note_on',note=60),mido.Message('control_change',control=1,value=40,time=240),mido.Message('control_change',control=1,value=30,time=240),mido.Message('note_off',note=60,time=480)]])
  self.assertEqual(len(arcs),2);self.assertEqual(arcs[0]['amplitude'],20);self.assertEqual(arcs[0]['duration_seconds'],.25)
  self.assertEqual(r['tracks'][0]['controllers']['1']['change_units_per_second']['max'],80)
if __name__=='__main__':unittest.main()
