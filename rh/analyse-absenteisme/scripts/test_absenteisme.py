import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

path = pathlib.Path(__file__).with_name('calculs-absenteisme.py')
spec = importlib.util.spec_from_file_location('absences', path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class TestAbsences(unittest.TestCase):
    def setUp(self):
        self.d = dict(heures_prevues=10000, heures_absence=450, effectif_moyen=100, episodes_debutes=30, personnes_exposees=110, personnes_absentes=22, episodes_clos_cohorte=20, heures_cohorte_close=300)
    def run_calc(self, **kw):
        return m.calculate(dict(agregats_autorises=True, donnees=dict(self.d, **kw)))
    def test_taux(self): self.assertEqual(self.run_calc()['taux_absence_pct'], 4.5)
    def test_frequence(self): self.assertEqual(self.run_calc()['frequence_debuts_pour_100_effectif_moyen'], 30)
    def test_part(self): self.assertEqual(self.run_calc()['part_personnes_absentes_pct'], 20)
    def test_duree(self): self.assertEqual(self.run_calc()['duree_moyenne_cohorte_close_heures'], 15)
    def test_missing_absence(self): self.assertIsNone(self.run_calc(heures_absence=None)['taux_absence_pct'])
    def test_missing_hours(self): self.assertIsNone(self.run_calc(heures_prevues=None)['taux_absence_pct'])
    def test_zero_hours(self): self.assertIsNone(self.run_calc(heures_prevues=0, heures_absence=0)['taux_absence_pct'])
    def test_zero_absence(self): self.assertEqual(self.run_calc(heures_absence=0)['taux_absence_pct'], 0)
    def test_zero_mean(self): self.assertIsNone(self.run_calc(effectif_moyen=0)['frequence_debuts_pour_100_effectif_moyen'])
    def test_zero_exposed(self): self.assertIsNone(self.run_calc(personnes_exposees=0, personnes_absentes=0)['part_personnes_absentes_pct'])
    def test_zero_closed(self): self.assertIsNone(self.run_calc(episodes_clos_cohorte=0, heures_cohorte_close=0)['duree_moyenne_cohorte_close_heures'])
    def test_repeated_episodes(self): self.assertEqual(self.run_calc(episodes_debutes=200)['frequence_debuts_pour_100_effectif_moyen'], 200)
    def test_bounds_hours(self):
        with self.assertRaises(ValueError): self.run_calc(heures_absence=10001)
    def test_bounds_people(self):
        with self.assertRaises(ValueError): self.run_calc(personnes_absentes=111)
    def test_bounds_cohort(self):
        with self.assertRaises(ValueError): self.run_calc(episodes_clos_cohorte=0)
    def test_negative(self):
        with self.assertRaises(ValueError): self.run_calc(heures_absence=-1)
    def test_boolean(self):
        with self.assertRaises(ValueError): self.run_calc(heures_absence=True)
    def test_fractional_count(self):
        with self.assertRaises(ValueError): self.run_calc(episodes_debutes=1.5)
    def test_nonfinite(self):
        with self.assertRaises(ValueError): self.run_calc(heures_absence=float('nan'))
    def test_extra_field(self):
        with self.assertRaises(ValueError): self.run_calc(nom='interdit')
    def test_authorization(self):
        with self.assertRaises(ValueError): m.calculate(dict(agregats_autorises=False, donnees=self.d))
    def test_missing_field(self):
        self.d.pop('heures_prevues')
        with self.assertRaises(ValueError): self.run_calc()
    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d)/'data.json'
            p.write_text(json.dumps(dict(agregats_autorises=True, donnees=self.d)))
            r = subprocess.run([sys.executable,str(path),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,0)
            self.assertEqual(json.loads(r.stdout)['taux_absence_pct'],4.5)
            p.write_text('{}')
            r = subprocess.run([sys.executable,str(path),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)

if __name__ == '__main__': unittest.main(verbosity=2)
