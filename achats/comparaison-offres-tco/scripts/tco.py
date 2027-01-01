"""Comparaison des coûts complets actualisés pour volumes et horizon communs."""
from commun import *
def calculate(d):
    schema(d,"devise horizon_ans taux_actualisation volumes offres");currency(d["devise"]);h=whole(d["horizon_ans"],1,10);rate=probability(d["taux_actualisation"])
    if type(d["volumes"]) is not list or len(d["volumes"])!=h:raise ValueError("Volumes annuels complets requis")
    volumes=[whole(v,1) for v in d["volumes"]];rows=[]
    for o in unique(d["offres"]):
        schema(o,"code conforme qualifie cout_initial cout_sortie valeur_residuelle annees")
        flags=[]
        if not yes(o["conforme"]):flags.append("non_conforme")
        if not yes(o["qualifie"]):flags.append("non_qualifie")
        initial,exit,residual=(dec(o[k],nullable=True) for k in ("cout_initial","cout_sortie","valeur_residuelle"))
        if type(o["annees"]) is not list or len(o["annees"])!=h:raise ValueError("Années incomplètes")
        annual=[];purchase=[]
        for i,r in enumerate(o["annees"],1):
            schema(r,"an capacite prix_unitaire logistique qualite exploitation taxes_non_recuperables")
            if whole(r["an"],1,h)!=i:raise ValueError("Années dans l'ordre requis")
            cap=r["capacite"]
            if cap is None:flags.append("capacite_inconnue")
            elif whole(cap)<volumes[i-1]:flags.append("capacite_insuffisante")
            p=dec(r["prix_unitaire"],nullable=True)
            pur=None if p is None else p*volumes[i-1];purchase.append(pur)
            annual.append(sum_known([pur]+[dec(r[k],nullable=True) for k in ("logistique","qualite","exploitation","taxes_non_recuperables")]))
        nominal=sum_known([initial,exit,None if residual is None else -residual,*annual])
        if nominal is None:flags.append("cout_incomplet");pv=None
        else:pv=initial+sum(v/(1+rate)**i for i,v in enumerate(annual,1))+(exit-residual)/(1+rate)**h
        rows.append(dict(code=o["code"],eligible=not flags,alertes=sorted(set(flags)),achat_nominal=sum_known(purchase),tco_nominal=nominal,tco_actualise=pv,couts_annuels=annual))
    eligible=[r for r in rows if r["eligible"]]
    best=min((r["tco_actualise"] for r in eligible),default=None)
    complete=not any("cout_incomplet" in r["alertes"] or "capacite_inconnue" in r["alertes"] for r in rows)
    return dict(devise=d["devise"],comparaison_complete=complete,meilleur_tco=sorted(r["code"] for r in eligible if r["tco_actualise"]==best),offres=rows)
if __name__=="__main__":sys.exit(cli(calculate))
