"""Triage déterministe et contrôle de deux horloges SLA normalisées."""
from commun import *

def clock(target,elapsed,actual):
    target=dec(target);elapsed=dec(elapsed,nullable=True);actual=dec(actual,nullable=True)
    if target<=0:raise ValueError("Cible positive")
    if actual is not None and elapsed is not None and actual>elapsed:raise ValueError("Durée réalisée après l'observation")
    if actual is not None:
        return ("respecte" if actual<=target else "depasse_clos",target-actual)
    if elapsed is None:return "inconnu",None
    return ("depasse_ouvert" if elapsed>target else "echeance" if elapsed==target else "en_cours",target-elapsed)

def calculate(d):
    schema(d,"base tickets");basis(d["base"],"minutes_contractuelles")
    rows=[]
    for t in unique(d["tickets"],limit=10000):
        schema(t,"code impact urgence sensible reponse_cible reponse_ecoulee reponse_realisee resolution_cible resolution_ecoulee resolution_realisee")
        i=whole(t["impact"],1,3);u=whole(t["urgence"],1,3);s= yes(t["sensible"])
        p=1 if i==u==3 else 2 if i+u>=5 else 3 if i+u>=3 else 4
        a,ra=clock(t["reponse_cible"],t["reponse_ecoulee"],t["reponse_realisee"])
        b,rb=clock(t["resolution_cible"],t["resolution_ecoulee"],t["resolution_realisee"])
        escalate=s or p==1 or "depasse_ouvert" in (a,b)
        rows.append({"code":t["code"],"priorite":f"P{p}","sensible":s,"reponse":a,"resolution":b,"reste_reponse_minutes":ra,"reste_resolution_minutes":rb,"escalade":escalate})
    def rank(r):
        states=(r["reponse"],r["resolution"])
        # Security and critical service impact go first; SLA breach and deadline follow.
        level=0 if r["sensible"] else 1 if r["priorite"]=="P1" else 2 if "depasse_ouvert" in states else 3 if "echeance" in states else 4 if "inconnu" in states else 5
        pending=[v for state,v in zip(states,(r["reste_reponse_minutes"],r["reste_resolution_minutes"])) if state in ("depasse_ouvert","echeance","en_cours") and v is not None]
        return level,r["priorite"],min(pending,default=Decimal("1000000000000")),r["code"]
    result={"tickets":rows,"ordre_revue":[r["code"] for r in sorted(rows,key=rank) if r["sensible"] or r["priorite"]=="P1" or any(r[k] in ("depasse_ouvert","echeance","inconnu","en_cours") for k in ("reponse","resolution"))]}
    for k in ("reponse","resolution"):
        counts={s:sum(r[k]==s for r in rows) for s in ("respecte","depasse_clos","depasse_ouvert","echeance","en_cours","inconnu")}
        result["etats_"+k]=counts
        result["taux_"+k+"_clos"]=fraction(Decimal(counts["respecte"]),counts["respecte"]+counts["depasse_clos"])
    return result
if __name__=="__main__":sys.exit(cli(calculate))
