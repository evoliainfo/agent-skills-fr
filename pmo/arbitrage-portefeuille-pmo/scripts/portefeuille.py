"""Comparer des scénarios explicites, aux contraintes de capacité et de budget."""
from commun import schema,unique,dec,yes,currency,code,basis,sum_known,cli

def codes(xs,limit=200):
    if type(xs) is not list or len(xs)>limit:raise ValueError("Liste invalide")
    s={code(x) for x in xs}
    if len(s)!=len(xs):raise ValueError("Code dupliqué")
    return s
def calculate(d):
    schema(d,"devise horizon base benefices_non_redondants budget_max capacites projets scenarios")
    currency(d["devise"]);code(d["horizon"]);basis(d["base"],"valeur_nette_incrementale_meme_horizon")
    disjoint=yes(d["benefices_non_redondants"]);budget=dec(d["budget_max"])
    if type(d["capacites"]) is not dict or not 1<=len(d["capacites"])<=60:raise ValueError("Capacités requises")
    caps={code(k):dec(v) for k,v in d["capacites"].items()}
    projects={}
    for r in unique(d["projets"],limit=100):
        schema(r,"code obligatoire admissible cout benefice charge dependances")
        schema(r["charge"]," ".join(caps))
        # Une admissibilité inconnue n'est pas assimilée à vrai.
        admiss=r["admissible"]
        if admiss is not None:yes(admiss)
        projects[r["code"]]={"mandatory":yes(r["obligatoire"]),"admiss":admiss,
            "cost":dec(r["cout"],nullable=True),"benefit":dec(r["benefice"],nullable=True,signed=True),
            "loads":{k:dec(v,nullable=True) for k,v in r["charge"].items()},"deps":codes(r["dependances"])}
    pending=set(projects)
    for c,r in projects.items():
        if not r["deps"]<=pending or c in r["deps"]:raise ValueError("Dépendance invalide")
    visited=set()
    while pending:
        ready={c for c in pending if projects[c]["deps"]<=visited}
        if not ready:raise ValueError("Cycle de dépendances")
        visited|=ready;pending-=ready
    required={c for c,r in projects.items() if r["mandatory"]}
    scenarios={};eligible={};uncertain=[]
    for s in unique(d["scenarios"],limit=50):
        schema(s,"code projets")
        selected=codes(s["projets"])
        if not selected<=set(projects):raise ValueError("Projet inconnu")
        rows=[projects[c] for c in sorted(selected)]
        missing=(required|set().union(*(r["deps"] for r in rows)))-selected
        inadmiss=sorted(c for c in selected if projects[c]["admiss"] is False)
        unknown_admiss=any(r["admiss"] is None for r in rows)
        cost=sum_known(r["cost"] for r in rows)
        benefit=sum_known(r["benefit"] for r in rows)
        loads={k:sum_known(r["loads"][k] for r in rows) for k in caps}
        overload={k:v-caps[k] for k,v in loads.items() if v is not None and v>caps[k]}
        overbudget=cost is not None and cost>budget
        impossible=bool(missing or inadmiss or overload or overbudget)
        unknown=unknown_admiss or cost is None or any(v is None for v in loads.values())
        feasible=False if impossible else (None if unknown else True)
        net=None if cost is None or benefit is None or not disjoint else benefit-cost
        if feasible is True and net is not None:eligible[s["code"]]=net
        if feasible is None or (feasible is True and net is None):uncertain.append(s["code"])
        scenarios[s["code"]]={"faisable":feasible,"cout":cost,"valeur_nette":net,"charges":loads,
           "surcharges":overload,"depasse_budget":overbudget if cost is not None else None,
           "projets_manquants":sorted(missing),"non_admissibles":inadmiss}
    complete=not uncertain and disjoint
    best=sorted(k for k,v in eligible.items() if v==max(eligible.values())) if eligible and complete else ([] if complete else None)
    return {"scenarios":scenarios,"comparaison_complete":complete,"meilleurs_scenarios":best,
            "scenarios_a_completer":sorted(uncertain),"optimisation_globale":False}
if __name__=="__main__":raise SystemExit(cli(calculate))
