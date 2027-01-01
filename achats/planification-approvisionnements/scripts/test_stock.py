import unittest,json
from decimal import Decimal as D
from pathlib import Path
from stock import calculate
ASSETS=Path(__file__).resolve().parents[1]/"assets"
class TestStock(unittest.TestCase):
 def setUp(self):self.d=json.loads((ASSETS/"exemple.json").read_text(encoding="utf-8"))

 def test_projection(self):
    a=calculate(self.d)["articles"][0];self.assertEqual(a["projection_sans_commande"],[60,30,0,-30,-60,10,-20])
 def test_qte_et_arrondi(self):
    a=calculate(self.d)["articles"][0];self.assertEqual(a["besoin"],90);self.assertEqual(a["commande_suggeree"],100);self.assertEqual(a["cout_indicatif"],D(1200))
 def test_rupture_avant_reception(self):
    self.d["articles"][0]["stock_disponible"]=60;a=calculate(self.d)["articles"][0];self.assertEqual(a["premier_jour_rupture"],3);self.assertTrue(a["urgence_avant_delai"])
 def test_nonconfirmee_ignoree(self):
    a=calculate(self.d)["articles"][0];self.assertEqual(a["receptions_non_confirmees"],["R2"])
 def test_capacite_commande(self):
    self.d["articles"][0]["maximum_commande"]=80;a=calculate(self.d)["articles"][0];self.assertIsNone(a["commande_suggeree"]);self.assertEqual(a["statut"],"quantite_non_faisable")
 def test_moq_multiple(self):
    a=self.d["articles"][0];a["stock_disponible"]=150;a["minimum_commande"]=55;self.assertEqual(calculate(self.d)["articles"][0]["commande_suggeree"],60)
 def test_stock_suffisant(self):
    self.d["articles"][0]["stock_disponible"]=300;self.assertEqual(calculate(self.d)["articles"][0]["commande_suggeree"],0)
 def test_horizon_trop_court(self):
    self.d["articles"][0]["delai_jours"]=8
    with self.assertRaises(ValueError):calculate(self.d)
 def test_double_reception(self):
    self.d["articles"][0]["receptions"].append(self.d["articles"][0]["receptions"][0])
    with self.assertRaises(ValueError):calculate(self.d)
 def test_demande_nulle(self):
    a=self.d["articles"][0];a["demande_journaliere"]=[0]*7;a["stock_disponible"]=0;a["receptions"]=[];r=calculate(self.d)["articles"][0];self.assertEqual(r["statut"],"demande_nulle_a_revoir");self.assertIsNone(r["commande_suggeree"])

 def test_backlog_initial(self):
    a=self.d["articles"][0];a["stock_disponible"]=-10
    self.assertEqual(calculate(self.d)["articles"][0]["premier_jour_rupture"],0)
 def test_alerte_securite_avant_reception(self):
    a=calculate(self.d)["articles"][0]
    self.assertEqual(a["premier_jour_sous_securite"],3)
    self.assertTrue(a["securite_entamee_avant_delai"])
if __name__=="__main__":unittest.main()
