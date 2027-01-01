"""Pipeline de commandes nettes HT, photographie à date sans écriture CRM."""
from commun import *
def calculate(d):
    schema(d,"devise base date_snapshot date_fin objectif acquis jours_inactivite historique opportunites")
    currency(d["devise"]);basis(d["base"],"COMMANDES_NETTES_HT")
    now,end=date_iso(d["date_snapshot"]),date_iso(d["date_fin"])
    if end<now:raise ValueError("Fin antérieure au snapshot")
    gap=max(Decimal(0),dec(d["objectif"])-dec(d["acquis"]))
    days=whole(d["jours_inactivite"],1,365)
    hist={}
    if type(d["historique"]) is not list:raise ValueError("Historique liste")
    for h in d["historique"]:
        schema(h,"etape gagne clos");s=code(h["etape"])
        if s in hist:raise ValueError("Étape historique dupliquée")
        w,t=dec(h["gagne"]),dec(h["clos"])
        if w>t:raise ValueError("Gagné supérieur au clos")
        hist[s]=fraction(w,t)
    if type(d["opportunites"]) is not list:raise ValueError("Opportunités liste")
    rows=[];brut=Decimal(0);credible=Decimal(0);pond=[]
    for o in unique(d["opportunites"]) if d["opportunites"] else []:
        schema(o,"code etape montant cloture dernier_contact prochaine_action qualifie")
        s=code(o["etape"]);v=dec(o["montant"]);close=date_iso(o["cloture"])
        seen=date_iso(o["dernier_contact"],True);nxt=date_iso(o["prochaine_action"],True);q=yes(o["qualifie"])
        if seen and seen>now:raise ValueError("Dernier contact futur")
        flags=[]
        if close<now:flags.append("cloture_passee")
        elif close>end:flags.append("hors_periode")
        else:brut+=v
        if not q:flags.append("non_qualifie")
        if seen is None or (now-seen).days>days:flags.append("inactive")
        if nxt is None:flags.append("sans_action")
        elif nxt<now:flags.append("action_passee")
        elif nxt>close:flags.append("action_apres_cloture")
        p=hist.get(s);weighted=None
        if not flags:
            credible+=v;weighted=None if p is None else v*p;pond.append(weighted)
        rows.append(dict(code=o["code"],etape=s,montant=v,alertes=flags,credible=not flags,taux_historique=p,pondere_credible=weighted))
    w=sum_known(pond)
    return dict(devise=d["devise"],gap=gap,pipeline_brut=brut,pipeline_credible=credible,pipeline_pondere_credible=w,couverture_brute=fraction(brut,gap),couverture_credible=fraction(credible,gap),couverture_ponderee=fraction(w,gap),gap_apres_pondere=None if w is None else max(0,gap-w),opportunites=rows)
if __name__=="__main__":sys.exit(cli(calculate))
