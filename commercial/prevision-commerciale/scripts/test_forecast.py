import unittest,json
from decimal import Decimal as D
from pathlib import Path
from forecast import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestForecast(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_scenarios(self):
    a=calculate(self.d);self.assertEqual(a["bas"],D(490000));self.assertEqual(a["central"],D(664000));self.assertEqual(a["haut"],D(838000))
 def test_stress_isole(self):
    a=calculate(self.d);self.assertEqual(a["central_stresse"],D(484000));self.assertEqual(a["central"],D(664000))
 def test_ordre(self):
    self.d["opportunites"][0]["bas"]="0.9"
    with self.assertRaises(ValueError):calculate(self.d)
 def test_prob_absent(self):
    self.d["opportunites"][0]["central"]=None
    with self.assertRaises(ValueError):calculate(self.d)
 def test_stress_hors_horizon(self):
    self.d["retard_central"]="D"
    with self.assertRaises(ValueError):calculate(self.d)
 def test_backtest(self):
    a=calculate(json.loads((ASSETS/"exemple-backtest.json").read_text()));self.assertEqual(a["mae"],D(35000)/3);self.assertEqual(a["wape_pct"],D(35000)/300000*100);self.assertEqual(a["baseline_wape_pct"],D(20));self.assertEqual(a["biais_pct"],D(-15000)/300000*100)
 def test_backtest_horizon_melange(self):
    d=json.loads((ASSETS/"exemple-backtest.json").read_text());d["periodes"][1]["horizon_jours"]=60
    with self.assertRaises(ValueError):calculate(d)
 def test_backtest_reel_zero(self):
    d=json.loads((ASSETS/"exemple-backtest.json").read_text())
    for r in d["periodes"]:r["reel"]=0
    self.assertIsNone(calculate(d)["wape_pct"])
 def test_date_passee_non_incluse(self):
    self.d["retard_central"]=None;self.d["opportunites"][0]["cloture"]="2026-12-31";self.assertEqual(calculate(self.d)["central"],D(524000))

if __name__=="__main__":unittest.main()
