"""Deux règles descriptives de crédit, rapprochées au total de commandes unique."""
from commun import schema,unique,dec,whole,yes,currency,code,basis,fraction,sum_known,cli
from decimal import Decimal

def calculate(d):
    schema(d,"devise periode_conversion fenetre_jours base controle_commandes controle_revenu parcours_exhaustifs_disjoints declarations_comparables parcours plateformes")
    currency(d["devise"]);code(d["periode_conversion"]);whole(d["fenetre_jours"],1,365)
    basis(d["base"],"commandes_uniques_net_ht")
    count=None if d["controle_commandes"] is None else whole(d["controle_commandes"],0,100000000)
    revenue=dec(d["controle_revenu"],nullable=True,signed=True)
    disjoint=yes(d["parcours_exhaustifs_disjoints"]);comparable=yes(d["declarations_comparables"])
    first={};last={};total=0;rev_total=Decimal(0);unknown=0
    def allocate(report,k,n,rev):
        row=report.setdefault(k,{"commandes":0,"revenu":Decimal(0)})
        row["commandes"]+=n;row["revenu"]+=rev
    for r in unique(d["parcours"],limit=1000):
        schema(r,"code canaux commandes revenu_net")
        cs=r["canaux"]
        if type(cs) is not list or len(cs)>100:raise ValueError("Parcours invalide")
        if any(code(x)=="INCONNU" for x in cs):raise ValueError("INCONNU réservé aux parcours vides")
        n=whole(r["commandes"],0,100000000);rev=dec(r["revenu_net"],signed=True)
        if n==0 and rev!=0:raise ValueError("Revenu sans commande")
        total+=n;rev_total+=rev
        if not cs:unknown+=n
        allocate(first,cs[0] if cs else "INCONNU",n,rev)
        allocate(last,cs[-1] if cs else "INCONNU",n,rev)
    reconciled=disjoint and count is not None and revenue is not None and total==count and rev_total==revenue
    plat=d["plateformes"];decl=None
    if plat!=[]:
        values=[]
        for r in unique(plat):
            schema(r,"code commandes_declarees")
            values.append(dec(r["commandes_declarees"],nullable=True))
        decl=sum_known(values)
    return {"reconcilie":reconciled,"commandes_parcours":total,"revenu_parcours":rev_total,
            "premier_contact":first if reconciled else None,"dernier_contact":last if reconciled else None,
            "part_sans_parcours":fraction(Decimal(unknown),Decimal(total)) if reconciled else None,
            "somme_declarations":decl,"ecart_brut_declarations":decl-total if reconciled and comparable and decl is not None else None,
            "causalite_demontree":False}
if __name__=="__main__":raise SystemExit(cli(calculate))
