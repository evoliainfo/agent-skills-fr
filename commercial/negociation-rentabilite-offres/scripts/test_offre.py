import unittest,json
from decimal import Decimal as D
from pathlib import Path
from offre import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestOffre(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_marge_offre(self):
    a=calculate(self.d);self.assertEqual(a["ca_net"],D(85000));self.assertEqual(a["contribution"],D(18300));self.assertFalse(a["respecte_marge"])
 def test_prix_plancher(self):
    a=calculate(self.d);self.assertEqual(a["prix_plancher_centime"],D("890.42"))
 def test_volume_compensateur(self):
    self.assertEqual(calculate(self.d)["quantite_equivalente"],164)
 def test_plancher_superieur_catalogue(self):
    self.d["prix_catalogue"]=800;self.assertIsNone(calculate(self.d)["remise_max_pct"])
 def test_cout_absent(self):
    self.d["cout_unitaire"]=None
    with self.assertRaises(ValueError):calculate(self.d)
 def test_denominateur_impossible(self):
    self.d["taux_marge_min"]=".98"
    with self.assertRaises(ValueError):calculate(self.d)
 def test_pas_de_vente_negative(self):
    self.d["remise"]=1
    with self.assertRaises(ValueError):calculate(self.d)
 def test_volume_non_compensable(self):
    self.d["remise"]=".50";self.assertIsNone(calculate(self.d)["quantite_equivalente"])
 def test_cout_fixe_non_multiplie(self):
    self.d["quantite"]=200
    self.assertEqual(calculate(self.d)["contribution"],D(41600))

 def test_prix_facturable_centime(self):
    self.d["prix_catalogue"]="1000.01"
    a=calculate(self.d)
    self.assertEqual(a["prix_net"],D("850.01"))
    self.assertEqual(a["ca_net"],D("85001.00"))
 def test_catalogue_non_centime(self):
    self.d["prix_catalogue"]="1000.001"
    with self.assertRaises(ValueError):calculate(self.d)
if __name__=="__main__":unittest.main()
