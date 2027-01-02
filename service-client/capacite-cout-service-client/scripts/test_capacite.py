import json,unittest,copy
from pathlib import Path
from decimal import Decimal
from capacite import calculate
def sample():
    return json.loads((Path(__file__).resolve().parents[1]/"assets/exemple.json").read_text(encoding="utf-8"))
class TestCalcul(unittest.TestCase):
    def value(self,d,key,expected):
        self.assertIn(key,d)
        self.assertEqual(d[key],expected)
    def row(self,d,key,i):
        self.assertIn(key,d)
        self.assertGreater(len(d[key]),i)
        return d[key][i]
    def invalid(self,d):
        with self.assertRaises((ValueError,TypeError,ArithmeticError)):calculate(d)
    def test_backlog_reconciled(self):
        self.value(calculate(sample()),"cloture_calculee",160)
    def test_cost_per_resolution(self):
        self.value(calculate(sample()),"cout_par_resolution",20)
    def test_repeat_contact_denominator_cohort(self):
        self.value(calculate(sample()),"taux_reouverture_cohorte",Decimal(".08"))
    def test_capacity_round_down(self):
        self.value(calculate(sample()),"capacite_resolutions",600)
    def test_required_volume(self):
        self.value(calculate(sample()),"resolutions_requises",660)
    def test_backlog_base(self):
        self.value(calculate(sample()),"backlog_prevu",160)
    def test_hours_required(self):
        self.value(calculate(sample()),"heures_additionnelles_requises",30)
    def test_cost_necessary(self):
        self.value(calculate(sample()),"cout_additionnel_requis",1200)
    def test_infeasible_capacity(self):
        d=sample();d["prevision"]["heures_additionnelles_max"]=20;self.value(calculate(d),"objectif_faisable",False)
    def test_surplus_capacity_caps_closures(self):
        d=sample();d["prevision"]["heures_payees"]=1000;self.value(calculate(d),"backlog_prevu",0)
    def test_no_resolution_cost_undefined(self):
        d=sample();d["resolutions"]=0;d["cloture_controle"]=760;self.value(calculate(d),"cout_par_resolution",None)
    def test_unreconciled_blocks_scenario(self):
        d=sample();d["cloture_controle"]=161;self.value(calculate(d),"statut","non_reconcilie");self.value(calculate(d),"backlog_prevu",None)
    def test_negative_backlog_rejected(self):
        d=sample();d["resolutions"]=900;self.invalid(d)
    def test_zero_productivity_rejected(self):
        d=sample();d["prevision"]["taux_productif"]=0;self.invalid(d)
    def test_reopen_more_than_mature_rejected(self):
        d=sample();d["reouvertures_cohorte"]=501;self.invalid(d)

if __name__=="__main__":unittest.main()
