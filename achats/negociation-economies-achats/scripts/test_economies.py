import unittest,json
from decimal import Decimal as D
from pathlib import Path
from economies import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestEconomies(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_prix_volume(self):
    a=calculate(self.d);self.assertEqual(a["variation_volume"],D(-20000));self.assertEqual(a["variation_prix"],D(-6000));self.assertEqual(a["variation_totale_avec_transition"],D(-25200))
 def test_economie_normalisee(self):
    a=calculate(self.d);self.assertEqual(a["economie_prix_brute"],D(6000));self.assertEqual(a["economie_nette_realisee"],D(5200))
 def test_avoidance_non_additive(self):
    self.assertEqual(calculate(self.d)["ecart_offre_initiale"],D(16000))
 def test_non_verifie(self):
    self.d["realise_verifie"]=False;a=calculate(self.d);self.assertIsNone(a["economie_nette_realisee"]);self.assertEqual(a["economie_nette_conditionnelle"],D(5200))
 def test_non_comparable(self):
    self.d["comparable"]=False
    with self.assertRaises(ValueError):calculate(self.d)
 def test_initiale_inconnue(self):
    self.d["cout_unitaire_offre_initiale"]=None;self.assertIsNone(calculate(self.d)["ecart_offre_initiale"])
 def test_transition_depasse(self):
    self.d["cout_transition"]=7000;self.assertEqual(calculate(self.d)["economie_nette_realisee"],D(-1000))
 def test_zero_volume(self):
    self.d["quantite_actuelle"]=0;self.assertEqual(calculate(self.d)["economie_nette_realisee"],D(-800))
 def test_negatif_refuse(self):
    self.d["cout_unitaire_actuel"]=-1
    with self.assertRaises(ValueError):calculate(self.d)

if __name__=="__main__":unittest.main()
