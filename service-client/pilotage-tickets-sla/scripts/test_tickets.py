import json,unittest,copy
from pathlib import Path
from decimal import Decimal
from tickets import calculate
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
    def test_completed_on_time_despite_age(self):
        r=self.row(calculate(sample()),"tickets",0);self.value(r,"reponse","respecte")
    def test_open_overdue_resolution(self):
        self.value(self.row(calculate(sample()),"tickets",0),"resolution","depasse_ouvert")
    def test_open_equal_deadline(self):
        self.value(self.row(calculate(sample()),"tickets",1),"reponse","echeance")
    def test_security_escalation_even_low_priority(self):
        self.value(self.row(calculate(sample()),"tickets",2),"escalade",True)
    def test_security_first_in_queue(self):
        self.value(calculate(sample()),"ordre_revue",["T3","T1","T2"])
    def test_p1(self):
        self.value(self.row(calculate(sample()),"tickets",0),"priorite","P1")
    def test_p4(self):
        self.value(self.row(calculate(sample()),"tickets",1),"priorite","P4")
    def test_completed_exact_deadline(self):
        d=sample();d["tickets"][0]["reponse_realisee"]=60;self.value(self.row(calculate(d),"tickets",0),"reponse","respecte")
    def test_completed_late(self):
        d=sample();d["tickets"][0]["reponse_realisee"]=61;self.value(self.row(calculate(d),"tickets",0),"reponse","depasse_clos")
    def test_unknown_clock_not_counted(self):
        d=sample();d["tickets"][1]["reponse_ecoulee"]=None
        self.value(self.row(calculate(d),"tickets",1),"reponse","inconnu")
    def test_no_completed_cases_not_100_pct(self):
        d=sample();d["tickets"][0]["reponse_realisee"]=None
        self.value(calculate(d),"taux_reponse_clos",None)
    def test_duplicate_rejected(self):
        d=sample();d["tickets"].append(d["tickets"][0]);self.invalid(d)
    def test_elapsed_before_completion_rejected(self):
        d=sample();d["tickets"][0]["reponse_ecoulee"]=30;self.invalid(d)
    def test_wrong_basis_rejected(self):
        d=sample();d["base"]="heures";self.invalid(d)
    def test_zero_target_rejected(self):
        d=sample();d["tickets"][0]["resolution_cible"]=0;self.invalid(d)

if __name__=="__main__":unittest.main()
