"""Contrôle du passage de jalon et des changements ; aucune approbation automatique."""
from commun import schema,unique,dec,yes,currency,date_iso,whole,code,sum_known,cli

def calculate(d):
    schema(d,"devise date_statut version_reference budget_reference jour_prevision jour_cible changements_non_redondants criteres changements")
    currency(d["devise"]);day=date_iso(d["date_statut"]);code(d["version_reference"])
    budget=dec(d["budget_reference"]);forecast=whole(d["jour_prevision"]);target=whole(d["jour_cible"])
    disjoint=yes(d["changements_non_redondants"])
    blocked=[];unknown=[];advisory=[];required=0
    for r in unique(d["criteres"]):
        schema(r,"code obligatoire etat preuve date_preuve")
        mandatory=yes(r["obligatoire"]);required+=mandatory
        state=r["etat"];proof=r["preuve"];date=date_iso(r["date_preuve"],nullable=True)
        if state not in ("ok","echec","inconnu"):raise ValueError("État non reconnu")
        if proof is not None:code(proof)
        if state!="inconnu" and (proof is None or date is None):raise ValueError("Preuve datée requise")
        if date is not None and date>day:raise ValueError("Preuve postérieure à la revue")
        if mandatory:
            if state=="echec":blocked.append(r["code"])
            if state=="inconnu":unknown.append(r["code"])
        elif state!="ok":advisory.append(r["code"])
    if required==0:raise ValueError("Au moins un critère bloquant explicite")
    approved=[];proposed=[]
    ch=d["changements"]
    if ch!=[]:
        for r in unique(ch):
            schema(r,"code etat delta_budget preuve_approbation")
            amount=dec(r["delta_budget"],nullable=True,signed=True);state=r["etat"];proof=r["preuve_approbation"]
            if state not in ("approuve","propose","rejete"):raise ValueError("État changement invalide")
            if state=="approuve":
                code(proof);approved.append(amount)
            else:
                if proof is not None:raise ValueError("Approbation incohérente")
                if state=="propose":proposed.append(amount)
    a=sum_known(approved) if disjoint else None;p=sum_known(proposed) if disjoint else None
    authorized=None if a is None else budget+a
    scenario=None if authorized is None or p is None else authorized+p
    if (authorized is not None and authorized<0) or (scenario is not None and scenario<0):
        raise ValueError("Budget projet négatif")
    return {"statut_jalon":"bloque" if blocked else ("incomplet" if unknown else "soumis_decision"),
            "criteres_bloquants":sorted(blocked),"criteres_inconnus":sorted(unknown),"alertes_non_bloquantes":sorted(advisory),
            "budget_reference":budget,"delta_approuve":a,"budget_autorise_calcule":authorized,
            "delta_propose":p,"budget_scenario":scenario,"ecart_jour_cible":forecast-target,
            "approbation_automatique":False}
if __name__=="__main__":raise SystemExit(cli(calculate))
