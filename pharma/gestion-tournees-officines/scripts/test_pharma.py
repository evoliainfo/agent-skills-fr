import importlib.util, pathlib, unittest, tempfile, subprocess, sys, json
from decimal import Decimal
p=pathlib.Path(__file__).with_name("calculs-pharma.py")
spec=importlib.util.spec_from_file_location("pharma",p)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class TestPharma(unittest.TestCase):
    def setUp(self):
        self.r=dict(ca=90000,objectif=100000,reference=80000,visites_planifiees=40,visites_plan_realisees=35,comptes_eligibles=50,comptes_visites=30,cohorte_visites=25,cohorte_convertis=10,supplement_scenario=15000)
        self.s=dict(debut=40,receptions=30,sorties=25,retours=2,ajustement=-1,fin=42,disponible=20,jours=10,delai=4,revue=10,securite=5,receptions_utiles=5,engagements=2)
        self.t=dict(debut=480,fin=1020,retour_min=30,taches=[dict(code="A",debut=510,duree=30,fenetre_debut=500,fenetre_fin=560,trajet_min=30),dict(code="pause",debut=600,duree=30,fenetre_debut=600,fenetre_fin=630,trajet_min=15)])
        self.c=dict(comptes=[dict(code=str(i),ca=v,reference=v,visite=i<3,actif=v>0) for i,v in enumerate([100,80,60,40,20,0])],top_k=3,univers_complet=True)
    def test_report(self):
        r=m.report(self.r);self.assertEqual(r["atteinte_pct"],90);self.assertEqual(r["ecart_objectif"],-10000);self.assertEqual(r["croissance_pct"],Decimal("12.5"))
    def test_visits(self): self.assertEqual(m.report(self.r)["realisation_visites_pct"],Decimal("87.5"))
    def test_coverage(self): self.assertEqual(m.report(self.r)["couverture_pct"],60)
    def test_conversion(self): self.assertEqual(m.report(self.r)["conversion_cohorte_pct"],40)
    def test_scenario(self): self.assertEqual(m.report(self.r)["scenario_conditionnel"],105000)
    def test_zero_reference(self): self.assertIsNone(m.report(dict(self.r,reference=0))["croissance_pct"])
    def test_negative_reference(self): self.assertIsNone(m.report(dict(self.r,reference=-1))["croissance_pct"])
    def test_zero_objective(self): self.assertIsNone(m.report(dict(self.r,objectif=0))["atteinte_pct"])
    def test_unknown(self): self.assertIsNone(m.report(dict(self.r,ca=None))["scenario_conditionnel"])
    def test_conversion_bound(self):
        with self.assertRaises(ValueError): m.report(dict(self.r,cohorte_convertis=26))
    def test_visit_bound(self):
        with self.assertRaises(ValueError): m.report(dict(self.r,visites_plan_realisees=41))
    def test_bool(self):
        with self.assertRaises(ValueError): m.report(dict(self.r,ca=True))
    def test_nan(self):
        with self.assertRaises(ValueError): m.report(dict(self.r,ca=float("nan")))
    def test_sector(self):
        x=m.secteur(self.c);self.assertEqual(x["ca_total"],300);self.assertEqual(x["concentration_top_k_pct"],80);self.assertEqual(x["couverture_pct"],50)
    def test_sector_incomplete(self): self.assertIsNone(m.secteur(dict(self.c,univers_complet=False))["ca_total"])
    def test_sector_unknown(self):
        self.c["comptes"][0]["ca"]=None;self.assertIsNone(m.secteur(self.c)["concentration_top_k_pct"])
    def test_sector_negative(self):
        self.c["comptes"][0]["ca"]=-20;self.assertIsNone(m.secteur(self.c)["concentration_top_k_pct"])
    def test_sector_duplicate(self):
        self.c["comptes"].append(self.c["comptes"][0])
        with self.assertRaises(ValueError): m.secteur(self.c)
    def test_sector_unknown_activity(self):
        self.c["comptes"][0]["actif"]=None;self.assertIsNone(m.secteur(self.c)["actifs_pct"])
    def test_top_k(self): self.assertIsNone(m.secteur(dict(self.c,top_k=7))["concentration_top_k_pct"])
    def test_sector_details(self):
        r=m.secteur(self.c)["details_comptes"]
        self.assertEqual(r[0]["contribution_pct"],Decimal(100)/300*100)
        self.assertIsNone(r[-1]["croissance_pct"])
    def test_sector_details_negative(self):
        self.c["comptes"][0]["ca"]=-10
        self.assertTrue(all(x["contribution_pct"] is None for x in m.secteur(self.c)["details_comptes"]))
    def test_sector_details_incomplete(self):
        self.assertTrue(all(x["contribution_pct"] is None for x in m.secteur(dict(self.c,univers_complet=False))["details_comptes"]))
    def test_stock_reconcile(self):
        x=m.stock(self.s);self.assertEqual(x["residu"],0);self.assertEqual(x["statut"],"rapproche")
    def test_stock_speed(self): self.assertEqual(m.stock(self.s)["sorties_par_jour"],Decimal("2.5"))
    def test_stock_cover(self): self.assertEqual(m.stock(self.s)["couverture_jours"],8)
    def test_stock_need(self): self.assertEqual(m.stock(self.s)["besoin_theorique_unites"],17)
    def test_stock_residual(self):
        x=m.stock(dict(self.s,fin=45));self.assertEqual(x["residu"],3);self.assertIsNone(x["besoin_theorique_unites"])
    def test_stock_missing(self): self.assertIsNone(m.stock(dict(self.s,receptions=None))["couverture_jours"])
    def test_stock_zero(self): self.assertIsNone(m.stock(dict(self.s,sorties=0,fin=67))["besoin_theorique_unites"])
    def test_stock_zero_days(self): self.assertIsNone(m.stock(dict(self.s,jours=0))["couverture_jours"])
    def test_available_bound(self):
        with self.assertRaises(ValueError): m.stock(dict(self.s,disponible=43))
    def test_stock_fraction(self):
        with self.assertRaises(ValueError): m.stock(dict(self.s,sorties=25.5))
    def test_stock_no_need(self): self.assertEqual(m.stock(dict(self.s,disponible=42))["besoin_theorique_unites"],0)
    def test_tour(self):
        x=m.tournee(self.t);self.assertEqual(x["statut"],"compatible_sur_entrees");self.assertEqual(x["trajets_min"],75)
    def test_tour_unknown(self):
        self.t["taches"][0]["trajet_min"]=None;self.assertEqual(m.tournee(self.t)["statut"],"incomplet")
    def test_tour_window(self):
        self.t["taches"][0]["debut"]=550;self.assertEqual(m.tournee(self.t)["statut"],"incompatible")
    def test_tour_travel(self):
        self.t["taches"][0]["trajet_min"]=31;self.assertIn("A:trajet",m.tournee(self.t)["conflits"])
    def test_tour_return(self): self.assertIn("retour",m.tournee(dict(self.t,retour_min=500))["conflits"])
    def test_tour_overlap(self):
        self.t["taches"][1]["debut"]=520;self.assertIn("pause:chevauchement",m.tournee(self.t)["conflits"])
    def test_tour_duplicate(self):
        self.t["taches"].append(self.t["taches"][0])
        with self.assertRaises(ValueError): m.tournee(self.t)
    def test_authorization(self):
        with self.assertRaises(ValueError): m.calculate(dict(mode="reporting",donnees=self.r,agregats_autorises=False))
    def test_schema(self):
        with self.assertRaises(ValueError): m.report(dict(self.r,nom="interdit"))
    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            q=pathlib.Path(tmp)/"data.json";q.write_text(json.dumps(dict(mode="reporting",donnees=self.r,agregats_autorises=True)))
            r=subprocess.run([sys.executable,str(p),str(q)],capture_output=True,text=True,encoding="utf-8")
            self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)["resultats"]["atteinte_pct"],90)
            q.write_text("{}");self.assertEqual(subprocess.run([sys.executable,str(p),str(q)],capture_output=True).returncode,2)
if __name__=="__main__": unittest.main(verbosity=2)
