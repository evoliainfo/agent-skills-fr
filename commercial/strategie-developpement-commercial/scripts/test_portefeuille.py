import unittest,json
from decimal import Decimal as D
from pathlib import Path
from portefeuille import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestPortefeuille(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_plan_optimal(self):
    a=calculate(self.d);self.assertEqual(a["selection"],["B","C"]);self.assertEqual(a["net_central"],D(24000));self.assertEqual(a["net_bas"],D(1000));self.assertEqual(a["budget_libre"],D(4000))
 def test_seuil_prudent(self):
    self.d["minimum_prudent"]=2000;a=calculate(self.d);self.assertEqual(a["selection"],["C"]);self.assertEqual(a["net_bas"],D(2000))
 def test_reserve_impossible(self):
    self.d["reserve"]=21000
    with self.assertRaises(ValueError):calculate(self.d)
 def test_ordre_scenarios(self):
    self.d["initiatives"][0]["bas"]=99999
    with self.assertRaises(ValueError):calculate(self.d)
 def test_no_feasible(self):
    self.d["minimum_prudent"]=20000;self.assertEqual(calculate(self.d)["statut"],"infeasible")
 def test_aucun_budget(self):
    self.d["budget"]=4000;self.assertEqual(calculate(self.d)["selection"],[])
 def test_non_autorise(self):
    self.assertNotIn("E",calculate(self.d)["selection"])
 def test_heures(self):
    self.d["heures"]=30;self.assertEqual(calculate(self.d)["selection"],["C"])
 def test_duplicate(self):
    self.d["initiatives"].append(self.d["initiatives"][0])
    with self.assertRaises(ValueError):calculate(self.d)

if __name__=="__main__":unittest.main()
