import importlib.util
import pathlib
import unittest
import json
import subprocess
import sys
import tempfile

path=pathlib.Path(__file__).with_name('calculs-sociaux.py')
spec=importlib.util.spec_from_file_location('sociaux',path)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class TestSociaux(unittest.TestCase):
    def setUp(self):
        self.f=dict(debut=100,fin=110,entrees=30,sorties=20,ajustement=0,moyen=105,methode_moyen='observe',demissions=12)
        self.i=dict(heures_prevues=10000,heures_absence=450,heures_formation=210,etp_moyen=105,masse_brute=420000,formations_realisees=8,formations_exigibles=10)
        self.s=dict(periode='2027',entrees=20,sorties=10,transferts_nets=0,ajustement=0,cible=115)
    def flux(self,**kwargs): return m.flow(dict(self.f,**kwargs))
    def test_reconciliation(self): self.assertEqual(self.flux()['statut'],'rapproche')
    def test_exit(self): self.assertAlmostEqual(self.flux()['taux_sortie_pct'],19.0476)
    def test_entry(self): self.assertAlmostEqual(self.flux()['taux_entree_pct'],28.5714)
    def test_rotation(self): self.assertAlmostEqual(self.flux()['taux_rotation_pct'],23.8095)
    def test_demission(self): self.assertAlmostEqual(self.flux()['taux_demission_pct'],11.4286)
    def test_part(self): self.assertEqual(self.flux()['part_demissions_sorties_pct'],60)
    def test_solde(self): self.assertEqual(self.flux()['solde_mouvements'],10)
    def test_perimeter_adjust(self): self.assertEqual(self.flux(fin=115,ajustement=5)['residu_effectif'],0)
    def test_residual(self): self.assertEqual(self.flux(fin=115)['residu_effectif'],5)
    def test_block_inconsistent(self): self.assertIsNone(self.flux(fin=115)['taux_rotation_pct'])
    def test_block_missing(self): self.assertIsNone(self.flux(ajustement=None)['taux_sortie_pct'])
    def test_unknown_denom(self): self.assertIsNone(self.flux(moyen=None,methode_moyen='inconnu')['taux_sortie_pct'])
    def test_midpoint(self): self.assertEqual(self.flux(moyen=None,methode_moyen='moyenne_bornes')['effectif_moyen'],105)
    def test_null_demissions(self): self.assertIsNone(self.flux(demissions=None)['taux_demission_pct'])
    def test_zero_stock(self): self.assertIsNone(self.flux(debut=0,fin=0,entrees=0,sorties=0,demissions=0,moyen=0)['taux_rotation_pct'])
    def test_zero_departures(self): self.assertIsNone(self.flux(fin=130,sorties=0,demissions=0)['part_demissions_sorties_pct'])
    def test_high_rotation_not_capped(self): self.assertGreater(self.flux(entrees=230,sorties=220)['taux_rotation_pct'],100)
    def test_invalid_demissions(self):
        with self.assertRaises(ValueError): self.flux(demissions=21)
    def test_invalid_boolean(self):
        with self.assertRaises(ValueError): self.flux(entrees=True)
    def test_invalid_float_count(self):
        with self.assertRaises(ValueError): self.flux(sorties=20.0)
    def test_invalid_negative(self):
        with self.assertRaises(ValueError): self.flux(entrees=-1)
    def test_invalid_nan(self):
        with self.assertRaises(ValueError): self.flux(moyen=float('nan'))
    def test_invalid_zero_average(self):
        with self.assertRaises(ValueError): self.flux(moyen=0)
    def test_invalid_method(self):
        with self.assertRaises(ValueError): self.flux(methode_moyen='autre')
    def test_invalid_midpoint_override(self):
        with self.assertRaises(ValueError): self.flux(methode_moyen='moyenne_bornes')
    def test_extra_field(self):
        with self.assertRaises(ValueError): self.flux(nom='non autorise')
    def report(self,**kwargs): return m.reporting({'flux':self.f,'indicateurs':dict(self.i,**kwargs)})['autres_indicateurs']
    def test_absence(self): self.assertEqual(self.report()['taux_absence_pct'],4.5)
    def test_training_hours(self): self.assertEqual(self.report()['heures_formation_par_etp'],2)
    def test_payroll(self): self.assertEqual(self.report()['masse_brute_par_etp_eur'],4000)
    def test_training_rate(self): self.assertEqual(self.report()['taux_realisation_formation_pct'],80)
    def test_invalid_absence(self):
        with self.assertRaises(ValueError): self.report(heures_absence=10001)
    def test_invalid_training_rate(self):
        with self.assertRaises(ValueError): self.report(formations_realisees=11)
    def test_report_zero(self): self.assertIsNone(self.report(etp_moyen=0)['masse_brute_par_etp_eur'])
    def test_report_missing(self): self.assertIsNone(self.report(heures_absence=None)['taux_absence_pct'])
    def proj(self,**kwargs): return m.projection({'debut':100,'etapes':[dict(self.s,**kwargs)]})['etapes'][0]
    def test_projection(self): self.assertEqual(self.proj()['fin_projetee'],110)
    def test_gap(self): self.assertEqual(self.proj()['besoin_theorique'],5)
    def test_surplus(self): self.assertEqual(self.proj(cible=90)['excedent_theorique'],20)
    def test_transfer(self): self.assertEqual(self.proj(transferts_nets=-5)['fin_projetee'],105)
    def test_projection_null(self): self.assertIsNone(self.proj(sorties=None)['fin_projetee'])
    def test_negative_projection(self):
        with self.assertRaises(ValueError): self.proj(sorties=200)
    def test_chain(self):
        a=m.projection({'debut':100,'etapes':[self.s,dict(self.s,periode='2028')]})['etapes'];self.assertEqual(a[1]['fin_projetee'],120)
    def test_unknown_propagates(self):
        a=m.projection({'debut':100,'etapes':[dict(self.s,sorties=None),dict(self.s,periode='2028')]})['etapes'];self.assertIsNone(a[1]['fin_projetee'])
    def test_duplicate_period(self):
        with self.assertRaises(ValueError): m.projection({'debut':100,'etapes':[self.s,self.s]})
    def test_empty_steps(self):
        with self.assertRaises(ValueError): m.projection({'debut':100,'etapes':[]})
    def test_authorization(self):
        with self.assertRaises(ValueError): m.calculate({'mode':'flux','agregats_autorises':False,'donnees':self.f})
    def test_mode(self):
        with self.assertRaises(ValueError): m.calculate({'mode':'x','agregats_autorises':True,'donnees':self.f})
    def test_cli_valid_and_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'data.json'
            p.write_text(json.dumps({'mode':'flux','agregats_autorises':True,'donnees':self.f}))
            r=subprocess.run([sys.executable,str(path),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)['resultats']['statut'],'rapproche')
            p.write_text('{}');r=subprocess.run([sys.executable,str(path),str(p)],capture_output=True,text=True);self.assertEqual(r.returncode,2)

if __name__=='__main__': unittest.main(verbosity=2)
