"""Analyse de factures nettes HT, réconciliation avant ratios."""
from commun import *
def calculate(d):
    schema(d,"devise base jours total_source lignes");currency(d["devise"]);basis(d["base"],"FACTURES_NETTES_HT");whole(d["jours"],1,366)
    source=dec(d["total_source"],nullable=True,signed=True)
    by_supplier={};by_category={};by_contract={k:Decimal(0) for k in ("oui","non","inconnu")}
    gross=credits=Decimal(0)
    for r in unique(d["lignes"]):
        schema(r,"code categorie fournisseur factures avoirs contrat")
        category,supplier=code(r["categorie"]),code(r["fournisseur"]);state=r["contrat"]
        if state not in by_contract:raise ValueError("État contrat oui/non/inconnu requis")
        g,c=dec(r["factures"]),dec(r["avoirs"]);n=g-c;gross+=g;credits+=c
        by_supplier[supplier]=by_supplier.get(supplier,Decimal(0))+n
        by_category[category]=by_category.get(category,Decimal(0))+n
        by_contract[state]+=n
    net=gross-credits
    status="source_inconnue" if source is None else ("ok" if net==source else "ecart_source")
    def ranks(group):
        usable=status=="ok" and net>0 and all(v>=0 for v in group.values())
        return [dict(code=k,net=v,part_pct=ratio(v,net) if usable else None) for k,v in sorted(group.items(),key=lambda kv:(-kv[1],kv[0]))]
    valid=status=="ok" and net>0 and all(v>=0 for v in by_contract.values())
    return dict(devise=d["devise"],statut=status,factures=gross,avoirs=credits,net=net,total_source=source,ecart_source=delta(net,source),sous_contrat=by_contract["oui"],hors_contrat=by_contract["non"],contrat_inconnu=by_contract["inconnu"],sous_contrat_pct=ratio(by_contract["oui"],net) if valid else None,hors_contrat_pct=ratio(by_contract["non"],net) if valid else None,inconnu_pct=ratio(by_contract["inconnu"],net) if valid else None,fournisseurs=ranks(by_supplier),categories=ranks(by_category))
if __name__=="__main__":sys.exit(cli(calculate))
