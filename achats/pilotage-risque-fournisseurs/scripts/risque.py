"""Indicateurs de fournisseur sur données contractuelles, sans score opaque."""
from commun import *
def state(x):
    if x not in ("oui","non","inconnu"):raise ValueError("État oui/non/inconnu requis")
    return x
def calculate(d):
    schema(d,"devise jour_observation jours_periode fournisseurs");currency(d["devise"]);date_iso(d["jour_observation"]);whole(d["jours_periode"],1,366)
    rows=[]
    for r in unique(d["fournisseurs"]):
        schema(r,"code depense critique qualification alternative_prete lignes_dues lignes_otif unites_inspectees unites_rejetees objectif_otif rejets_max")
        spend=dec(r["depense"]);critical=yes(r["critique"]);qual=state(r["qualification"]);alt=state(r["alternative_prete"])
        due,good,inspected,rejected=(whole(r[k]) for k in ("lignes_dues","lignes_otif","unites_inspectees","unites_rejetees"))
        if good>due or rejected>inspected:raise ValueError("Numérateur supérieur au dénominateur")
        target,limit=probability(r["objectif_otif"]),probability(r["rejets_max"]);flags=[]
        otif=fraction(Decimal(good),Decimal(due));reject=fraction(Decimal(rejected),Decimal(inspected))
        if otif is None:flags.append("otif_inconnu")
        elif otif<target:flags.append("otif_sous_cible")
        if reject is None:flags.append("rejets_inconnus")
        elif reject>limit:flags.append("rejets_hors_cible")
        if qual!="oui":flags.append("qualification_non_demontree")
        if critical and alt!="oui":flags.append("continuite_non_demontree")
        rows.append(dict(code=r["code"],depense=spend,critique=critical,otif_pct=ratio(Decimal(good),Decimal(due)),rejets_pct=ratio(Decimal(rejected),Decimal(inspected)),qualification=qual,alternative_prete=alt,alertes=flags))
    total=sum(r["depense"] for r in rows)
    for r in rows:r["part_depense_pct"]=ratio(r["depense"],total)
    return dict(devise=d["devise"],depense=total,fournisseurs=rows)
if __name__=="__main__":sys.exit(cli(calculate))
