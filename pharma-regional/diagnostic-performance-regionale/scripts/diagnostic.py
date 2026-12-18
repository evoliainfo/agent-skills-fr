"""Diagnostic agrégé et pont prix/volume/mix, Python 3.9+."""
from commun import *
def diagnostic(d):
    schema(d,"univers_complet marche_regional_comparable secteurs")
    complete=yes(d["univers_complet"]);regional_market=yes(d["marche_regional_comparable"])
    rows=[]
    for r in unique(d["secteurs"]):
        schema(r,"code ca objectif reference comparable_reference sellout marche comparable_marche")
        ca,ref=dec(r["ca"],True,True),dec(r["reference"],True,True)
        obj=dec(r["objectif"],True);sell,market=dec(r["sellout"],True),dec(r["marche"],True)
        comp=yes(r["comparable_reference"]);mcomp=yes(r["comparable_marche"])
        if mcomp and None not in (sell,market) and sell>market:raise ValueError("Sell-out supérieur au marché comparable")
        rows.append(dict(code=r["code"],ca=ca,objectif=obj,reference=ref if comp else None,
            ecart=delta(ca,obj),atteinte_pct=ratio(ca,obj),variation=delta(ca,ref) if comp else None,
            croissance_pct=ratio(delta(ca,ref),ref) if comp else None,sellout=sell if mcomp else None,
            marche=market if mcomp else None,pdm_pct=ratio(sell,market) if mcomp else None))
    tot=lambda k:sum_known(r[k] for r in rows) if complete else None
    ca,obj,ref=tot("ca"),tot("objectif"),tot("reference")
    gaps=tot("ecart")
    gross=sum((-r["ecart"] for r in rows if r["ecart"]<0),Decimal(0)) if gaps is not None else None
    surplus=sum((r["ecart"] for r in rows if r["ecart"]>0),Decimal(0)) if gaps is not None else None
    for r in rows:
        r["part_deficit_brut_pct"]=ratio(max(Decimal(0),-r["ecart"]),gross) if gross is not None else None
    return dict(statut="univers_declare_complet" if complete else "univers_incomplet",
        ca=ca,objectif=obj,ecart=delta(ca,obj),deficit_brut=gross,excédents=surplus,
        croissance_pct=ratio(delta(ca,ref),ref),atteinte_pct=ratio(ca,obj),
        pdm_region_pct=ratio(tot("sellout"),tot("marche")) if regional_market else None,secteurs=rows,
        limite="CA et sell-out distincts; comparabilité et autorisation attestées, pas validées par le code.")
def bridge(d):
    schema(d,"perimetre_stable_unites_homogenes produits")
    if not yes(d["perimetre_stable_unites_homogenes"]):return {"statut":"non_comparable","pont":None}
    rows=[]
    for r in unique(d["produits"]):
        schema(r,"code q0 q1 p0 p1")
        q0,q1=whole(r["q0"]),whole(r["q1"])
        p0,p1=dec(r["p0"]),dec(r["p1"])
        if q0==0 or q1==0:return {"statut":"entree_sortie_produit_a_isoler","pont":None}
        rows.append((r["code"],q0,q1,p0,p1))
    q0=sum(r[1] for r in rows);q1=sum(r[2] for r in rows)
    ca0=sum((r[1]*r[3] for r in rows),Decimal(0));ca1=sum((r[2]*r[4] for r in rows),Decimal(0))
    vol=(q1-q0)*ca0/q0
    mix=sum(((Decimal(r[2])-Decimal(q1)*r[1]/q0)*r[3] for r in rows),Decimal(0))
    price=sum((r[2]*(r[4]-r[3]) for r in rows),Decimal(0))
    q=lambda x:x.quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
    v,m,p=map(q,(vol,mix,price))
    diff=ca1-ca0
    return dict(statut="pont_reconcilie",ca_reference=ca0,ca_actuel=ca1,variation=diff,
        volume=v,mix=m,prix=p,residu_arrondi=diff-v-m-p,
        limite="Prix net moyen par SKU et unités homogènes; hors changements de périmètre, retours négatifs et causalité.")
def calculate(d):
    schema(d,"mode autorise donnees")
    if d["autorise"] is not True:raise ValueError("Agrégats autorisés requis")
    if d["mode"]=="diagnostic":return diagnostic(d["donnees"])
    if d["mode"]=="pont":return bridge(d["donnees"])
    raise ValueError("Mode inconnu")
if __name__=="__main__":sys.exit(cli(calculate))
