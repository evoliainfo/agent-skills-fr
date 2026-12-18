import unittest,json,pathlib,subprocess,sys,itertools,random
from arbitrage import calculate
P=pathlib.Path(__file__).resolve().parent.parent
def ex(n):return json.loads((P/"assets"/n).read_text(encoding="utf-8"))
class Arbitrage(unittest.TestCase):
    def setUp(self):self.i=ex("exemple-investissement.json");self.p=ex("exemple-pilote.json")
    def test_selection(self):
        r=calculate(self.i);self.assertEqual(r["selection"],["FORMATION","LOGISTIQUE","SERVICE_A"]);self.assertEqual(r["resultat_central"],17500)
    def test_budget(self):
        r=calculate(self.i);self.assertEqual(r["reserve_obligatoire"]+r["cout_initiatives"]+r["budget_restant"],20000)
    def test_floor(self):
        self.i["donnees"]["plancher_prudent"]=1500;r=calculate(self.i);self.assertGreaterEqual(r["resultat_prudent"],1500);self.assertEqual(r["resultat_central"],11500)
    def test_mandatory(self):
        self.i["donnees"]["reserve_obligatoire"]=25000;self.assertEqual(calculate(self.i)["manque"],5000)
    def test_nonadditive(self):
        self.i["donnees"]["effets_non_redondants"]=False;self.assertIsNone(calculate(self.i)["selection"])
    def test_unapproved(self):self.assertIn("NON_VALIDE",calculate(self.i)["exclues"])
    def test_exclusive(self):
        self.assertFalse({"SERVICE_A","SERVICE_B"}.issubset(calculate(self.i)["selection"]))
    def test_no_feasible(self):
        self.i["donnees"]["plancher_prudent"]=100000;self.assertIsNone(calculate(self.i)["selection"])
    def test_all_negative(self):
        for x in self.i["donnees"]["initiatives"]:x.update(contribution_prudente=0,contribution_centrale=0,contribution_haute=0)
        self.assertEqual(calculate(self.i)["selection"],[])
    def test_negative_cost(self):
        self.i["donnees"]["initiatives"][0]["cout"]=-1
        with self.assertRaises(ValueError):calculate(self.i)
    def test_bad_order(self):
        self.i["donnees"]["initiatives"][0]["contribution_centrale"]=0
        with self.assertRaises(ValueError):calculate(self.i)
    def test_duplicate(self):
        self.i["donnees"]["initiatives"].append(self.i["donnees"]["initiatives"][0])
        with self.assertRaises(ValueError):calculate(self.i)
    def test_unauthorized(self):
        self.i["autorise"]=False
        with self.assertRaises(ValueError):calculate(self.i)
    def test_pilot(self):self.assertEqual(calculate(self.p)["difference_evolutions"],9)
    def test_pilot_non_comparable(self):
        self.p["donnees"]["bases_comparables_tendances_examinees"]=False;self.assertIsNone(calculate(self.p)["difference_evolutions"])
    def test_pilot_negative(self):
        self.p["donnees"]["apres_pilote"]=60;self.assertEqual(calculate(self.p)["difference_evolutions"],-15)
    def test_portfolio_oracle(self):
        rng=random.Random(314)
        for _ in range(60):
            rows=[]
            for idx in range(5):
                c=rng.randint(1,5);lo=rng.randint(0,6);mid=lo+rng.randint(0,5)
                rows.append(dict(code=f"A{idx}",eligible_confirmee=idx!=4,groupe_exclusif="G" if idx<2 else None,cout=c,contribution_prudente=lo,contribution_centrale=mid,contribution_haute=mid+1))
            d=dict(budget=9,reserve_obligatoire=1,plancher_prudent=0,effets_non_redondants=True,initiatives=rows)
            outcomes=[]
            for bits in itertools.product((False,True),repeat=4):
                if bits[0] and bits[1]:continue
                chosen=[r for r,t in zip(rows,bits) if t]
                cost=sum(r["cout"] for r in chosen);low=sum(r["contribution_prudente"]-r["cout"] for r in chosen)
                if cost<=8 and low>=0:outcomes.append(sum(r["contribution_centrale"]-r["cout"] for r in chosen))
            self.assertEqual(calculate(dict(autorise=True,mode="portefeuille",donnees=d))["resultat_central"],max(outcomes))
    def test_cli(self):
        r=subprocess.run([sys.executable,str(P/"scripts/arbitrage.py"),str(P/"assets/exemple-investissement.json")],capture_output=True)
        self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)["resultat_central"],"17500.000000")
if __name__=="__main__":unittest.main(verbosity=2)
