import unittest,json
from pathlib import Path
from decimal import Decimal
from attribution import calculate
def sample():return json.loads((Path(__file__).parents[1]/"assets/exemple.json").read_text())
class Attribution(unittest.TestCase):
 def test_first_social(self):self.assertEqual(calculate(sample()).get("premier_contact",{}).get("SOCIAL",{}).get("commandes"),40)
 def test_last_search(self):self.assertEqual(calculate(sample()).get("dernier_contact",{}).get("SEARCH",{}).get("commandes"),70)
 def test_unknown(self):self.assertEqual(calculate(sample()).get("part_sans_parcours"),Decimal(".1"))
 def test_first_revenue(self):self.assertEqual(calculate(sample()).get("premier_contact",{}).get("SEARCH",{}).get("revenu"),6000)
 def test_last_revenue(self):self.assertEqual(calculate(sample()).get("dernier_contact",{}).get("SEARCH",{}).get("revenu"),14000)
 def test_conservation(self):
  r=calculate(sample());self.assertEqual(sum(v["commandes"] for v in r.get("premier_contact",{}).values()),100);self.assertEqual(sum(v["revenu"] for v in r["dernier_contact"].values()),20000)
 def test_platform_overlap(self):self.assertEqual(calculate(sample()).get("ecart_brut_declarations"),50)
 def test_noncomparable_declarations(self):
  d=sample();d["declarations_comparables"]=False;r=calculate(d);self.assertTrue(r.get("reconcilie",False));self.assertIsNone(r["ecart_brut_declarations"])
 def test_crm_count(self):
  d=sample();d["controle_commandes"]=101;r=calculate(d);self.assertFalse(r.get("reconcilie",True));self.assertIsNone(r["premier_contact"])
 def test_crm_revenue(self):
  d=sample();d["controle_revenu"]=19999;r=calculate(d);self.assertFalse(r.get("reconcilie",True));self.assertIsNone(r["dernier_contact"])
 def test_paths_not_disjoint(self):
  d=sample();d["parcours_exhaustifs_disjoints"]=False;r=calculate(d);self.assertFalse(r.get("reconcilie",True));self.assertIsNone(r["part_sans_parcours"])
 def test_direct_is_not_unknown(self):self.assertEqual(calculate(sample()).get("dernier_contact",{}).get("DIRECT",{}).get("commandes"),20)
 def test_unknown_channel_reserved(self):
  d=sample();d["parcours"][0]["canaux"]=["INCONNU"]
  with self.assertRaises(ValueError):calculate(d)
 def test_negative_net_adjustment(self):
  d=sample();d["parcours"][3]["revenu_net"]=-100;d["controle_revenu"]=17900;self.assertEqual(calculate(d).get("dernier_contact",{}).get("INCONNU",{}).get("revenu"),-100)
if __name__=="__main__":unittest.main()
