import unittest,json
from pathlib import Path
from portefeuille import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Portefeuille(unittest.TestCase):
 def test_select_feasible(self):self.assertEqual(calculate(sample()).get("meilleurs_scenarios"),["S2"])
 def test_not_best_gross(self):self.assertEqual(calculate(sample()).get("scenarios",{}).get("S1",{}).get("surcharges"),{"DEV_S1":10})
 def test_total_cost(self):self.assertEqual(calculate(sample()).get("scenarios",{}).get("S2",{}).get("cout"),90000)
 def test_net_value(self):self.assertEqual(calculate(sample()).get("scenarios",{}).get("S2",{}).get("valeur_nette"),75000)
 def test_missing_dependency(self):self.assertFalse(calculate(sample()).get("scenarios",{}).get("S3",{}).get("faisable",True))
 def test_required_omitted(self):
  d=sample();d["scenarios"][0]["projets"]=[];self.assertFalse(calculate(d).get("scenarios",{}).get("S0",{}).get("faisable",True))
 def test_unknown_benefit_no_rank(self):
  d=sample();d["projets"][2]["benefice"]=None;r=calculate(d);self.assertIsNone(r.get("meilleurs_scenarios"));self.assertFalse(r.get("comparaison_complete",True))
 def test_overlapping_benefits(self):
  d=sample();d["benefices_non_redondants"]=False;r=calculate(d);self.assertIsNone(r.get("meilleurs_scenarios"));self.assertFalse(r.get("comparaison_complete",True))
 def test_missing_capacity(self):
  d=sample();del d["projets"][0]["charge"]["QA_S1"]
  with self.assertRaises(ValueError):calculate(d)
 def test_overbudget(self):
  d=sample();d["budget_max"]=80000;self.assertEqual(calculate(d).get("meilleurs_scenarios"),["S0"])
 def test_nonadmissible(self):
  d=sample();d["projets"][2]["admissible"]=False;self.assertEqual(calculate(d).get("meilleurs_scenarios"),["S0"])
 def test_cycle(self):
  d=sample();d["projets"][2]["dependances"]=["C"]
  with self.assertRaises(ValueError):calculate(d)
 def test_tie(self):
  d=sample();d["scenarios"].append({"code":"S4","projets":["P0","B","C"]});self.assertEqual(calculate(d).get("meilleurs_scenarios"),["S2","S4"])
if __name__=="__main__":unittest.main()
