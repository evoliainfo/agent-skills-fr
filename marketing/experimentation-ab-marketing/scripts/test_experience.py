import unittest,json
from pathlib import Path
from experience import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Experience(unittest.TestCase):
 def test_rate(self):self.assertAlmostEqual(calculate(sample()).get("taux_B",0),.13,places=8)
 def test_effect(self):self.assertAlmostEqual(calculate(sample()).get("difference",0),.03,places=8)
 def test_ci(self):
  r=calculate(sample());self.assertAlmostEqual(r.get("ic95_difference",[0])[0],.021164,places=5)
 def test_ready(self):self.assertEqual(calculate(sample()).get("statut"),"soumettre_B")
 def test_planning(self):
  r=calculate(sample());self.assertTrue(3800<=r.get("effectif_min_approx_par_bras",0)<=4100)
 def test_guardrail(self):
  d=sample();d["B"]["evenements_indesirables"]=500;self.assertEqual(calculate(d).get("statut"),"garde_fou_en_echec")
 def test_guardrail_uncertain(self):
  d=sample();d["B"]["evenements_indesirables"]=250;self.assertEqual(calculate(d).get("statut"),"garde_fou_non_demontre")
 def test_srm(self):
  d=sample();d["B"]["n"]=12000;r=calculate(d);self.assertEqual(r.get("statut"),"invalide");self.assertLess(r["p_srm"],.01)
 def test_preplanned_stop(self):
  d=sample();d["duree_plan_atteinte"]=False;self.assertEqual(calculate(d).get("statut"),"incomplet")
 def test_data_quality(self):
  d=sample();d["donnees_valides"]=False;self.assertEqual(calculate(d).get("statut"),"invalide")
 def test_underpowered(self):
  d=sample();d["A"].update(n=1000,succes=100,evenements_indesirables=20);d["B"].update(n=1000,succes=150,evenements_indesirables=20);self.assertEqual(calculate(d).get("statut"),"incomplet")
 def test_not_practical(self):
  d=sample();d["effet_min_utile"]=.025;self.assertEqual(calculate(d).get("statut"),"non_concluant")
 def test_sparse(self):
  d=sample();d["B"]["evenements_indesirables"]=1;self.assertEqual(calculate(d).get("statut"),"effectifs_evenements_insuffisants")
 def test_bad_counts(self):
  d=sample();d["B"]["succes"]=10001
  with self.assertRaises(ValueError):calculate(d)
 def test_plan_invalid(self):
  d=sample();d["effectif_planifie_par_bras"]=100
  with self.assertRaises(ValueError):calculate(d)
if __name__=="__main__":unittest.main()
