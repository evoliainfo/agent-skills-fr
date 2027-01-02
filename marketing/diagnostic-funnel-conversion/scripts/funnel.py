"""Cohorte imbriquée et scénario de changement d'une transition, pas causal."""
from commun import schema,unique,dec,whole,yes,currency,code,basis,probability,fraction,cli
from decimal import Decimal, ROUND_CEILING

def calculate(d):
    schema(d,"devise unite fenetre_complete cohorte_imbriquee controle_entree controle_final etapes cible_etape taux_cible marge_par_conversion cout_changement")
    currency(d["devise"]);basis(d["unite"],"personnes_uniques")
    mature=yes(d["fenetre_complete"]);nested=yes(d["cohorte_imbriquee"])
    controls=[None if d[k] is None else whole(d[k],0,100000000) for k in ("controle_entree","controle_final")]
    rows=unique(d["etapes"],limit=20)
    if len(rows)<2:raise ValueError("Deux étapes minimum")
    names=[];volumes=[]
    for r in rows:
        schema(r,"code volume");names.append(r["code"]);volumes.append(None if r["volume"] is None else whole(r["volume"],0,100000000))
    # Vérifier la décroissance même lorsque certaines étapes sont inconnues.
    known=[v for v in volumes if v is not None]
    if any(b>a for a,b in zip(known,known[1:])):raise ValueError("Étapes non imbriquées")
    target=code(d["cible_etape"])
    if target not in names[1:]:raise ValueError("Transition cible inconnue")
    idx=names.index(target);rate=probability(d["taux_cible"])
    margin=dec(d["marge_par_conversion"],nullable=True,signed=True);cost=dec(d["cout_changement"],nullable=True)
    valid=mature and nested and all(v is not None for v in volumes+controls) and volumes[0]==controls[0] and volumes[-1]==controls[1]
    trans={}
    for j in range(1,len(names)):
        a,b=volumes[j-1:j+1]
        r=fraction(Decimal(b),Decimal(a)) if valid else None
        trans[names[j]]={"taux":r,"perdus":a-b if valid else None}
    overall=fraction(Decimal(volumes[-1]),Decimal(volumes[0])) if valid else None
    scenario=None
    if valid and volumes[idx-1]>0 and (idx==len(names)-1 or volumes[idx]>0):
        down=Decimal(1) if idx==len(names)-1 else Decimal(volumes[-1])/Decimal(volumes[idx])
        # Projection agrégée, pas de personnes fractionnaires observées.
        forecast=Decimal(volumes[idx-1])*rate*down
        add=forecast-volumes[-1]
        net=None if margin is None or cost is None else add*margin-cost
        threshold=None if margin is None or cost is None or margin<=0 else (cost/margin).to_integral_value(rounding=ROUND_CEILING)
        scenario={"conversions_prevues":forecast,"conversions_add":add,"contribution_add_nette":net,"conversions_add_seuil":threshold}
    return {"valide":valid,"transitions":trans,"conversion_globale":overall,"scenario":scenario,"causalite_demontree":False}
if __name__=="__main__":raise SystemExit(cli(calculate))
