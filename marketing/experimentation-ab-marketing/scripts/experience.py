"""Deux proportions binaires, test fixe équilibré, contrôle SRM et garde-fou."""
from commun import schema,whole,yes,basis,probability,cli
from math import sqrt,ceil,erfc
from statistics import NormalDist

Z=NormalDist().inv_cdf(.975)
Z_POWER=NormalDist().inv_cdf(.8)
def arm(r):
    schema(r,"n succes evenements_indesirables")
    n=whole(r["n"],0,100000000)
    return n,whole(r["succes"],0,n),whole(r["evenements_indesirables"],0,n)

def interval(a,na,b,nb):
    # Approximation normale non poolée, seulement si succès/échecs suffisants.
    p,q=a/na,b/nb
    diff=q-p
    se=sqrt(p*(1-p)/na+q*(1-q)/nb)
    return [max(-1,diff-Z*se),min(1,diff+Z*se)]

def calculate(d):
    schema(d,"base taux_reference effet_detectable effet_min_utile hausse_max_garde_fou effectif_planifie_par_bras duree_plan_atteinte analyse_prevue randomisation_confirmee donnees_valides A B")
    basis(d["base"],"ab_fixe_50_50_independant")
    p,eff,practical,tol=(float(probability(d[k])) for k in ("taux_reference","effet_detectable","effet_min_utile","hausse_max_garde_fou"))
    q=p+eff
    if not 0<p<q<1 or practical>=1:raise ValueError("Taux ou effet invalide")
    pbar=(p+q)/2
    n_min=ceil(((Z*sqrt(2*pbar*(1-pbar))+Z_POWER*sqrt(p*(1-p)+q*(1-q)))/eff)**2+2/eff)
    nplan=whole(d["effectif_planifie_par_bras"],1,100000000)
    if nplan<n_min:raise ValueError("Plan sous l'effectif primaire indicatif")
    flags=[yes(d[k]) for k in ("duree_plan_atteinte","analyse_prevue","randomisation_confirmee","donnees_valides")]
    na,a,ga=arm(d["A"]);nb,b,gb=arm(d["B"]);n=na+nb
    p_srm=erfc(sqrt(((na-nb)**2/n)/2)) if n>=20 else None
    sufficient=na>0 and nb>0 and min(a,na-a,b,nb-b,ga,na-ga,gb,nb-gb)>=10
    pa=a/na if na else None;pb=b/nb if nb else None
    dg=gb/nb-ga/na if na and nb else None
    ci=interval(a,na,b,nb) if sufficient else None
    cg=interval(ga,na,gb,nb) if sufficient else None
    if not all(flags[1:]) or (p_srm is not None and p_srm<.01):status="invalide"
    elif not flags[0] or min(na,nb)<nplan:status="incomplet"
    elif not sufficient:status="effectifs_evenements_insuffisants"
    elif cg[0]>tol:status="garde_fou_en_echec"
    elif cg[1]>=tol:status="garde_fou_non_demontre"
    elif ci[0]>practical:status="soumettre_B"
    else:status="non_concluant"
    return {"statut":status,"effectif_min_approx_par_bras":n_min,"taux_A":pa,"taux_B":pb,
            "difference":pb-pa if pa is not None and pb is not None else None,"ic95_difference":ci,
            "difference_garde_fou":dg,"ic95_garde_fou":cg,"p_srm":p_srm,"decision_automatique":False}
if __name__=="__main__":raise SystemExit(cli(calculate))
