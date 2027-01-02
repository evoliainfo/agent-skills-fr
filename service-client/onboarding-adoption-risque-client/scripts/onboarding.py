"""Jalons de valeur, fraîcheur et file d'actions à capacité plafonnée."""
from commun import *

def calculate(d):
    schema(d,"date fraicheur_max_jours horizon_renouvellement_jours heures_disponibles comptes")
    today=date_iso(d["date"]);fresh=whole(d["fraicheur_max_jours"],0,365);horizon=whole(d["horizon_renouvellement_jours"],0,365);budget=dec(d["heures_disponibles"])
    rows=[]
    for r in unique(d["comptes"],limit=10000):
        schema(r,"code renouvellement revue mrr heures_action jalons")
        renewal=date_iso(r["renouvellement"],nullable=True);review=date_iso(r["revue"],nullable=True)
        amount=dec(r["mrr"],nullable=True);effort=dec(r["heures_action"],nullable=True)
        if effort is not None and effort<=0:raise ValueError("Effort positif ou inconnu")
        if review and review>today:raise ValueError("Revue future")
        stale=review is None or (today-review).days>fresh
        days=(renewal-today).days if renewal else None
        late=critical=done=due=0;mil=[]
        for j in unique(r["jalons"]):
            schema(j,"code echeance realise critique preuve")
            deadline=date_iso(j["echeance"]);actual=date_iso(j["realise"],nullable=True);crit=yes(j["critique"]);proof=yes(j["preuve"])
            if actual and actual>today:raise ValueError("Réalisation future")
            if proof and actual is None:raise ValueError("Preuve sans date de réalisation")
            complete=actual is not None and proof
            overdue=deadline<today and not complete
            late+=int(overdue);critical+=int(overdue and crit);done+=int(complete);due+=int(deadline<=today)
            mil.append({"code":j["code"],"etat":"prouve" if complete else "retard" if overdue else "a_prouver" if actual else "a_faire","retard_realise_jours":max(0,(actual-deadline).days) if complete else None})
        status="critique" if critical else "retard" if late else "a_verifier" if stale or days is None else "renouvellement" if days<=horizon else "suivi"
        rows.append({"code":r["code"],"statut":status,"revue_perimee":stale,"jours_renouvellement":days,"mrr_expose_non_probabilise":amount,"heures_action":effort,"jalons_retard":late,"jalons_critiques_retard":critical,"jalons_prouves":done,"jalons_echus":due,"jalons":mil})
    order={"critique":0,"retard":1,"a_verifier":2,"renouvellement":3,"suivi":4}
    candidates=sorted((r for r in rows if r["statut"]!="suivi"),key=lambda r:(order[r["statut"]],r["jours_renouvellement"] if r["jours_renouvellement"] is not None else 10**9,r["code"]))
    chosen=[];notcovered=[];used=Decimal(0)
    for r in candidates:
        e=r["heures_action"]
        if e is None or used+e>budget:notcovered.append(r["code"])
        else:chosen.append(r["code"]);used+=e
    return {"comptes":rows,"ordre_revue":[r["code"] for r in candidates],"actions_proposees":chosen,"actions_non_couvertes":notcovered,"heures_engagees_scenario":used,"heures_restantes":budget-used}
if __name__=="__main__":sys.exit(cli(calculate))
