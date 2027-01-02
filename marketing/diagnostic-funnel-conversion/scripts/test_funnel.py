import unittest,json
from pathlib import Path
from decimal import Decimal
from funnel import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Funnel(unittest.TestCase):
 def test_total_cvr(self):self.assertEqual(calculate(sample()).get("conversion_globale"),Decimal(".01"))
 def test_step_rate(self):self.assertEqual(calculate(sample()).get("transitions",{}).get("LEAD",{}).get("taux"),Decimal(".4"))
 def test_drop(self):self.assertEqual(calculate(sample()).get("transitions",{}).get("FORM",{}).get("perdus"),9000)
 def test_final_forecast(self):self.assertEqual(calculate(sample()).get("scenario",{}).get("conversions_prevues"),125)
 def test_expected_add(self):self.assertEqual(calculate(sample()).get("scenario",{}).get("conversions_add"),25)
 def test_net_gain(self):self.assertEqual(calculate(sample()).get("scenario",{}).get("contribution_add_nette"),2000)
 def test_break_even(self):self.assertEqual(calculate(sample()).get("scenario",{}).get("conversions_add_seuil"),15)
 def test_non_nested(self):
  d=sample();d["etapes"][2]["volume"]=1200
  with self.assertRaises(ValueError):calculate(d)
 def test_reconciliation(self):
  d=sample();d["controle_final"]=110;r=calculate(d);self.assertFalse(r.get("valide",True));self.assertIsNone(r["scenario"]);self.assertIsNone(r["conversion_globale"])
 def test_window(self):
  d=sample();d["fenetre_complete"]=False;r=calculate(d);self.assertFalse(r.get("valide",True));self.assertIsNone(r["scenario"])
 def test_missing_stage(self):
  d=sample();d["etapes"][2]["volume"]=None;r=calculate(d);self.assertFalse(r.get("valide",True));self.assertIsNone(r["scenario"])
 def test_zero_after_target(self):
  d=sample();d["etapes"][2]["volume"]=0;d["etapes"][3]["volume"]=0;d["controle_final"]=0;r=calculate(d);self.assertTrue(r.get("valide",False));self.assertIsNone(r["scenario"])
 def test_last_step(self):
  d=sample();d["cible_etape"]="CLIENT";d["taux_cible"]=.3;self.assertEqual(calculate(d).get("scenario",{}).get("conversions_prevues"),120)
 def test_decrease(self):
  d=sample();d["taux_cible"]=.3;self.assertEqual(calculate(d).get("scenario",{}).get("conversions_add"),-25)
if __name__=="__main__":unittest.main()
