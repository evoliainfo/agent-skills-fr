"""Diagnostic par segment, montants commerciaux en devise unique."""
from commun import *
def calculate(d):
    schema(d,"devise jours jours_reference base segments")
    currency(d["devise"]);basis(d["base"],"CA_NET_HT")
    if whole(d["jours"],1,366)!=whole(d["jours_reference"],1,366):raise ValueError("Périodes de durée différente")
    rows=[]
    for r in unique(d["segments"]):
        schema(r,"code ca objectif ca_reference cout_direct cout_reference")
        ca,obj,ref=dec(r["ca"],signed=True),dec(r["objectif"]),dec(r["ca_reference"],signed=True)
        cout,cref=dec(r["cout_direct"],nullable=True),dec(r["cout_reference"],nullable=True)
        m,mr=delta(ca,cout),delta(ref,cref)
        rows.append(dict(code=r["code"],ca=ca,objectif=obj,ca_reference=ref,ecart=ca-obj,deficit=max(0,obj-ca),excedent=max(0,ca-obj),croissance_pct=ratio(ca-ref,ref),marge=m,marge_reference=mr,marge_pct=ratio(m,ca)))
    ca=sum(r["ca"] for r in rows);obj=sum(r["objectif"] for r in rows);ref=sum(r["ca_reference"] for r in rows)
    deficit=sum(r["deficit"] for r in rows);exc=sum(r["excedent"] for r in rows)
    m=sum_known(r["marge"] for r in rows);mr=sum_known(r["marge_reference"] for r in rows)
    for r in rows:r["part_deficit_pct"]=ratio(r["deficit"],deficit)
    return dict(devise=d["devise"],ca=ca,objectif=obj,ca_reference=ref,ecart=ca-obj,deficit_brut=deficit,excedent=exc,atteinte_pct=ratio(ca,obj),croissance_pct=ratio(ca-ref,ref),marge=m,marge_reference=mr,variation_marge=delta(m,mr),marge_pct=ratio(m,ca),segments=rows)
if __name__=="__main__":sys.exit(cli(calculate))
