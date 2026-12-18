import unittest,json,pathlib,copy,subprocess,sys,random,itertools
from allocation import calculate
P=pathlib.Path(__file__).resolve().parent.parent
class Allocation(unittest.TestCase):
    def setUp(self):self.d=json.loads((P/"assets/exemple-allocation.json").read_text(encoding="utf-8"))
    def test_example(self):
        r=calculate(self.d);self.assertEqual((r["deficit_avant"],r["deficit_apres"],r["renfort_utilise"]),(51,27,24))
        self.assertEqual({x["code"]:x["renfort"] for x in r["secteurs"]},{"NORD":10,"SUD":12,"EST":0,"OUEST":2})
    def test_minima(self):
        self.assertTrue(all(x["service_apres"]>=x["minimum_service"] for x in calculate(self.d)["secteurs"]))
    def test_pool_short(self):
        self.d["renfort_disponible"]=17;self.assertIsNone(calculate(self.d)["allocation"])
    def test_local_cap(self):
        self.d["secteurs"][0]["plafond_renfort"]=9;self.assertEqual(calculate(self.d)["secteurs_plafond_incompatible"],["NORD"])
    def test_unused(self):
        self.d["renfort_disponible"]=100;self.assertGreater(calculate(self.d)["renfort_libre"],0)
    def test_min_over_demand(self):
        self.d["secteurs"][0]["minimum_service"]=101
        with self.assertRaises(ValueError):calculate(self.d)
    def test_duplicate(self):
        self.d["secteurs"].append(self.d["secteurs"][0])
        with self.assertRaises(ValueError):calculate(self.d)
    def test_zero_local(self):
        self.d["secteurs"][0]["capacite_locale"]=0;self.assertEqual(calculate(self.d)["statut"],"minima_incompatibles")
    def test_negative(self):
        self.d["secteurs"][0]["charge"]=-1
        with self.assertRaises(ValueError):calculate(self.d)
    def test_unknown(self):
        self.d["secteurs"][0]["charge"]=None
        with self.assertRaises(ValueError):calculate(self.d)
    def test_weights(self):
        self.d["secteurs"][0]["priorite"]=0
        with self.assertRaises(ValueError):calculate(self.d)
    def test_bool(self):
        self.d["renfort_disponible"]=True
        with self.assertRaises(ValueError):calculate(self.d)
    def test_unauthorized(self):
        self.d["autorise"]=False
        with self.assertRaises(ValueError):calculate(self.d)
    def test_order_independent(self):
        r=calculate(self.d);self.d["secteurs"].reverse();s=calculate(self.d)
        self.assertEqual({x["code"]:x["renfort"] for x in r["secteurs"]},{x["code"]:x["renfort"] for x in s["secteurs"]})
    def test_small_oracle(self):
        # 100 seeded instances, independent exhaustive integer allocation oracle.
        rng=random.Random(40)
        for _ in range(100):
            rows=[]
            for c in ("A","B","C"):
                demand=rng.randint(1,6);local=rng.randint(0,demand)
                rows.append(dict(code=c,charge=demand,capacite_locale=local,minimum_service=rng.randint(0,demand),plafond_renfort=rng.randint(0,6),priorite=rng.randint(1,3)))
            pool=rng.randint(0,9);d=dict(autorise=True,bloc_minutes=60,renfort_disponible=pool,secteurs=rows)
            valid=[]
            for x in itertools.product(*(range(r["plafond_renfort"]+1) for r in rows)):
                if sum(x)>pool or any(r["capacite_locale"]+a<r["minimum_service"] or a>max(0,r["charge"]-r["capacite_locale"]) for a,r in zip(x,rows)):continue
                valid.append(sum(max(0,r["charge"]-r["capacite_locale"]-a)*r["priorite"] for r,a in zip(rows,x)))
            result=calculate(d)
            if valid:self.assertEqual(result["deficit_pondere"],min(valid))
            else:self.assertEqual(result["statut"],"minima_incompatibles")
    def test_cli(self):
        r=subprocess.run([sys.executable,str(P/"scripts/allocation.py"),str(P/"assets/exemple-allocation.json")],capture_output=True)
        self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)["renfort_utilise"],24)
if __name__=="__main__":unittest.main(verbosity=2)
