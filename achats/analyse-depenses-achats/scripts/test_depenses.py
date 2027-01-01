import unittest,json
from decimal import Decimal as D
from pathlib import Path
from depenses import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestDepenses(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_reconciliation(self):
    a=calculate(self.d);self.assertEqual(a["net"],D(1000000));self.assertEqual(a["ecart_source"],0)
 def test_avoirs(self):
    a=calculate(self.d);self.assertEqual(a["factures"],D(1010000));self.assertEqual(a["avoirs"],D(10000))
 def test_couverture_connue(self):
    a=calculate(self.d);self.assertEqual(a["sous_contrat_pct"],D(65));self.assertEqual(a["hors_contrat_pct"],D(20));self.assertEqual(a["inconnu_pct"],D(15))
 def test_concentration_par_fournisseur(self):
    a=calculate(self.d);self.assertEqual(a["fournisseurs"][0]["code"],"F1");self.assertEqual(a["fournisseurs"][0]["part_pct"],D(55))
 def test_ecart_source_bloque_ratios(self):
    self.d["total_source"]=999000;a=calculate(self.d);self.assertIsNone(a["sous_contrat_pct"]);self.assertEqual(a["statut"],"ecart_source")
 def test_source_absente(self):
    self.d["total_source"]=None;self.assertEqual(calculate(self.d)["statut"],"source_inconnue")
 def test_avoir_superieur_au_poste(self):
    self.d["lignes"][3]["avoirs"]=200000;self.d["total_source"]=800000;a=calculate(self.d);self.assertEqual(a["net"],D(800000));self.assertIsNone(a["inconnu_pct"])
 def test_duplicate(self):
    self.d["lignes"].append(self.d["lignes"][0])
    with self.assertRaises(ValueError):calculate(self.d)
 def test_mauvaise_base(self):
    self.d["base"]="COMMANDES"
    with self.assertRaises(ValueError):calculate(self.d)

if __name__=="__main__":unittest.main()
