import unittest,json
from decimal import Decimal as D
from pathlib import Path
from risque import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestRisque(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_taux(self):
    a=calculate(self.d);r=a["fournisseurs"][0];self.assertEqual(r["otif_pct"],D(88));self.assertEqual(r["rejets_pct"],D(3));self.assertIn("otif_sous_cible",r["alertes"]);self.assertIn("rejets_hors_cible",r["alertes"])
 def test_concentration(self):
    self.assertEqual(calculate(self.d)["fournisseurs"][0]["part_depense_pct"],D(55))
 def test_risque_critique(self):
    a=calculate(self.d);self.assertIn("continuite_non_demontree",a["fournisseurs"][0]["alertes"]);self.assertIn("qualification_non_demontree",a["fournisseurs"][2]["alertes"])
 def test_aucun_denominateur(self):
    r=calculate(self.d)["fournisseurs"][2];self.assertIsNone(r["otif_pct"]);self.assertIsNone(r["rejets_pct"]);self.assertIn("otif_inconnu",r["alertes"])
 def test_rejets_superieurs(self):
    self.d["fournisseurs"][0]["unites_rejetees"]=4001
    with self.assertRaises(ValueError):calculate(self.d)
 def test_otif_superieur(self):
    self.d["fournisseurs"][0]["lignes_otif"]=101
    with self.assertRaises(ValueError):calculate(self.d)
 def test_non_critique_pas_de_blocage_continuite(self):
    self.d["fournisseurs"][1]["alternative_prete"]="non"
    self.assertNotIn("continuite_non_demontree",calculate(self.d)["fournisseurs"][1]["alertes"])
 def test_zero_depense(self):
    for r in self.d["fournisseurs"]:r["depense"]=0
    self.assertIsNone(calculate(self.d)["fournisseurs"][0]["part_depense_pct"])
 def test_manquant_qualification(self):
    self.d["fournisseurs"][0]["qualification"]=None
    with self.assertRaises(ValueError):calculate(self.d)

 def test_ratio_precision(self):
    self.d["fournisseurs"][0].update(lignes_dues=3,lignes_otif=1)
    self.assertEqual(calculate(self.d)["fournisseurs"][0]["otif_pct"],D(1)/D(3)*100)
if __name__=="__main__":unittest.main()
