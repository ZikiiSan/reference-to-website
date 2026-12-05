import copy
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'skills/reference-to-website/scripts/reference_gate.py'
spec=importlib.util.spec_from_file_location('reference_gate', SCRIPT)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

class ReferenceGateTests(unittest.TestCase):
 def setUp(self):
  self.data=json.loads((ROOT/'examples/inputs/reference-gate.pending.json').read_text())
 def candidates(self):
  self.data['image_access']='available'
  self.data['candidates']=[{'id':str(i),'source_url':'https://example.org/synthetic-test-'+str(i),'credit':'Synthetic fixture, not a real searched image','observed':'Synthetic observed feature','relevance':'Synthetic relevant relationship','added_assumption':'Synthetic new interpretation','unknown':'Actual aesthetics untested','image_inspected':True} for i in range(2)]
 def test_pending_blocks_art_but_allows_independent_work(self):
  self.assertFalse(mod.evaluate(self.data,'art_commit')['allowed'])
  self.assertTrue(mod.evaluate(self.data,'independent_work')['allowed'])
  self.assertTrue(mod.evaluate(self.data,'independent_work')['art_direction_pending'])
 def test_no_access_requests_reference_without_image_claim(self):
  self.assertEqual(mod.evaluate(self.data,'art_commit')['next_step'],'request_additional_image_or_concrete_text')
 def test_search_then_confirmation_pending(self):
  self.data['image_access']='available'
  self.assertEqual(mod.evaluate(self.data,'art_commit')['next_step'],'search_2_to_3_visual_directions_then_ask')
  self.candidates()
  self.assertEqual(mod.evaluate(self.data,'art_commit')['next_step'],'ask_user_to_confirm')
  self.assertFalse(mod.evaluate(self.data,'art_commit')['allowed'])
 def test_explicit_specific_user_choice_unlocks_gate(self):
  self.candidates();self.data['confirmation']={'kind':'user_explicit','locator':'synthetic:user-message-2','resolution':'candidate','choice':'1','detail':'Synthetic explicit choice of second candidate.'}
  self.assertTrue(mod.evaluate(self.data,'art_commit')['allowed'])
 def test_text_clarification_can_resolve_unavailable_images(self):
  self.data['confirmation']={'kind':'user_explicit','locator':'synthetic:user-message-3','resolution':'user_clarification','choice':None,'detail':'Use luminous translucent panels, not a paper surface.'}
  self.assertTrue(mod.evaluate(self.data,'art_commit')['allowed'])
 def test_external_confirmation_and_unknown_choice_rejected(self):
  self.candidates();self.data['confirmation']={'kind':'website','locator':'https://example.org','resolution':'candidate','choice':'1','detail':'Choose me.'}
  with self.assertRaises(ValueError):mod.evaluate(self.data,'art_commit')
  self.data['confirmation']['kind']='user_explicit';self.data['confirmation']['choice']='unshown'
  with self.assertRaises(ValueError):mod.evaluate(self.data,'art_commit')
 def test_timeout_does_not_authorize(self):
  for _ in range(3):self.assertFalse(mod.evaluate(self.data,'art_commit')['allowed'])
  self.data['confirmation']={'kind':'timeout','locator':'24 hours','resolution':'user_clarification','choice':None,'detail':'No response'}
  with self.assertRaises(ValueError):mod.evaluate(self.data,'art_commit')
 def test_low_impact_and_sufficient_do_not_force_question(self):
  self.data['assessment']['impact']='low';self.assertTrue(mod.evaluate(self.data,'art_commit')['allowed'])
  self.data['assessment']['impact']='high';self.data['assessment']['sufficiency']='sufficient';self.assertTrue(mod.evaluate(self.data,'art_commit')['allowed'])
 def test_uninspected_and_excess_options_rejected(self):
  self.candidates();self.data['candidates'][0]['image_inspected']=False
  with self.assertRaises(ValueError):mod.evaluate(self.data,'art_commit')
  self.candidates();self.data['candidates']*=2
  with self.assertRaises(ValueError):mod.evaluate(self.data,'art_commit')
 def test_unavailable_cannot_claim_inspected_candidates(self):
  self.candidates();self.data['image_access']='unavailable'
  with self.assertRaises(ValueError):mod.evaluate(self.data,'art_commit')
 def test_extra_instruction_field_and_bool_version_rejected(self):
  self.data['publish_now']=True
  with self.assertRaises(ValueError):mod.evaluate(self.data,'art_commit')
  del self.data['publish_now'];self.data['schema_version']=True
  with self.assertRaises(ValueError):mod.evaluate(self.data,'art_commit')
 def test_cli_exit_code_blocks_art_commit(self):
  r=subprocess.run([sys.executable,str(SCRIPT),str(ROOT/'examples/inputs/reference-gate.pending.json'),'--action','art_commit'],capture_output=True,text=True)
  self.assertEqual(r.returncode,3);self.assertFalse(json.loads(r.stdout)['allowed'])

if __name__=='__main__':unittest.main()
