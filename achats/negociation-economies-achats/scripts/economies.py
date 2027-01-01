"""Pont de dépenses et économies à volume réellement acheté, sans double comptage."""
from commun import *
def calculate(d):
    schema(d,"devise comparable realise_verifie quantite_reference quantite_actuelle cout_unitaire_reference cout_unitaire_actuel cout_unitaire_offre_initiale cout_transition");currency(d["devise"])
    if not yes(d["comparable"]):raise ValueError("Base de coût non comparable")
    verified=yes(d["realise_verifie"])
    q0,q1=(whole(d[k],0) for k in ("quantite_reference","quantite_actuelle"))
    p0,p1=(dec(d[k]) for k in ("cout_unitaire_reference","cout_unitaire_actuel"));p_offer=dec(d["cout_unitaire_offre_initiale"],nullable=True);trans=dec(d["cout_transition"])
    old=q0*p0;new=q1*p1;volume=(q1-q0)*p0;price=q1*(p1-p0);gross=-price;net=gross-trans
    return dict(devise=d["devise"],depense_reference=old,depense_actuelle=new,variation_volume=volume,variation_prix=price,variation_totale_avec_transition=new+trans-old,economie_prix_brute=gross,economie_nette_conditionnelle=net,economie_nette_realisee=net if verified else None,ecart_offre_initiale=None if p_offer is None else q1*(p_offer-p1),cout_transition=trans)
if __name__=="__main__":sys.exit(cli(calculate))
