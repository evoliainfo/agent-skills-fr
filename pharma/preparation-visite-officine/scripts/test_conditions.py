import importlib.util,json,pathlib,unittest,subprocess,sys
p=pathlib.Path(__file__).with_name("calcul-conditions.py")
spec=importlib.util.spec_from_file_location("conditions",p)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Conditions(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((p.parent.parent/"assets/exemple-conditions.json").read_text(encoding="utf-8"))
    def test_stack(self):
        r=m.compute(self.d);self.assertEqual(r["prix_net_unitaire_ht_arrondi"],"8.55");self.assertEqual(r["total_ht"],"171.00");self.assertEqual(r["remise_equivalente_pct"],"14.5000")
    def test_round_unit(self):
        self.assertEqual(m.compute(dict(self.d,prix_base_ht="1.005",remises_pct=[],quantite=3))["total_ht"],"3.03")
    def test_round_line(self):
        self.assertEqual(m.compute(dict(self.d,prix_base_ht="1.005",remises_pct=[],quantite=3,arrondi="ligne"))["total_ht"],"3.02")
    def test_fees(self):
        self.assertEqual(m.compute(dict(self.d,frais_ht="10.00"))["total_ht"],"181.00")
    def test_zero(self):
        self.assertIsNone(m.compute(dict(self.d,prix_base_ht=0))["remise_equivalente_pct"])
    def test_full_discount(self):
        self.assertEqual(m.compute(dict(self.d,remises_pct=[100]))["total_ht"],"0.00")
    def test_rejected_discount(self):
        with self.assertRaises(ValueError):m.compute(dict(self.d,remises_pct=[101]))
    def test_rejected_quantity(self):
        with self.assertRaises(ValueError):m.compute(dict(self.d,quantite=2.5))
    def test_rejected_bool(self):
        with self.assertRaises(ValueError):m.compute(dict(self.d,prix_base_ht=True))
    def test_unapproved(self):
        with self.assertRaises(ValueError):m.compute(dict(self.d,conditions_validees=False))
    def test_bad_rounding(self):
        with self.assertRaises(ValueError):m.compute(dict(self.d,arrondi="unknown"))
    def test_bad_schema(self):
        with self.assertRaises(ValueError):m.compute(dict(self.d,client="nom"))
    def test_cli(self):
        r=subprocess.run([sys.executable,str(p),str(p.parent.parent/"assets/exemple-conditions.json")],capture_output=True,text=True,encoding="utf-8")
        self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)["total_ht"],"171.00")
    def test_excess_precision(self):
        with self.assertRaises(ValueError):m.compute(dict(self.d,prix_base_ht="0.0000001"))
    def test_nan(self):
        with self.assertRaises(ValueError):m.compute(dict(self.d,prix_base_ht="NaN"))
if __name__=="__main__":unittest.main(verbosity=2)
