import copy,importlib.util,json,pathlib,unittest,subprocess,sys,tempfile
p=pathlib.Path(__file__).with_name("optimiser-tournee.py")
def load(name,p):
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
m=load("routing",p)
v=load("validation",p.with_name("calculs-pharma.py"))
class Routing(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((p.parent.parent/"assets/exemple-optimisation.json").read_text(encoding="utf-8"))
    def test_optimal(self):
        r=m.optimize(self.d)
        self.assertEqual(r["trajets_min"],50)
        self.assertEqual([j["code"] for j in r["planning"]["taches"]],["B","A","PAUSE"])
        self.assertEqual(r["ordres_faisables"],2)
    def test_validator(self):
        r=m.optimize(self.d)
        self.assertEqual(v.tournee(r["planning"])["statut"],"compatible_sur_entrees")
        self.assertGreaterEqual(r["marge_fin_min"],self.d["marge_fin_min"])
    def test_pause_fixed(self):
        self.assertEqual(m.optimize(self.d)["planning"]["taches"][-1]["debut"],660)
    def test_unknown(self):
        self.d["matrice_min"]["A"]["B"]=None
        self.assertEqual(m.optimize(self.d)["statut"],"matrice_incomplete")
    def test_missing_edge(self):
        del self.d["matrice_min"]["A"]["B"]
        with self.assertRaises(ValueError): m.optimize(self.d)
    def test_infeasible_margin(self):
        self.d["marge_fin_min"]=80
        self.assertEqual(m.optimize(self.d)["statut"],"aucune_sequence_faisable_sur_entrees")
    def test_infeasible_fixed(self):
        self.d["taches"][0]["fenetre_debut"]=480
        self.d["taches"][0]["fenetre_fin"]=510
        self.assertIsNone(m.optimize(self.d)["planning"])
    def test_bad_window(self):
        self.d["taches"][0]["fenetre_fin"]=490
        with self.assertRaises(ValueError): m.optimize(self.d)
    def test_unapproved(self):
        self.d["agregats_autorises"]=False
        with self.assertRaises(ValueError): m.optimize(self.d)
    def test_duplicate_code(self):
        self.d["taches"][1]["code"]="A"
        with self.assertRaises(ValueError): m.optimize(self.d)
    def test_negative(self):
        self.d["matrice_min"]["A"]["B"]=-1
        with self.assertRaises(ValueError): m.optimize(self.d)
    def test_bool(self):
        self.d["matrice_min"]["A"]["B"]=True
        with self.assertRaises(ValueError): m.optimize(self.d)
    def test_order_independence(self):
        a=m.optimize(self.d)
        self.d["taches"].reverse()
        self.assertEqual(a,m.optimize(self.d))
    def test_eight_limit(self):
        self.d["taches"]*=3
        with self.assertRaises(ValueError): m.optimize(self.d)
    def test_cli(self):
        result=subprocess.run([sys.executable,str(p),str(p.parent.parent/"assets/exemple-optimisation.json")],capture_output=True,text=True,encoding="utf-8")
        self.assertEqual(result.returncode,0);self.assertEqual(json.loads(result.stdout)["trajets_min"],50)
    def test_single(self):
        self.d["taches"]=[self.d["taches"][0]]
        self.d["matrice_min"]={"DEPART":{"A":35,"FIN":0},"A":{"FIN":25}}
        self.assertEqual(m.optimize(self.d)["trajets_min"],60)
    def test_exact_tie(self):
        t=self.d["taches"][:2]; self.d["taches"]=t
        self.d["matrice_min"]={"DEPART":{"A":10,"B":10,"FIN":0},"A":{"B":10,"FIN":10},"B":{"A":10,"FIN":10}}
        self.assertEqual([j["code"] for j in m.optimize(self.d)["planning"]["taches"]],["A","B"])
if __name__=="__main__":unittest.main(verbosity=2)
