"""Flux d'inventaire, coût par résolution et capacité déterministe sur période."""
from commun import *
from decimal import ROUND_FLOOR

def calculate(d):
    schema(d,"base devise ouverture nouveaux reouverts entrees_transfert sorties_transfert resolutions cloture_controle cout_complet reouvertures_cohorte resolutions_cohorte_mature prevision")
    basis(d["base"],"tickets_flux_semaine");currency(d["devise"])
    vals={k:whole(d[k]) for k in "ouverture nouveaux reouverts entrees_transfert sorties_transfert resolutions cloture_controle reouvertures_cohorte resolutions_cohorte_mature".split()}
    v=vals
    close=v["ouverture"]+v["nouveaux"]+v["reouverts"]+v["entrees_transfert"]-v["sorties_transfert"]-v["resolutions"]
    if close<0 or v["reouvertures_cohorte"]>v["resolutions_cohorte_mature"]:raise ValueError("Flux ou cohorte impossible")
    cost=dec(d["cout_complet"])
    p=d["prevision"];schema(p,"nouveaux reouverts entrees_transfert sorties_transfert objectif_backlog heures_payees taux_productif minutes_par_resolution cout_heure heures_additionnelles_max")
    pv={k:whole(p[k]) for k in "nouveaux reouverts entrees_transfert sorties_transfert objectif_backlog".split()}
    hours=dec(p["heures_payees"]);prod=probability(p["taux_productif"]);aht=dec(p["minutes_par_resolution"]);ch=dec(p["cout_heure"]);maxh=dec(p["heures_additionnelles_max"])
    if prod<=0 or aht<=0:raise ValueError("Productivité et durée strictement positives")
    keys="capacite_resolutions resolutions_requises backlog_prevu heures_additionnelles_requises cout_additionnel_requis objectif_faisable".split()
    if close!=v["cloture_controle"]:
        return {"statut":"non_reconcilie","cloture_calculee":close,"ecart_cloture":close-v["cloture_controle"],"cout_par_resolution":None,"taux_reouverture_cohorte":None,**dict.fromkeys(keys)}
    demand=close+pv["nouveaux"]+pv["reouverts"]+pv["entrees_transfert"]-pv["sorties_transfert"]
    if demand<0:raise ValueError("Transferts prévus supérieurs au disponible")
    cap=int((hours*prod*60/aht).to_integral_value(rounding=ROUND_FLOOR))
    need=max(0,demand-pv["objectif_backlog"])
    add=max(Decimal(0),Decimal(need)*aht/(prod*60)-hours)
    return {"statut":"reconcilie","cloture_calculee":close,"ecart_cloture":0,"cout_par_resolution":fraction(cost,v["resolutions"]),"taux_reouverture_cohorte":fraction(Decimal(v["reouvertures_cohorte"]),v["resolutions_cohorte_mature"]),"capacite_resolutions":cap,"resolutions_requises":need,"backlog_prevu":max(0,demand-cap),"heures_additionnelles_requises":add,"cout_additionnel_requis":add*ch,"objectif_faisable":add<=maxh}
if __name__=="__main__":sys.exit(cli(calculate))
