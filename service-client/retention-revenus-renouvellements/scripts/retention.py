"""Pont du revenu récurrent de fin de période, par compte pseudonymisé."""
from commun import *

def calculate(d):
    schema(d,"base devise periode_debut periode_fin controle_debut controle_fin comptes")
    basis(d["base"],"mrr_net_ht_fin_periode");currency(d["devise"])
    if date_iso(d["periode_fin"])<=date_iso(d["periode_debut"]):raise ValueError("Période incorrecte")
    control0=dec(d["controle_debut"]);control1=dec(d["controle_fin"])
    start=end=expand=contract=churn=new=Decimal(0);initial=lost=0
    rows=[]
    for r in unique(d["comptes"],limit=10000):
        schema(r,"code mrr_debut mrr_fin")
        a=dec(r["mrr_debut"]);b=dec(r["mrr_fin"])
        if a==b==0:raise ValueError("Compte sans revenu aux deux bornes hors périmètre")
        start+=a;end+=b
        if a==0:new+=b;motion="nouveau_ou_reactive"
        else:
            initial+=1
            if b==0:churn+=a;lost+=1;motion="perdu"
            elif b>a:expand+=b-a;motion="expansion"
            elif b<a:contract+=a-b;motion="contraction"
            else:motion="stable"
        rows.append({"code":r["code"],"variation":b-a,"mouvement":motion})
    assert start+expand-contract-churn+new==end
    good=start==control0 and end==control1
    return {"statut":"reconcilie" if good else "non_reconcilie","mrr_debut":start,"mrr_fin":end,"ecart_debut":start-control0,"ecart_fin":end-control1,"expansion":expand,"contraction":contract,"churn_mrr":churn,"nouveau_mrr":new,"grr":fraction(start-contract-churn,start) if good else None,"nrr":fraction(start+expand-contract-churn,start) if good else None,"churn_comptes":fraction(Decimal(lost),initial) if good else None,"comptes_initiaux":initial,"comptes_perdus":lost,"comptes":rows}
if __name__=="__main__":sys.exit(cli(calculate))
