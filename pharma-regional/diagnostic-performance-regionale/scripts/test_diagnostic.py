import unittest,json,pathlib,copy,subprocess,sys
from decimal import Decimal
from diagnostic import calculate,diagnostic,bridge
from commun import dec,no_duplicates
P=pathlib.Path(__file__).resolve().parent.parent
def example(n):return json.loads((P/"assets"/n).read_text(encoding="utf-8"))
class Diagnostic(unittest.TestCase):
    def setUp(self):self.d=example("exemple-diagnostic.json");self.p=example("exemple-pont.json")
    def test_region(self):
        r=calculate(self.d);self.assertEqual((r["ca"],r["objectif"],r["ecart"]),(850000,900000,-50000))
    def test_bridge_deficit(self):
        r=calculate(self.d);self.assertEqual((r["deficit_brut"],r["excédents"]),(55000,5000));self.assertEqual(r["excédents"]-r["deficit_brut"],r["ecart"])
    def test_shares(self):
        r=calculate(self.d);self.assertEqual(r["secteurs"][2]["part_deficit_brut_pct"],0);self.assertAlmostEqual(sum(x["part_deficit_brut_pct"] for x in r["secteurs"]),100)
    def test_pdm_unknown(self):self.assertIsNone(calculate(self.d)["pdm_region_pct"])
    def test_pdm_weighted(self):
        self.d["donnees"]["marche_regional_comparable"]=True
        for i,r in enumerate(self.d["donnees"]["secteurs"]):r.update(sellout=(i+1)*10,marche=(i+1)*100,comparable_marche=True)
        self.assertEqual(calculate(self.d)["pdm_region_pct"],10)
    def test_pdm_cross_sector_not_comparable(self):
        for r in self.d["donnees"]["secteurs"]:r.update(sellout=10,marche=100,comparable_marche=True)
        self.assertIsNone(calculate(self.d)["pdm_region_pct"])
    def test_pdm_over(self):
        self.d["donnees"]["secteurs"][0].update(sellout=11,marche=10,comparable_marche=True)
        with self.assertRaises(ValueError):calculate(self.d)
    def test_incomplete(self):
        self.d["donnees"]["univers_complet"]=False;r=calculate(self.d);self.assertIsNone(r["ca"]);self.assertIsNone(r["secteurs"][0]["part_deficit_brut_pct"])
    def test_unknown_ca(self):
        self.d["donnees"]["secteurs"][0]["ca"]=None;self.assertIsNone(calculate(self.d)["deficit_brut"])
    def test_noncomparable_ref(self):
        self.d["donnees"]["secteurs"][0]["comparable_reference"]=False;self.assertIsNone(calculate(self.d)["croissance_pct"])
    def test_zero_goal(self):
        self.d["donnees"]["secteurs"][0]["objectif"]=0;self.assertIsNone(calculate(self.d)["secteurs"][0]["atteinte_pct"])
    def test_duplicate(self):
        self.d["donnees"]["secteurs"].append(self.d["donnees"]["secteurs"][0])
        with self.assertRaises(ValueError):calculate(self.d)
    def test_unauthorized(self):
        self.d["autorise"]=False
        with self.assertRaises(ValueError):calculate(self.d)
    def test_price_volume_mix(self):
        r=calculate(self.p);self.assertEqual((r["volume"],r["mix"],r["prix"],r["variation"]),(-3000,-3000,600,-5400))
    def test_reconciliation(self):
        r=calculate(self.p);self.assertEqual(sum(r[k] for k in ("volume","mix","prix","residu_arrondi")),r["variation"])
    def test_entry(self):
        self.p["donnees"]["produits"][0]["q0"]=0;self.assertIsNone(calculate(self.p)["pont"])
    def test_exit(self):
        self.p["donnees"]["produits"][0]["q1"]=0;self.assertIsNone(calculate(self.p)["pont"])
    def test_noncomparable_units(self):
        self.p["donnees"]["perimetre_stable_unites_homogenes"]=False;self.assertEqual(calculate(self.p)["statut"],"non_comparable")
    def test_negative_volume(self):
        self.p["donnees"]["produits"][0]["q1"]=-1
        with self.assertRaises(ValueError):calculate(self.p)
    def test_float_quantity(self):
        self.p["donnees"]["produits"][0]["q1"]=10.5
        with self.assertRaises(ValueError):calculate(self.p)
    def test_rounded_residual(self):
        self.p["donnees"]["produits"][0].update(q0=7,q1=11,p0="1.234567",p1="2.345678")
        r=calculate(self.p);self.assertEqual(sum(r[k] for k in ("volume","mix","prix","residu_arrondi")),r["variation"])
    def test_dec_invalid(self):
        for x in (True,"NaN","Infinity","0.0000001",-1):
            with self.subTest(x=x),self.assertRaises((ValueError,ArithmeticError)):dec(x)
    def test_duplicate_json(self):
        with self.assertRaises(ValueError):no_duplicates([("x",1),("x",2)])
    def test_schema(self):
        self.d["donnees"]["secteurs"][0]["nom"]="X"
        with self.assertRaises(ValueError):calculate(self.d)
    def test_cli(self):
        r=subprocess.run([sys.executable,str(P/"scripts/diagnostic.py"),str(P/"assets/exemple-diagnostic.json")],capture_output=True)
        self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)["excédents"],"5000.000000")
if __name__=="__main__":unittest.main(verbosity=2)
