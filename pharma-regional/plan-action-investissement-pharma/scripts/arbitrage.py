"""Énumération exacte de petits portefeuilles, et mesure descriptive d'un pilote."""
from commun import *
from itertools import combinations
def portfolio(d):
    schema(d,"budget reserve_obligatoire plancher_prudent effets_non_redondants initiatives")
    budget,reserve=dec(d["budget"]),dec(d["reserve_obligatoire"])
    floor=dec(d["plancher_prudent"],signed=True)
    if reserve>budget:return {"statut":"budget_obligatoire_insuffisant","selection":None,"manque":reserve-budget}
    if not yes(d["effets_non_redondants"]):return {"statut":"effets_redondants_a_resoudre","selection":None}
    items=[];excluded=[]
    for r in unique(d["initiatives"],limit=15):
        schema(r,"code eligible_confirmee groupe_exclusif cout contribution_prudente contribution_centrale contribution_haute")
        if not yes(r["eligible_confirmee"]):
            excluded.append(r["code"]);continue
        group=None if r["groupe_exclusif"] is None else code(r["groupe_exclusif"])
        cost=dec(r["cout"]);a,b,c=[dec(r[k],signed=True) for k in ("contribution_prudente","contribution_centrale","contribution_haute")]
        if not a<=b<=c:raise ValueError("Contributions non ordonnées")
        items.append((r["code"],group,cost,a-cost,b-cost,c-cost))
    available=budget-reserve;best=None;eligible=0
    for n in range(len(items)+1):
        for combo in combinations(items,n):
            groups=[r[1] for r in combo if r[1] is not None]
            if len(groups)!=len(set(groups)):continue
            cost,lo,base,hi=[sum((r[i] for r in combo),Decimal(0)) for i in (2,3,4,5)]
            if cost>available or lo<floor:continue
            eligible+=1
            codes=tuple(sorted(r[0] for r in combo))
            key=(-base,-lo,cost,len(codes),codes)
            if best is None or key<best[0]:best=(key,codes,cost,lo,base,hi)
    if best is None:return {"statut":"aucun_portefeuille_admissible","selection":None,"exclues":excluded}
    _,codes,cost,lo,base,hi=best
    return dict(statut="maximum_central_sur_hypotheses",selection=list(codes),exclues=excluded,
        reserve_obligatoire=reserve,cout_initiatives=cost,budget_restant=available-cost,
        resultat_prudent=lo,resultat_central=base,resultat_haut=hi,portefeuilles_admissibles=eligible,
        limite="Résultats incrémentaux après coût des initiatives seules; réserve obligatoire hors arbitrage. Hypothèses non garanties.")
def pilot(d):
    schema(d,"bases_comparables_tendances_examinees avant_pilote apres_pilote avant_comparaison apres_comparaison")
    if not yes(d["bases_comparables_tendances_examinees"]):return {"statut":"non_comparable","difference_evolutions":None}
    a,b,c,e=[dec(d[k],signed=True) for k in ("avant_pilote","apres_pilote","avant_comparaison","apres_comparaison")]
    return dict(statut="mesure_descriptive",variation_pilote=b-a,variation_comparaison=e-c,
        difference_evolutions=(b-a)-(e-c),limite="Mêmes unités et exposition comparables requises; ne prouve pas de causalité.")
def calculate(d):
    schema(d,"autorise mode donnees")
    if d["autorise"] is not True:raise ValueError("Agrégats autorisés requis")
    if d["mode"]=="portefeuille":return portfolio(d["donnees"])
    if d["mode"]=="pilote":return pilot(d["donnees"])
    raise ValueError("Mode inconnu")
if __name__=="__main__":sys.exit(cli(calculate))
