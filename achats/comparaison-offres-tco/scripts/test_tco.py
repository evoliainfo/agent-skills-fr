import unittest,json
from decimal import Decimal as D
from pathlib import Path
from tco import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestTco(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_choix_tco(self):
    a=calculate(self.d);self.assertEqual(a["meilleur_tco"],["B"]);r={r["code"]:r for r in a["offres"]};self.assertEqual(r["A"]["tco_nominal"],D(115000));self.assertEqual(r["B"]["tco_nominal"],D(104000))
 def test_ineligible(self):
    a=calculate(self.d);r={r["code"]:r for r in a["offres"]};self.assertFalse(r["C"]["eligible"])
 def test_capacite(self):
    self.d["offres"][1]["annees"][0]["capacite"]=900;self.assertEqual(calculate(self.d)["meilleur_tco"],["A"])
 def test_inconnu(self):
    self.d["offres"][1]["annees"][0]["qualite"]=None;a=calculate(self.d);self.assertEqual(a["meilleur_tco"],["A"]);self.assertFalse(a["comparaison_complete"])
 def test_actualisation(self):
    self.d["taux_actualisation"]="0.10";a=calculate(self.d);r={r["code"]:r for r in a["offres"]};self.assertEqual(r["A"]["tco_actualise"],D(105000));self.assertEqual(r["B"]["tco_actualise"],D(102000)/D("1.1")+2000)
 def test_sortie_et_residuel(self):
    self.d["offres"][0]["cout_sortie"]=2000;self.d["offres"][0]["valeur_residuelle"]=5000;a=calculate(self.d);self.assertEqual(a["offres"][0]["tco_nominal"],D(112000))
 def test_horizon_incomplet(self):
    self.d["horizon_ans"]=2;self.d["volumes"]=[1000,1000]
    with self.assertRaises(ValueError):calculate(self.d)
 def test_absence_eligible(self):
    for o in self.d["offres"]:o["qualifie"]=False
    self.assertEqual(calculate(self.d)["meilleur_tco"],[])
 def test_egalite(self):
    b=self.d["offres"][0].copy();b["code"]="D";self.d["offres"]=[self.d["offres"][0],b]
    self.assertEqual(calculate(self.d)["meilleur_tco"],["A","D"])

if __name__=="__main__":unittest.main()
