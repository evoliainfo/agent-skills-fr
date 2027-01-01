"""Projection par jour, réceptions confirmées seulement et commande non engagée."""
from commun import *
def calculate(d):
    schema(d,"devise date_snapshot articles");currency(d["devise"]);date_iso(d["date_snapshot"]);rows=[]
    for a in unique(d["articles"]):
        schema(a,"code stock_disponible demande_journaliere receptions delai_jours stock_securite minimum_commande multiple maximum_commande cout_unitaire")
        stock=whole(a["stock_disponible"],-1000000);dem=a["demande_journaliere"]
        if type(dem) is not list or not 1<=len(dem)<=366:raise ValueError("Horizon journalier requis")
        dem=[whole(x) for x in dem];h=len(dem);lead=whole(a["delai_jours"],1,h);safety=whole(a["stock_securite"])
        moq,multiple,mx=(whole(a[k],1) for k in ("minimum_commande","multiple","maximum_commande"))
        if moq>mx:raise ValueError("Minimum supérieur au maximum")
        cost=dec(a["cout_unitaire"],nullable=True);sup=[0]*h;ignored=[]
        if type(a["receptions"]) is not list:raise ValueError("Réceptions liste")
        for r in unique(a["receptions"]) if a["receptions"] else []:
            schema(r,"code jour quantite confirmee");day=whole(r["jour"],1,h);n=whole(r["quantite"],1)
            if yes(r["confirmee"]):sup[day-1]+=n
            else:ignored.append(r["code"])
        balances=[];v=stock
        for demand,receipt in zip(dem,sup):v+=receipt-demand;balances.append(v)
        first=0 if stock<0 else next((i for i,b in enumerate(balances,1) if b<0),None)
        first_safety=0 if stock<safety else next((i for i,b in enumerate(balances,1) if b<safety),None)
        need=max(0,safety-min(balances[lead-1:]))
        order=0 if need==0 else ((max(need,moq)+multiple-1)//multiple)*multiple
        status="ok"
        if not any(dem) and need>0:order=None;status="demande_nulle_a_revoir"
        elif order>mx:order=None;status="quantite_non_faisable"
        elif need>0 and cost is None:status="cout_inconnu"
        alt=None if order is None else [v+(order if i>=lead else 0) for i,v in enumerate(balances,1)]
        rows.append(dict(code=a["code"],statut=status,projection_sans_commande=balances,projection_avec_commande=alt,besoin=need,commande_suggeree=order,cout_indicatif=None if order is None or cost is None else cost*order,premier_jour_rupture=first,premier_jour_sous_securite=first_safety,securite_entamee_avant_delai=first_safety is not None and first_safety<lead,urgence_avant_delai=first is not None and first<lead,receptions_non_confirmees=ignored))
    return dict(devise=d["devise"],articles=rows)
if __name__=="__main__":sys.exit(cli(calculate))
