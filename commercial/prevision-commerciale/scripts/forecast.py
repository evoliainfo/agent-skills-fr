"""Scénarios conditionnels sur commandes ; contrôle sur snapshots gelés."""
from commun import *
def calculate(d):
    if not isinstance(d,dict):raise ValueError("Objet attendu")
    if d.get("mode")=="scenario":
        schema(d,"mode devise base date_snapshot date_fin objectif acquis opportunites retard_central")
        currency(d["devise"]);basis(d["base"],"COMMANDES_NETTES_HT")
        now,end=date_iso(d["date_snapshot"]),date_iso(d["date_fin"])
        if end<now:raise ValueError("Fin antérieure au snapshot")
        target,booked=dec(d["objectif"]),dec(d["acquis"])
        b=c=h=booked;rows=[];stress=None;retard=d["retard_central"]
        if retard is not None:code(retard)
        if type(d["opportunites"]) is not list:raise ValueError("Opportunités liste")
        for r in unique(d["opportunites"]) if d["opportunites"] else []:
            schema(r,"code montant cloture bas central haut")
            v=dec(r["montant"]);t=date_iso(r["cloture"]);p,q,s=(probability(r[k]) for k in ("bas","central","haut"))
            if not p<=q<=s:raise ValueError("Ordre scénarios")
            incl=now<=t<=end
            if incl:
                b+=v*p;c+=v*q;h+=v*s
                if r["code"]==retard:stress=v*q
            rows.append(dict(code=r["code"],inclus=incl,central=v*q if incl else None))
        if retard is not None and stress is None:raise ValueError("Retard non applicable à une opportunité dans la période")
        return dict(devise=d["devise"],objectif=target,acquis=booked,bas=b,central=c,haut=h,ecart_central=c-target,central_stresse=None if stress is None else c-stress,opportunites=rows)
    if d.get("mode")=="backtest":
        schema(d,"mode devise base horizon_jours periodes")
        currency(d["devise"]);basis(d["base"],"COMMANDES_NETTES_HT")
        horizon=whole(d["horizon_jours"],1,366)
        rows=[]
        for r in unique(d["periodes"]):
            schema(r,"code horizon_jours prevision baseline reel")
            if whole(r["horizon_jours"],1,366)!=horizon:raise ValueError("Horizons hétérogènes")
            p,b,a=(dec(r[k]) for k in ("prevision","baseline","reel"))
            rows.append(dict(code=r["code"],reel=a,erreur=p-a,erreur_baseline=b-a))
        total=sum(r["reel"] for r in rows);errors=sum(abs(r["erreur"]) for r in rows);baseline=sum(abs(r["erreur_baseline"]) for r in rows)
        return dict(devise=d["devise"],n=len(rows),mae=errors/len(rows),baseline_mae=baseline/len(rows),wape_pct=ratio(errors,total),baseline_wape_pct=ratio(baseline,total),biais_pct=ratio(sum(r["erreur"] for r in rows),total),periodes=rows)
    raise ValueError("Mode inconnu")
if __name__=="__main__":sys.exit(cli(calculate))
