import json,unittest,copy
from pathlib import Path
from decimal import Decimal
from satisfaction import calculate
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
    def test_nps_a(self):
        self.value(self.row(calculate(sample()),"segments",0),"nps",20)
    def test_nps_b(self):
        self.value(self.row(calculate(sample()),"segments",1),"nps",60)
    def test_pooled_nps_weighted(self):
        self.value(calculate(sample()),"nps_global",40)
    def test_response_rate_a(self):
        self.value(self.row(calculate(sample()),"segments",0),"taux_reponse_nps",Decimal(".1"))
    def test_nonresponse_bounds_a(self):
        r=self.row(calculate(sample()),"segments",0);self.value(r,"borne_nonreponse_basse", -88);self.value(r,"borne_nonreponse_haute",92)
    def test_csat_a(self):
        self.value(self.row(calculate(sample()),"segments",0),"csat",Decimal(".6"))
    def test_csat_global_weighted(self):
        self.value(calculate(sample()),"csat_global",Decimal(".65"))
    def test_theme_aggregated(self):
        self.value(calculate(sample()),"themes",[{"code":"DELAI","nombre":35},{"code":"FACTURE","nombre":20}])
    def test_theme_unknown_preserved(self):
        self.value(calculate(sample()),"sans_theme",15)
    def test_empty_respondents(self):
        d=sample();d["segments"][0]["notes_nps"]=[0]*11;self.value(self.row(calculate(d),"segments",0),"nps",None)
    def test_more_responses_than_invites_rejected(self):
        d=sample();d["segments"][0]["invites_nps"]=99;self.invalid(d)
    def test_theme_sum_mismatch_rejected(self):
        d=sample();d["segments"][0]["sans_theme"]=11;self.invalid(d)
    def test_duplicate_theme_rejected(self):
        d=sample();d["segments"][0]["themes"][1]["code"]="DELAI";self.invalid(d)
    def test_wrong_scale_rejected(self):
        d=sample();d["segments"][0]["notes_csat"].append(1);self.invalid(d)
    def test_duplicate_segment_rejected(self):
        d=sample();d["segments"][1]["code"]="A";self.invalid(d)

if __name__=="__main__":unittest.main()
