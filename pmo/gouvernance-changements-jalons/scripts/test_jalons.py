import unittest,json
from pathlib import Path
from jalons import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Jalons(unittest.TestCase):
 def test_approved(self):self.assertEqual(calculate(sample()).get("budget_autorise_calcule"),208000)
 def test_pending(self):self.assertEqual(calculate(sample()).get("delta_propose"),15000)
 def test_if_all_pending_accepted(self):self.assertEqual(calculate(sample()).get("budget_scenario"),223000)
 def test_gate_failure(self):self.assertEqual(calculate(sample()).get("statut_jalon"),"bloque")
 def test_unknown(self):
  d=sample();d["criteres"][0]["etat"]="ok";self.assertEqual(calculate(d).get("statut_jalon"),"incomplet")
 def test_all_required_pass(self):
  d=sample();d["criteres"][0]["etat"]="ok";d["criteres"][1].update(etat="ok",preuve="PV3",date_preuve="2027-01-01");d["criteres"][2]["etat"]="echec";self.assertEqual(calculate(d).get("statut_jalon"),"soumis_decision")
 def test_approval_no_proof(self):
  d=sample();d["changements"][0]["preuve_approbation"]=None
  with self.assertRaises(ValueError):calculate(d)
 def test_future_evidence(self):
  d=sample();d["criteres"][0]["date_preuve"]="2027-01-02"
  with self.assertRaises(ValueError):calculate(d)
 def test_overlapping_changes(self):
  d=sample();d["changements_non_redondants"]=False;r=calculate(d);self.assertIsNone(r.get("budget_scenario"));self.assertIsNone(r.get("budget_autorise_calcule"));self.assertEqual(r.get("statut_jalon"),"bloque")
 def test_negative_budget(self):
  d=sample();d["changements"][0]["delta_budget"]=-300000
  with self.assertRaises(ValueError):calculate(d)
 def test_unknown_approved(self):
  d=sample();d["changements"][0]["delta_budget"]=None;r=calculate(d);self.assertIn("budget_autorise_calcule",r);self.assertIn("budget_scenario",r);self.assertIsNone(r.get("budget_autorise_calcule"));self.assertIsNone(r.get("budget_scenario"))
 def test_slippage_separate(self):self.assertEqual(calculate(sample()).get("ecart_jour_cible"),1)
if __name__=="__main__":unittest.main()
