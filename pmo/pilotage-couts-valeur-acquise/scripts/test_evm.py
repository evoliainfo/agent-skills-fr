import unittest,json
from pathlib import Path
from decimal import Decimal
from evm import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class EVM(unittest.TestCase):
 def test_total_bac(self):self.assertEqual(calculate(sample()).get("bac"),200000)
 def test_cpi(self):self.assertEqual(calculate(sample()).get("cpi"),Decimal(".9"))
 def test_spi(self):self.assertEqual(calculate(sample()).get("spi"),Decimal(".75"))
 def test_cost_variance(self):self.assertEqual(calculate(sample()).get("cv"),-10000)
 def test_schedule_variance(self):self.assertEqual(calculate(sample()).get("sv"),-30000)
 def test_bottom_up_eac(self):self.assertEqual(calculate(sample()).get("eac_bottom_up"),225000)
 def test_plan_efficiency_eac(self):self.assertEqual(calculate(sample()).get("eac_efficacite_prevue"),210000)
 def test_cpi_eac(self):self.assertAlmostEqual(calculate(sample()).get("eac_cpi",0),Decimal(200000)/Decimal(".9"),places=6)
 def test_unreconciled(self):
  d=sample();d["controle_ac"]=99999;r=calculate(d);self.assertIsNone(r.get("cpi"));self.assertIsNone(r.get("eac_bottom_up"));self.assertFalse(r.get("ac_reconcilie",True))
 def test_no_evidence(self):
  d=sample();d["lots"][1]["ev_justifie"]=False;r=calculate(d);self.assertIsNone(r.get("spi"));self.assertIsNone(r.get("cpi"));self.assertFalse(r.get("ev_validee",True))
 def test_missing_etc(self):
  d=sample();d["lots"][0]["etc"]=None;r=calculate(d);self.assertIsNone(r.get("eac_bottom_up"));self.assertEqual(r.get("cpi"),Decimal(".9"))
 def test_zero_denominator(self):
  d=sample();d["controle_ac"]=0
  for x in d["lots"]:x.update(ac=0,pv=0,ev=0)
  r=calculate(d);self.assertIn("cpi",r);self.assertIn("spi",r);self.assertIsNone(r.get("cpi"));self.assertIsNone(r.get("spi"))
 def test_ev_above_bac(self):
  d=sample();d["lots"][0]["ev"]=130000
  with self.assertRaises(ValueError):calculate(d)
 def test_no_variance_at_completion_for_spi(self):
  d=sample()
  for x in d["lots"]:x.update(ev=x["bac"],pv=x["bac"],etc=0)
  r=calculate(d);self.assertEqual(r.get("eac_cpi"),100000);self.assertIsNone(r.get("tcpi_bac"))
if __name__=="__main__":unittest.main()
