import unittest,json
from decimal import Decimal as D
from pathlib import Path
from pipeline import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestPipeline(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_perimetre(self):
    a=calculate(self.d);self.assertEqual(a["pipeline_brut"],D(1090000));self.assertEqual(a["pipeline_credible"],D(650000));self.assertEqual(a["gap"],D(600000))
 def test_ponderation(self):
    a=calculate(self.d);self.assertEqual(a["pipeline_pondere_credible"],D(320000));self.assertEqual(a["gap_apres_pondere"],D(280000))
 def test_alerte_inactivite(self):
    r={r["code"]:r for r in calculate(self.d)["opportunites"]};self.assertIn("inactive",r["C"]["alertes"]);self.assertIn("sans_action",r["C"]["alertes"]);self.assertIn("hors_periode",r["D"]["alertes"])
 def test_historique_absent(self):
    self.d["historique"]=self.d["historique"][:1];self.assertIsNone(calculate(self.d)["pipeline_pondere_credible"])
 def test_historique_nul(self):
    self.d["historique"][0].update(gagne=0,clos=0);self.assertIsNone(calculate(self.d)["pipeline_pondere_credible"])
 def test_win_rate_invalid(self):
    self.d["historique"][0]["gagne"]=700000
    with self.assertRaises(ValueError):calculate(self.d)
 def test_gap_atteint(self):
    self.d["acquis"]=950000;a=calculate(self.d);self.assertEqual(a["gap"],0);self.assertIsNone(a["couverture_brute"])
 def test_action_passee(self):
    self.d["opportunites"][0]["prochaine_action"]="2026-12-30"
    self.assertEqual(calculate(self.d)["pipeline_credible"],D(300000))
 def test_duplicate_deal(self):
    self.d["opportunites"].append(self.d["opportunites"][0])
    with self.assertRaises(ValueError):calculate(self.d)
 def test_dupe_history(self):
    self.d["historique"].append(self.d["historique"][0])
    with self.assertRaises(ValueError):calculate(self.d)
 def test_qualification(self):
    self.d["opportunites"][1]["qualifie"]=False;self.assertEqual(calculate(self.d)["pipeline_credible"],D(350000))

if __name__=="__main__":unittest.main()
