"""CAC complet et contribution réalisée sur un horizon de cohorte constant."""
from commun import schema,unique,dec,whole,yes,currency,basis,sum_known,fraction,cli
from decimal import Decimal

def calculate(d):
    schema(d,"devise horizon_mois base cohortes cohortes_disjointes")
    currency(d["devise"]);h=whole(d["horizon_mois"],1,36)
    basis(d["base"],"nouveaux_clients_cohortes_couts_complets");disjoint=yes(d["cohortes_disjointes"])
    output={};total_couts=[];total_clients=[];complete=True
    for r in unique(d["cohortes"]):
        schema(r,"code nouveaux_clients controle_clients cout_marketing cout_vente controle_acquisition horizon_complet mois")
        n=whole(r["nouveaux_clients"],0,100000000);ctrl=None if r["controle_clients"] is None else whole(r["controle_clients"],0,100000000)
        m,v,control=(dec(r[k],nullable=True) for k in ("cout_marketing","cout_vente","controle_acquisition"))
        cost=sum_known([m,v]);reconciled=ctrl is not None and n==ctrl and cost is not None and control is not None and cost==control
        months=r["mois"]
        if type(months) is not list or len(months)!=h:raise ValueError("Un mois par âge de cohorte, y compris inconnus")
        contrib=[]
        for i,row in enumerate(months,1):
            schema(row,"mois revenu_net cout_variable")
            if whole(row["mois"],1,h)!=i:raise ValueError("Mois de cohorte non contigus")
            rev=dec(row["revenu_net"],nullable=True,signed=True);var=dec(row["cout_variable"],nullable=True)
            if n==0 and any(x not in (0,None) for x in (rev,var)):raise ValueError("Aucun client, revenu ou coût de service incohérent")
            contrib.append(None if rev is None or var is None else rev-var)
        observed=yes(r["horizon_complet"])
        cm=sum_known(contrib) if observed else None
        net=None if cm is None or not reconciled else cm-cost
        cac=fraction(cost,Decimal(n)) if reconciled else None
        first=durable=None;cum=None
        if cm is not None and reconciled:
            cum=[Decimal(0)]
            for c in contrib:cum.append(cum[-1]+c)
            if n>0:
                first=next((i for i,v in enumerate(cum) if v>=cost),None)
                durable=next((i for i in range(len(cum)) if min(cum[i:])>=cost),None)
        output[r["code"]]={"reconcilie":reconciled,"horizon_complet":observed,"cac_complet":cac,
            "contribution_avant_acquisition":cm,"contribution_nette":net,
            "contribution_par_client":fraction(cm,Decimal(n)),"ratio_contribution_cac":fraction(cm,cost) if reconciled else None,
            "premier_franchissement_mois":first,"recuperation_mois":durable,"contribution_cumulee":cum}
        complete=complete and reconciled and cm is not None
        total_couts.append(cost if reconciled else None);total_clients.append(Decimal(n) if reconciled else None)
    return {"cohortes":output,"cac_global":fraction(sum_known(total_couts),sum_known(total_clients)) if disjoint else None,
            "comparaison_complete":complete and disjoint,"ltv_predite":False}
if __name__=="__main__":raise SystemExit(cli(calculate))
