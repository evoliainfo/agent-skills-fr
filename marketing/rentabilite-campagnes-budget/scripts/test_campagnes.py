import unittest,json
from pathlib import Path
from decimal import Decimal
from campagnes import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Campagnes(unittest.TestCase):
 def test_roas_a(self):self.assertEqual(calculate(sample()).get("campagnes",{}).get("A",{}).get("roas"),4)
 def test_roas_b(self):self.assertEqual(calculate(sample()).get("campagnes",{}).get("B",{}).get("roas"),3)
 def test_loss_a(self):self.assertEqual(calculate(sample()).get("campagnes",{}).get("A",{}).get("contribution_attribuee_nette"),-1500)
 def test_profit_b(self):self.assertEqual(calculate(sample()).get("campagnes",{}).get("B",{}).get("contribution_attribuee_nette"),2000)
 def test_break_even(self):self.assertAlmostEqual(calculate(sample()).get("campagnes",{}).get("A",{}).get("roas_seuil",0),Decimal(20000)/3500,places=6)
 def test_cpa(self):self.assertEqual(calculate(sample()).get("campagnes",{}).get("A",{}).get("cpa_media"),50)
 def test_scenario(self):self.assertEqual(calculate(sample()).get("meilleurs_scenarios"),["S2"])
 def test_incremental_profit(self):self.assertEqual(calculate(sample()).get("scenarios",{}).get("S2",{}).get("contribution_add"),1300)
 def test_budget_limit(self):
  d=sample();d["budget_additionnel_max"]=3100;self.assertEqual(calculate(d).get("meilleurs_scenarios"),["S0"])
 def test_missing_forecast(self):
  d=sample();d["scenarios"][2]["revenu_add"]=None;r=calculate(d);self.assertFalse(r.get("comparaison_complete",True));self.assertIsNone(r["meilleurs_scenarios"])
 def test_capacity(self):
  d=sample();d["scenarios"][2]["capacite_ok"]=False;self.assertEqual(calculate(d).get("meilleurs_scenarios"),["S0"])
 def test_no_reconciliation(self):
  d=sample();d["couts_reconcilies"]=False;r=calculate(d);self.assertFalse(r.get("comparaison_complete",True));self.assertIsNone(r["campagnes"]["A"]["contribution_attribuee_nette"])
 def test_zero_spend(self):
  d=sample();d["campagnes"][0]["depense_media"]=0;r=calculate(d);self.assertIn("campagnes",r);r=r["campagnes"]["A"];self.assertIsNone(r["roas"]);self.assertIsNone(r["cpa_media"])
 def test_unknown_variable_cost(self):
  d=sample();d["campagnes"][0]["cout_variable_attribue"]=None;r=calculate(d);self.assertIn("campagnes",r);r=r["campagnes"]["A"];self.assertEqual(r["roas"],4);self.assertIsNone(r["contribution_attribuee_nette"])
if __name__=="__main__":unittest.main()
