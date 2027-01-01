import unittest,json
from pathlib import Path
from planning import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Planning(unittest.TestCase):
 def test_reference(self):self.assertEqual(calculate(sample()).get("duree_reference"),15)
 def test_forecast(self):self.assertEqual(calculate(sample()).get("jour_fin_prevu"),16)
 def test_late(self):self.assertEqual(calculate(sample()).get("ecart_cible"),1)
 def test_critical(self):self.assertEqual(calculate(sample()).get("critiques"),["B","D"])
 def test_slack(self):self.assertEqual(calculate(sample()).get("taches",{}).get("C",{}).get("marge_totale"),6)
 def test_delay_critical(self):
  d=sample();d["taches"][1]["reste"]=10;self.assertEqual(calculate(d).get("jour_fin_prevu"),18)
 def test_delay_noncritical(self):
  d=sample();d["taches"][2]["reste"]=6;self.assertEqual(calculate(d).get("jour_fin_prevu"),16)
 def test_cycle(self):
  d=sample();d["taches"][0]["predecesseurs"]=["D"]
  with self.assertRaises(ValueError):calculate(d)
 def test_unknown_dependency(self):
  d=sample();d["taches"][1]["predecesseurs"]=["X"]
  with self.assertRaises(ValueError):calculate(d)
 def test_completed_remaining(self):
  d=sample();d["taches"][0]["reste"]=1
  with self.assertRaises(ValueError):calculate(d)
 def test_started_before_predecessor(self):
  d=sample();d["taches"][3]["etat"]="en_cours"
  with self.assertRaises(ValueError):calculate(d)
 def test_unknown_remaining(self):
  d=sample();d["taches"][1]["reste"]=None
  with self.assertRaises(ValueError):calculate(d)
 def test_all_done(self):
  d=sample()
  for t in d["taches"]:t.update(etat="termine",reste=0)
  r=calculate(d);self.assertEqual(r.get("jour_fin_prevu"),5);self.assertEqual(r.get("critiques"),[])
if __name__=="__main__":unittest.main()
