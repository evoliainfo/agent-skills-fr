import unittest,json,pathlib,subprocess,sys
from prevision import calculate
P=pathlib.Path(__file__).resolve().parent.parent
def ex(n):return json.loads((P/"assets"/n).read_text(encoding="utf-8"))
class Forecast(unittest.TestCase):
    def setUp(self):self.s=ex("exemple-scenario.json");self.b=ex("exemple-backtest.json")
    def test_scenario(self):
        r=calculate(self.s);self.assertEqual((r["prudent"],r["central"],r["haut"]),(860000,883000,911000))
    def test_target_gaps(self):
        r=calculate(self.s);self.assertEqual((r["ecart_prudent"],r["ecart_central"],r["ecart_haut"]),(-40000,-17000,11000))
    def test_retard(self):
        self.s["donnees"]["secteurs"][0]["reste_central"]-=8000
        self.s["donnees"]["secteurs"][0]["reste_prudent"]-=8000
        self.assertEqual(calculate(self.s)["central"],875000)
    def test_incomplete(self):
        self.s["donnees"]["univers_complet"]=False;self.assertIsNone(calculate(self.s)["realise"])
    def test_unknown(self):
        self.s["donnees"]["secteurs"][0]["reste_central"]=None;self.assertIsNone(calculate(self.s)["central"])
    def test_order(self):
        self.s["donnees"]["secteurs"][0]["reste_central"]=0
        with self.assertRaises(ValueError):calculate(self.s)
    def test_negative_remaining(self):
        self.assertEqual(calculate(self.s)["secteurs"][2]["prudent"],202000)
    def test_duplicate(self):
        self.s["donnees"]["secteurs"].append(self.s["donnees"]["secteurs"][0])
        with self.assertRaises(ValueError):calculate(self.s)
    def test_backtest(self):
        r=calculate(self.b);self.assertAlmostEqual(float(r["prevision"]["wape_pct"]),5.6666666667);self.assertEqual(r["gain_mae"],16000)
    def test_bias(self):
        r=calculate(self.b);self.assertAlmostEqual(float(r["prevision"]["biais_pct"]),4.3333333333)
    def test_baseline(self):
        r=calculate(self.b);self.assertAlmostEqual(float(r["baseline"]["wape_pct"]),21.6666666667)
    def test_zero_actual(self):
        for x in self.b["donnees"]["periodes"]:x["realise"]=0
        r=calculate(self.b);self.assertIsNone(r["prevision"]["wape_pct"]);self.assertGreater(r["prevision"]["mae"],0)
    def test_mixed_horizon(self):
        self.b["donnees"]["periodes"][0]["horizon_jours"]=10
        with self.assertRaises(ValueError):calculate(self.b)
    def test_non_comparable(self):
        self.b["donnees"]["snapshots_anterieurs_et_comparables"]=False;self.assertIsNone(calculate(self.b)["resultats"])
    def test_null_actual(self):
        self.b["donnees"]["periodes"][0]["realise"]=None
        with self.assertRaises(ValueError):calculate(self.b)
    def test_unauthorized(self):
        self.b["autorise"]=False
        with self.assertRaises(ValueError):calculate(self.b)
    def test_stress_isolated(self):
        r=calculate(ex("exemple-stress.json"));self.assertEqual(r["central_stress"],875000);self.assertEqual(r["ecart_cible_stress"],-25000);self.assertEqual(r["prudent_initial"],860000)
    def test_stress_unknown_sector(self):
        d=ex("exemple-stress.json");d["donnees"]["chocs"][0]["code"]="INCONNU"
        with self.assertRaises(ValueError):calculate(d)
    def test_stress_incomplete(self):
        d=ex("exemple-stress.json");d["donnees"]["scenario"]["secteurs"][0]["reste_central"]=None
        self.assertIsNone(calculate(d)["central_stress"])
    def test_period_errors(self):
        r=calculate(self.b)["erreurs_periode"];self.assertEqual([x["erreur_prevision"] for x in r],[5000,10000,-2000])
    def test_cli(self):
        r=subprocess.run([sys.executable,str(P/"scripts/prevision.py"),str(P/"assets/exemple-scenario.json")],capture_output=True)
        self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)["central"],"883000.000000")
if __name__=="__main__":unittest.main(verbosity=2)
