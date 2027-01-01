"""Arbitrage exact d'initiatives commerciales avec budget, heures et risque."""
from commun import *
from itertools import combinations
def calculate(d):
    schema(d,"devise budget reserve heures minimum_prudent initiatives")
    currency(d["devise"]);budget,reserve=dec(d["budget"]),dec(d["reserve"])
    if reserve>budget:raise ValueError("Réserve supérieure au budget")
    hours=whole(d["heures"],0);threshold=dec(d["minimum_prudent"],signed=True)
    if type(d["initiatives"]) is not list:raise ValueError("Initiatives liste")
    rows=[]
    for r in unique(d["initiatives"],limit=15) if d["initiatives"] else []:
        schema(r,"code compte autorise cout heures bas central haut")
        code(r["compte"]);authorized=yes(r["autorise"]);cost=dec(r["cout"]);h=whole(r["heures"],0)
        b,c,t=(dec(r[k],signed=True) for k in ("bas","central","haut"))
        if not b<=c<=t:raise ValueError("Ordre scénarios")
        if authorized:rows.append((r["code"],r["compte"],cost,h,b-cost,c-cost,t-cost))
    best=None;key=None
    for n in range(len(rows)+1):
        for plan in combinations(sorted(rows),n):
            if len({r[1] for r in plan})!=n:continue
            co=sum(r[2] for r in plan);h=sum(r[3] for r in plan)
            if co>budget-reserve or h>hours:continue
            b,c,t=(sum(r[i] for r in plan) for i in (4,5,6))
            if b<threshold:continue
            # Max central, puis prudent, puis moindre coût, heures et ordre lexical stable.
            candidate=(-c,-b,co,h,tuple(r[0] for r in plan))
            if key is None or candidate<key:
                key=candidate;best=dict(statut="ok",devise=d["devise"],selection=[r[0] for r in plan],cout=co,heures=h,net_bas=b,net_central=c,net_haut=t,budget_libre=budget-reserve-co,heures_libres=hours-h)
    return best if best is not None else dict(statut="infeasible",devise=d["devise"],selection=None)
if __name__=="__main__":sys.exit(cli(calculate))
