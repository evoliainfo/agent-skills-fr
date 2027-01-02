import json,unittest,copy
from pathlib import Path
from decimal import Decimal
from retention import calculate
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
    def test_grr_exposes_losses(self):
        self.value(calculate(sample()),"grr",Decimal(".7"))
    def test_nrr(self):
        self.value(calculate(sample()),"nrr",Decimal(".9"))
    def test_logo_churn(self):
        self.value(calculate(sample()),"churn_comptes",Decimal(1)/3)
    def test_expansion(self):
        self.value(calculate(sample()),"expansion",20000)
    def test_contraction(self):
        self.value(calculate(sample()),"contraction",10000)
    def test_churn_mrr(self):
        self.value(calculate(sample()),"churn_mrr",20000)
    def test_new_revenue_excluded_from_nrr(self):
        self.value(calculate(sample()),"nouveau_mrr",40000)
    def test_close_reconciliation(self):
        self.value(calculate(sample()),"mrr_fin",130000)
    def test_unreconciled_blocks_ratios(self):
        d=sample();d["controle_fin"]=129999;r=calculate(d);self.value(r,"statut","non_reconcilie");self.value(r,"grr",None);self.value(r,"nrr",None)
    def test_no_opening_cohort(self):
        d=sample();d["comptes"]=[d["comptes"][3]];d["controle_debut"]=0;d["controle_fin"]=40000;self.value(calculate(d),"nrr",None)
    def test_nrr_can_exceed_100(self):
        d=sample();d["comptes"][0]["mrr_fin"]=90000;d["controle_fin"]=150000;self.value(calculate(d),"nrr",Decimal("1.1"))
    def test_negative_mrr_rejected(self):
        d=sample();d["comptes"][0]["mrr_fin"]=-1;self.invalid(d)
    def test_duplicate_account_rejected(self):
        d=sample();d["comptes"][1]["code"]="A";self.invalid(d)
    def test_reverse_dates_rejected(self):
        d=sample();d["periode_fin"]="2026-10-01";self.invalid(d)
    def test_wrong_basis_rejected(self):
        d=sample();d["base"]="ca_facture";self.invalid(d)

if __name__=="__main__":unittest.main()
