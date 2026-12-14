"""Statistiques descriptives sur observations salariales publiques normalisées.
Python 3.9+, bibliothèque standard. Ne traite aucune donnée individuelle RH.
Usage : python calculs-benchmark.py donnees.json ; --self-test pour les tests.
"""
import json
import math
import statistics
import sys

KEYS = {"id", "population", "brut", "periode", "versements", "quotite", "composante", "devise"}
POPS = {"offre_point", "offre_fourchette_milieu", "observation_publique"}
COMPS = {"fixe", "fixe_variable"}
MIN_N = 5

def number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name}: nombre requis")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name}: nombre positif fini requis")
    return value

def normalize(row):
    if not isinstance(row, dict) or set(row) != KEYS:
        raise ValueError("Champs non conformes ; seules les observations publiques sont admises")
    if not isinstance(row["id"], str) or not row["id"].strip():
        raise ValueError("Identifiant de source requis")
    if row["population"] not in POPS or row["composante"] not in COMPS or row["devise"] != "EUR":
        raise ValueError("Population, composante ou devise non admise")
    brut = number(row["brut"], "brut")
    q = number(row["quotite"], "quotite")
    if q > 1:
        raise ValueError("Quotite hors intervalle ]0,1]")
    v = row["versements"]
    if row["periode"] == "mensuel":
        if isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 24:
            raise ValueError("Versements annuels entiers explicites requis")
        brut *= v
    elif row["periode"] != "annuel" or v is not None:
        raise ValueError("Annuel avec versements null, ou mensuel avec versements explicites")
    result = brut / q
    if not math.isfinite(result):
        raise ValueError("Montant normalise non fini")
    return result

def percentile(values, p):
    s = sorted(values)
    i = (len(s) - 1) * p
    lo = math.floor(i)
    hi = math.ceil(i)
    return s[lo] + (s[hi] - s[lo]) * (i - lo)

def calculate(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Liste non vide requise")
    seen, groups = set(), {}
    for row in rows:
        value = normalize(row)
        if row["id"] in seen:
            raise ValueError("Identifiant de source duplique")
        seen.add(row["id"])
        key = (row["population"], row["composante"])
        groups.setdefault(key, []).append(value)
    output = []
    for (population, component), values in sorted(groups.items()):
        n = len(values)
        record = {"population": population, "composante": component, "n": n,
                  "unite": "EUR brut annuel EQTP", "statut": "insuffisant" if n < MIN_N else "descriptif"}
        if n >= MIN_N:
            record.update({"p25": round(percentile(values, .25), 2),
                           "mediane": round(statistics.median(values), 2),
                           "p75": round(percentile(values, .75), 2)})
        output.append(record)
    return {"groupes": output, "limite": "Echantillon non necessairement representatif ; pas de recommandation individuelle."}

def self_test():
    def row(i, brut=3000, q=1, pop="offre_point", period="mensuel", v=12, comp="fixe"):
        return dict(id=str(i), population=pop, brut=brut, periode=period, versements=v,
                    quotite=q, composante=comp, devise="EUR")
    assert normalize(row(1)) == 36000
    assert normalize(row(1, 2000, .8)) == 30000
    assert normalize(row(1, 3000, v=13)) == 39000
    assert normalize(row(1, 42000, period="annuel", v=None)) == 42000
    g = calculate([row(i, x) for i,x in enumerate([2000,2500,3000,3500,4000])])["groupes"][0]
    assert (g["p25"],g["mediane"],g["p75"]) == (30000,36000,42000)
    assert "mediane" not in calculate([row(1)])["groupes"][0]
    assert len(calculate([row(1), row(2,pop="observation_publique"), row(3,comp="fixe_variable")])["groupes"]) == 3
    assert percentile([10,20,30,40],.25) == 17.5
    bad = [[row(1),row(1)], [row(1,q=0)], [row(1,q=1.1)], [row(1,brut=True)],
           [row(1,brut=float("inf"))], [row(1,v=None)], [row(1,v=12.5)],
           [row(1,period="annuel",v=12)], [dict(row(1),nom="x")],
           [dict(row(1),devise="USD")], []]
    for case in bad:
        try:
            calculate(case)
        except ValueError:
            continue
        raise AssertionError("Entree invalide acceptee")
    print("19 scenarios de test reussis")

if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage : calculs-benchmark.py donnees.json ou --self-test")
        if sys.argv[1] == "--self-test":
            self_test()
        else:
            with open(sys.argv[1], encoding="utf-8") as file:
                print(json.dumps(calculate(json.load(file)), ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, TypeError, OverflowError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
