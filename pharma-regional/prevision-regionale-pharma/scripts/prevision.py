"""Scénarios d'atterrissage et comparaison historique à baseline gelée."""
from commun import *
def scenario(d):
    schema(d,"univers_complet secteurs")
    complete=yes(d["univers_complet"]);rows=[]
    for r in unique(d["secteurs"]):
        schema(r,"code realise objectif reste_prudent reste_central reste_haut")
        real=dec(r["realise"],True,True);obj=dec(r["objectif"],True)
        low,base,high=[dec(r[k],True,True) for k in ("reste_prudent","reste_central","reste_haut")]
        known=[v for v in (low,base,high) if v is not None]
        if known!=sorted(known):raise ValueError("Scénarios non ordonnés")
        add=lambda x:sum_known([real,x])
        a,b,c=map(add,(low,base,high))
        rows.append(dict(code=r["code"],realise=real,objectif=obj,prudent=a,central=b,haut=c,
            ecart_central=delta(b,obj),atteinte_centrale_pct=ratio(b,obj)))
    tot=lambda k:sum_known(r[k] for r in rows) if complete else None
    o,l,b,h=map(tot,("objectif","prudent","central","haut"))
    return dict(statut="scenario_conditionnel",realise=tot("realise"),objectif=o,
        prudent=l,central=b,haut=h,ecart_prudent=delta(l,o),ecart_central=delta(b,o),
        ecart_haut=delta(h,o),amplitude=delta(h,l),secteurs=rows,limite="Scénarios nets attestés; pas des ventes acquises ou probabilités.")
def backtest(d):
    schema(d,"snapshots_anterieurs_et_comparables horizon_jours periodes")
    if not yes(d["snapshots_anterieurs_et_comparables"]):return {"statut":"non_comparable","resultats":None}
    horizon=whole(d["horizon_jours"],1,365)
    vals=[]
    for r in unique(d["periodes"]):
        schema(r,"code horizon_jours realise prevision baseline")
        if whole(r["horizon_jours"],1,365)!=horizon:raise ValueError("Horizons différents")
        vals.append((r["code"],)+tuple(dec(r[k],signed=True) for k in ("realise","prevision","baseline")))
    denom=sum((abs(r[1]) for r in vals),Decimal(0))
    def metrics(i):
        e=[r[i]-r[1] for r in vals]
        ae=sum(map(abs,e),Decimal(0));signed=sum(e,Decimal(0))
        return dict(mae=ae/len(e),wape_pct=ratio(ae,denom),biais_moyen=signed/len(e),biais_pct=ratio(signed,denom))
    a,b=metrics(2),metrics(3)
    return dict(statut="comparaison_descriptive",n=len(vals),horizon_jours=horizon,
        prevision=a,baseline=b,gain_mae=b["mae"]-a["mae"],
        erreurs_periode=[dict(code=r[0],realise=r[1],prevision=r[2],baseline=r[3],erreur_prevision=r[2]-r[1],erreur_baseline=r[3]-r[1]) for r in vals],
        limite="Biais positif = surestimation; WAPE sur somme des réalisations absolues; aucune preuve de performance future.")
def stress(d):
    schema(d,"scenario chocs")
    base=scenario(d["scenario"])
    changes={}
    valid={r["code"] for r in base["secteurs"]}
    for r in unique(d["chocs"]):
        schema(r,"code delta_central")
        if r["code"] not in valid:raise ValueError("Secteur absent du scénario initial")
        changes[r["code"]]=dec(r["delta_central"],signed=True)
    if base["central"] is None:return {"statut":"central_incomplet","central_stress":None}
    shock=sum(changes.values(),Decimal(0))
    central=base["central"]+shock
    return dict(statut="stress_central_isole",central_initial=base["central"],delta_central=shock,
        central_stress=central,ecart_cible_stress=delta(central,base["objectif"]),
        prudent_initial=base["prudent"],haut_initial=base["haut"],
        secteurs=[dict(code=r["code"],central_initial=r["central"],
                        delta_central=changes.get(r["code"],Decimal(0)),
                        central_stress=r["central"]+changes.get(r["code"],Decimal(0))) for r in base["secteurs"]],
        limite="Stress isolé du central, pas nouvelles bornes ordonnées; les scénarios initiaux restent inchangés.")
def calculate(d):
    schema(d,"autorise mode donnees")
    if d["autorise"] is not True:raise ValueError("Agrégats autorisés requis")
    if d["mode"]=="scenario":return scenario(d["donnees"])
    if d["mode"]=="backtest":return backtest(d["donnees"])
    if d["mode"]=="stress":return stress(d["donnees"])
    raise ValueError("Mode inconnu")
if __name__=="__main__":sys.exit(cli(calculate))
