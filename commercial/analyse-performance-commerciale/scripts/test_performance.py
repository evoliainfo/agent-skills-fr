import unittest,json
from decimal import Decimal as D
from pathlib import Path
from performance import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestPerformance(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_cadrage(self):
    a=calculate(self.d); self.assertEqual(a["ca"],D(800000)); self.assertEqual(a["ecart"],D(-50000))
 def test_deficit_brut_non_net(self):
    a=calculate(self.d); self.assertEqual(a["deficit_brut"],D(80000)); self.assertEqual(a["excedent"],D(30000))
 def test_marge_et_variations(self):
    a=calculate(self.d); self.assertEqual(a["marge"],D(344000)); self.assertEqual(a["marge_reference"],D(338000))
 def test_periode_incomparable(self):
    self.d["jours_reference"]=29
    with self.assertRaises(ValueError):calculate(self.d)
 def test_marge_inconnue(self):
    self.d["segments"][0]["cout_direct"]=None; self.assertIsNone(calculate(self.d)["marge"])
 def test_segment_duplique(self):
    self.d["segments"].append(self.d["segments"][0])
    with self.assertRaises(ValueError):calculate(self.d)
 def test_zero_objectif(self):
    for r in self.d["segments"]:r["objectif"]=0
    self.assertIsNone(calculate(self.d)["atteinte_pct"])
 def test_negative_cost(self):
    self.d["segments"][0]["cout_direct"]=-1
    with self.assertRaises(ValueError):calculate(self.d)
 def test_avoirs_negatifs(self):
    self.d["segments"][0]["ca"]=-100
    self.assertEqual(calculate(self.d)["ca"],D(329900))

if __name__=="__main__":unittest.main()
