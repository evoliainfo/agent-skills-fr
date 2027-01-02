import json,unittest,copy
from pathlib import Path
from decimal import Decimal
from onboarding import calculate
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
    def test_critical_past_due(self):
        self.value(self.row(calculate(sample()),"comptes",0),"statut","critique")
    def test_noncritical_overdue(self):
        self.value(self.row(calculate(sample()),"comptes",1),"statut","retard")
    def test_stale_data_unknown_not_healthy(self):
        self.value(self.row(calculate(sample()),"comptes",2),"statut","a_verifier")
    def test_allocation_with_capacity(self):
        self.value(calculate(sample()),"actions_proposees",["A","C"])
    def test_nonselected_explicit(self):
        self.value(calculate(sample()),"actions_non_couvertes",["B"])
    def test_total_hours(self):
        self.value(calculate(sample()),"heures_engagees_scenario",5)
    def test_due_today_not_late(self):
        d=sample();d["comptes"][1]["jalons"][0]["echeance"]="2027-01-02";self.value(self.row(calculate(d),"comptes",1),"statut","suivi")
    def test_no_proof_not_completed(self):
        d=sample();d["comptes"][0]["jalons"][0]["realise"]="2026-12-19";self.value(self.row(calculate(d),"comptes",0),"statut","critique")
    def test_future_completion_rejected(self):
        d=sample();d["comptes"][0]["jalons"][0]["realise"]="2027-01-10";self.invalid(d)
    def test_future_review_rejected(self):
        d=sample();d["comptes"][0]["revue"]="2027-01-10";self.invalid(d)
    def test_renewal_soon_with_good_data(self):
        d=sample();d["comptes"][2]["revue"]="2026-12-30";self.value(self.row(calculate(d),"comptes",2),"statut","renouvellement")
    def test_zero_capacity_no_action(self):
        d=sample();d["heures_disponibles"]=0;self.value(calculate(d),"actions_proposees",[])
    def test_duplicate_milestone(self):
        d=sample();d["comptes"][0]["jalons"].append(d["comptes"][0]["jalons"][0]);self.invalid(d)
    def test_unknown_action_effort_not_allocated(self):
        d=sample();d["comptes"][0]["heures_action"]=None;self.value(calculate(d),"actions_non_couvertes",["A"])
    def test_past_renewal_not_healthy(self):
        d=sample();d["comptes"][1]["jalons"][0]["realise"]="2026-12-28";d["comptes"][1]["jalons"][0]["preuve"]=True;d["comptes"][1]["renouvellement"]="2026-12-31";self.value(self.row(calculate(d),"comptes",1),"statut","renouvellement")

if __name__=="__main__":unittest.main()
