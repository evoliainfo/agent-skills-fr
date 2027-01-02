import unittest,json
from pathlib import Path
from decimal import Decimal
from cohortes import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Cohortes(unittest.TestCase):
 def test_cac(self):self.assertEqual(calculate(sample()).get("cohortes",{}).get("A",{}).get("cac_complet"),200)
 def test_more_expensive(self):self.assertEqual(calculate(sample()).get("cohortes",{}).get("B",{}).get("cac_complet"),400)
 def test_contribution(self):self.assertEqual(calculate(sample()).get("cohortes",{}).get("A",{}).get("contribution_avant_acquisition"),7500)
 def test_loss(self):self.assertEqual(calculate(sample()).get("cohortes",{}).get("A",{}).get("contribution_nette"),-4500)
 def test_profit(self):self.assertEqual(calculate(sample()).get("cohortes",{}).get("B",{}).get("contribution_nette"),2000)
 def test_payback(self):
  r=calculate(sample()).get("cohortes",{});self.assertEqual(r.get("B",{}).get("recuperation_mois"),3);self.assertIn("recuperation_mois",r["A"]);self.assertIsNone(r["A"]["recuperation_mois"])
 def test_actual_weighted(self):self.assertAlmostEqual(calculate(sample()).get("cac_global",0),Decimal(22000)/85,places=6)
 def test_no_cost_reconciliation(self):
  d=sample();d["cohortes"][0]["controle_acquisition"]=11000;r=calculate(d);self.assertFalse(r.get("comparaison_complete",True));self.assertIsNone(r["cohortes"]["A"]["cac_complet"])
 def test_count_reconciliation(self):
  d=sample();d["cohortes"][0]["controle_clients"]=59;r=calculate(d);self.assertIn("cohortes",r);self.assertFalse(r["cohortes"]["A"]["reconcilie"]);self.assertIsNone(r["cac_global"])
 def test_missing_month(self):
  d=sample();d["cohortes"][1]["mois"][2]["revenu_net"]=None;r=calculate(d);self.assertFalse(r.get("comparaison_complete",True));self.assertIsNone(r["cohortes"]["B"]["recuperation_mois"])
 def test_immature(self):
  d=sample();d["cohortes"][1]["horizon_complet"]=False;r=calculate(d);self.assertFalse(r.get("comparaison_complete",True));self.assertIsNone(r["cohortes"]["B"]["contribution_nette"])
 def test_duplicate_month(self):
  d=sample();d["cohortes"][0]["mois"][2]["mois"]=2
  with self.assertRaises(ValueError):calculate(d)
 def test_non_sustained_crossing(self):
  d=sample();d["cohortes"][1]["mois"][0]["revenu_net"]=14000;d["cohortes"][1]["mois"][1]["revenu_net"]=0;d["cohortes"][1]["mois"][2]["revenu_net"]=-1000
  r=calculate(d);self.assertIn("cohortes",r);r=r["cohortes"]["B"];self.assertIsNone(r["recuperation_mois"]);self.assertEqual(r["premier_franchissement_mois"],1)
 def test_zero_clients(self):
  d=sample();a=d["cohortes"][0];a.update(nouveaux_clients=0,controle_clients=0)
  for m in a["mois"]:m.update(revenu_net=0,cout_variable=0)
  r=calculate(d);self.assertIn("cohortes",r);r=r["cohortes"]["A"];self.assertIsNone(r["cac_complet"]);self.assertEqual(r["contribution_nette"],-12000)
 def test_cohort_overlap(self):
  d=sample();d["cohortes_disjointes"]=False;r=calculate(d);self.assertFalse(r.get("comparaison_complete",True));self.assertIsNone(r["cac_global"])
 def test_zero_clients_and_cost_no_payback(self):
  d=sample();a=d["cohortes"][0];a.update(nouveaux_clients=0,controle_clients=0,cout_marketing=0,cout_vente=0,controle_acquisition=0)
  for m in a["mois"]:m.update(revenu_net=0,cout_variable=0)
  r=calculate(d)["cohortes"]["A"];self.assertIsNone(r["recuperation_mois"])
if __name__=="__main__":unittest.main()
