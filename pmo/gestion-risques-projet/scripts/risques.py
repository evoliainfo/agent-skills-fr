"""Risques futurs et incidents distincts ; aucune fausse réserve statistique."""
from commun import schema,unique,dec,yes,currency,date_iso,code,probability,sum_known,cli

def opt_p(x):return None if x is None else probability(x)
def exposure(p,i):return None if p is None or i is None else p*i
def calculate(d):
    schema(d,"devise date_statut impacts_non_redondants risques")
    currency(d["devise"]);day=date_iso(d["date_statut"]);disjoint=yes(d["impacts_non_redondants"])
    lines={};overdue=[];owners=[];no_due=[];unquant=[];res=[];incidents=[]
    for r in unique(d["risques"]):
        schema(r,"code etat responsable echeance probabilite impact probabilite_residuelle impact_residuel mesure_verifiee preuve")
        c=r["code"];state=r["etat"];owner=r["responsable"];due=date_iso(r["echeance"],nullable=True)
        if owner is not None:code(owner)
        p=opt_p(r["probabilite"]);i=dec(r["impact"],nullable=True)
        rp=opt_p(r["probabilite_residuelle"]);ri=dec(r["impact_residuel"],nullable=True)
        verified=yes(r["mesure_verifiee"]);proof=r["preuve"]
        if proof is not None:code(proof)
        if verified and proof is None:raise ValueError("Efficacité déclarée sans preuve")
        if state not in ("risque","incident","clos"):raise ValueError("État inconnu")
        if state!="risque" and (p is not None or rp is not None or ri is not None or verified):
            raise ValueError("Incident/clos : pas de probabilité ni d'exposition résiduelle")
        if state=="clos" and proof is None:raise ValueError("Clôture sans preuve")
        a=b=None
        if state=="risque":
            a=exposure(p,i);b=exposure(rp,ri) if verified else a
            if b is None:unquant.append(c)
            res.append(b)
        if state=="incident":incidents.append(i)
        if state!="clos":
            if owner is None:owners.append(c)
            if due is None:no_due.append(c)
            elif due<day:overdue.append(c)
        lines[c]={"etat":state,"exposition_initiale":a,"exposition_residuelle":b,
                  "impact_incident":i if state=="incident" else None,"mesure_verifiee":verified}
    return {"lignes":lines,"risques_non_quantifies":sorted(unquant),"actions_en_retard":sorted(overdue),
            "sans_responsable":sorted(owners),"sans_echeance":sorted(no_due),
            "total_residuel":sum_known(res) if disjoint else None,
            "cout_incidents_connu":sum(i for i in incidents if i is not None) if disjoint else None,
            "incidents_complets":disjoint and all(i is not None for i in incidents)}
if __name__=="__main__":raise SystemExit(cli(calculate))
