import unittest,json
from pathlib import Path
from risques import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Risques(unittest.TestCase):
 def test_inherent(self):self.assertEqual(calculate(sample()).get("lignes",{}).get("R1",{}).get("exposition_initiale"),20000)
 def test_residual(self):self.assertEqual(calculate(sample()).get("lignes",{}).get("R1",{}).get("exposition_residuelle"),6000)
 def test_unknown_no_total(self):
  r=calculate(sample());self.assertIsNone(r.get("total_residuel"));self.assertEqual(r.get("risques_non_quantifies"),["R2"])
 def test_incident_separate(self):self.assertEqual(calculate(sample()).get("cout_incidents_connu"),15000)
 def test_overdue(self):self.assertEqual(calculate(sample()).get("actions_en_retard"),["R1"])
 def test_missing_owner(self):self.assertEqual(calculate(sample()).get("sans_responsable"),["R2"])
 def test_not_verified(self):
  d=sample();d["risques"][0].update(mesure_verifiee=False,preuve=None);self.assertEqual(calculate(d).get("lignes",{}).get("R1",{}).get("exposition_residuelle"),20000)
 def test_verified_without_proof(self):
  d=sample();d["risques"][0]["preuve"]=None
  with self.assertRaises(ValueError):calculate(d)
 def test_probability_limit(self):
  d=sample();d["risques"][0]["probabilite"]=1.1
  with self.assertRaises(ValueError):calculate(d)
 def test_complete_total(self):
  d=sample();d["risques"].pop(1);self.assertEqual(calculate(d).get("total_residuel"),6000)
 def test_redundant_impacts(self):
  d=sample();d["risques"].pop(1);d["impacts_non_redondants"]=False;r=calculate(d);self.assertIsNone(r.get("total_residuel"));self.assertEqual(r.get("risques_non_quantifies"),[])
 def test_incident_probability_invalid(self):
  d=sample();d["risques"][2]["probabilite"]=.5
  with self.assertRaises(ValueError):calculate(d)
 def test_incident_overlap(self):
  d=sample();d["impacts_non_redondants"]=False;r=calculate(d);self.assertIsNone(r.get("cout_incidents_connu"));self.assertFalse(r.get("incidents_complets",True))
if __name__=="__main__":unittest.main()
