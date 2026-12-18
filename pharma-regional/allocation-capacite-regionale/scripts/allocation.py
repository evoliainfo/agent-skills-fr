"""Arbitrage de blocs nets identiques, priorité et minima de service."""
from commun import *
from fractions import Fraction
def calculate(d):
    schema(d,"autorise bloc_minutes renfort_disponible secteurs")
    if d["autorise"] is not True:raise ValueError("Agrégats autorisés requis")
    minutes=whole(d["bloc_minutes"],1,480)
    pool=whole(d["renfort_disponible"],0,10000)
    rows=[]
    for r in unique(d["secteurs"]):
        schema(r,"code charge capacite_locale minimum_service plafond_renfort priorite")
        demand,local,minimum,cap=[whole(r[k],0,10000) for k in ("charge","capacite_locale","minimum_service","plafond_renfort")]
        weight=whole(r["priorite"],1,10)
        if minimum>demand:raise ValueError("Minimum supérieur à charge")
        need=max(0,demand-local)
        req=max(0,minimum-local)
        rows.append(dict(code=r["code"],charge=demand,capacite_locale=local,minimum_service=minimum,plafond_renfort=cap,
            priorite=weight,besoin_initial=need,min_renfort=req,renfort=0))
    conflicts=[r["code"] for r in rows if r["min_renfort"]>r["plafond_renfort"]]
    required=sum(r["min_renfort"] for r in rows)
    if conflicts or required>pool:
        return dict(statut="minima_incompatibles",renfort_minimal_requis=required,renfort_disponible=pool,
                    secteurs_plafond_incompatible=conflicts,allocation=None)
    for r in rows:r["renfort"]=r["min_renfort"]
    left=pool-required
    while left:
        candidates=[r for r in rows if r["renfort"]<min(r["plafond_renfort"],r["besoin_initial"])]
        if not candidates:break
        # poids primaire; égalité : plus grand manque relatif à la charge, puis code
        r=min(candidates,key=lambda r:(-r["priorite"],-Fraction(r["besoin_initial"]-r["renfort"],max(1,r["charge"])),r["code"]))
        r["renfort"]+=1;left-=1
    for r in rows:
        r["reste_non_couvert"]=r["besoin_initial"]-r["renfort"]
        r["service_apres"]=min(r["charge"],r["capacite_locale"]+r["renfort"])
    return dict(statut="allocation_sur_entrees",bloc_minutes=minutes,renfort_utilise=pool-left,
        renfort_libre=left,deficit_avant=sum(r["besoin_initial"] for r in rows),
        deficit_apres=sum(r["reste_non_couvert"] for r in rows),
        deficit_pondere=sum(r["reste_non_couvert"]*r["priorite"] for r in rows),
        secteurs=rows,limite="Blocs nets fongibles, plafonds et poids attestés; aucune affectation de personne ni optimisation de tournée.")
if __name__=="__main__":sys.exit(cli(calculate))
