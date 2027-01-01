"""Prix négocié HT et contribution de l'offre, coûts directs déclarés."""
from commun import *
from decimal import ROUND_CEILING
def calculate(d):
    schema(d,"devise prix_catalogue quantite remise cout_unitaire cout_fixe_offre taux_frais_ca taux_marge_min")
    currency(d["devise"])
    listp=dec(d["prix_catalogue"]);n=whole(d["quantite"],1);disc=probability(d["remise"])
    u,f=dec(d["cout_unitaire"]),dec(d["cout_fixe_offre"]);rate,target=probability(d["taux_frais_ca"]),probability(d["taux_marge_min"])
    if listp!=listp.quantize(Decimal(".01")):raise ValueError("Prix catalogue au centime requis")
    if listp<=0 or disc>=1 or rate+target>=1:raise ValueError("Prix, remise ou plancher irréalisable")
    net=(listp*(1-disc)).quantize(Decimal(".01"),rounding=ROUND_HALF_UP)
    if net<=0:raise ValueError("Prix net facturable nul")
    ca=net*n;vc=u*n;fees=ca*rate;cont=ca-vc-f-fees
    floor=(u+f/n)/(1-rate-target)
    floor_cent=floor.quantize(Decimal(".01"),rounding=ROUND_CEILING)
    gross_base=listp*n*(1-rate)-vc-f
    unit=net*(1-rate)-u
    equivalent=None if unit<=0 or gross_base<0 else max(0,int(((gross_base+f)/unit).to_integral_value(rounding=ROUND_CEILING)))
    return dict(devise=d["devise"],prix_net=net,ca_net=ca,cout_variable=vc,cout_fixe_offre=f,frais_ca=fees,contribution=cont,contribution_pct=ratio(cont,ca),respecte_marge=cont>=ca*target,prix_plancher_centime=floor_cent,remise_max_pct=None if floor_cent>listp else ratio(listp-floor_cent,listp),contribution_catalogue=gross_base,quantite_equivalente=equivalent)
if __name__=="__main__":sys.exit(cli(calculate))
