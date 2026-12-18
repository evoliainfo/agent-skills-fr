"""Calculateur commercial officinal, données normalisées autorisées. Python 3.9+."""
import json
import math
import sys
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING

def schema(d, keys):
    if type(d) is not dict or set(d) != set(keys.split()):
        raise ValueError("Schéma exact requis")

def n(v, integer=False, signed=False):
    if v is None: return None
    if type(v) not in (int,float) or (integer and type(v) is not int) or not math.isfinite(v) or (not signed and v<0):
        raise ValueError("Valeur numérique non admissible")
    return Decimal(str(v))

def total(values):
    return None if any(v is None for v in values) else sum(values,Decimal(0))

def sub(a,b):
    return None if a is None or b is None else a-b

def div(a,b,k=1):
    return None if a is None or b is None or b<=0 else a/b*k

def bound(a,b):
    if a is not None and b is not None and a>b: raise ValueError("Numérateur supérieur à la base")

def ratio(a,b): return div(a,b,100)

def report(d):
    schema(d,"ca objectif reference visites_planifiees visites_plan_realisees comptes_eligibles comptes_visites cohorte_visites cohorte_convertis supplement_scenario")
    ca,ref,extra=[n(d[k],signed=True) for k in ("ca","reference","supplement_scenario")]
    obj=n(d["objectif"])
    vp,vr,ce,cv,co,conv=[n(d[k],integer=True) for k in ("visites_planifiees","visites_plan_realisees","comptes_eligibles","comptes_visites","cohorte_visites","cohorte_convertis")]
    for a,b in ((vr,vp),(cv,ce),(conv,co)): bound(a,b)
    return {"ca_realise":ca,"ecart_objectif":sub(ca,obj),"atteinte_pct":ratio(ca,obj),"croissance_pct":ratio(sub(ca,ref),ref),"realisation_visites_pct":ratio(vr,vp),"couverture_pct":ratio(cv,ce),"conversion_cohorte_pct":ratio(conv,co),"scenario_conditionnel":total([ca,extra])}

def secteur(d):
    schema(d,"comptes top_k univers_complet")
    if type(d["univers_complet"]) is not bool or type(d["top_k"]) is not int or d["top_k"]<=0 or not isinstance(d["comptes"],list) or not d["comptes"]: raise ValueError("Univers, top_k ou comptes invalides")
    seen=set(); cas=[]; refs=[]; visits=[]; active=[]
    for row in d["comptes"]:
        schema(row,"code ca reference visite actif")
        code=row["code"]
        if not isinstance(code,str) or not code.strip() or code in seen: raise ValueError("Code compte unique requis")
        seen.add(code)
        cas.append(n(row["ca"],signed=True));refs.append(n(row["reference"],signed=True))
        for key,out in (("visite",visits),("actif",active)):
            if row[key] is not None and type(row[key]) is not bool: raise ValueError("Booléen ou null requis")
            out.append(None if row[key] is None else Decimal(int(row[key])))
    complete=d["univers_complet"]
    t=total(cas) if complete else None
    r=total(refs) if complete else None
    count=Decimal(len(cas))
    top=None
    if t is not None and t>0 and all(x>=0 for x in cas) and d["top_k"]<=len(cas):
        top=ratio(sum(sorted(cas,reverse=True)[:d["top_k"]]),t)
    details=[]
    for row,ca,ref in zip(d["comptes"],cas,refs):
        details.append({"code":row["code"],"ca":ca,"reference":ref,"ecart":sub(ca,ref),
                        "croissance_pct":ratio(sub(ca,ref),ref),
                        "contribution_pct":ratio(ca,t) if t is not None and t>0 and all(v>=0 for v in cas) else None,
                        "visite":row["visite"],"actif":row["actif"]})
    return {"details_comptes":details,"comptes_observes":len(cas),"univers_complet_declare":complete,"ca_total":t,"reference_totale":r,"croissance_pct":ratio(sub(t,r),r),"couverture_pct":ratio(total(visits),count) if complete else None,"actifs_pct":ratio(total(active),count) if complete else None,"concentration_top_k_pct":top}

def stock(d):
    schema(d,"debut receptions sorties retours ajustement fin disponible jours delai revue securite receptions_utiles engagements")
    a,b,c,r,adj,e,avail,sec,inc,eng=[n(d[k],integer=True,signed=(k=="ajustement")) for k in ("debut","receptions","sorties","retours","ajustement","fin","disponible","securite","receptions_utiles","engagements")]
    jours,delai,revue=[n(d[k]) for k in ("jours","delai","revue")]
    bound(avail,e)
    expected=total([a,b,None if c is None else -c,None if r is None else -r,adj])
    residual=sub(e,expected)
    status="incomplet" if residual is None else ("rapproche" if residual==0 else "ecart")
    speed=div(c,jours) if status=="rapproche" else None
    cover=div(avail,speed) if speed is not None else None
    pos=total([avail,inc,None if eng is None else -eng])
    need=None
    if status=="rapproche" and speed is not None and speed>0 and None not in (delai,revue,sec,pos):
        need=max(Decimal(0),speed*(delai+revue)+sec-pos).to_integral_value(rounding=ROUND_CEILING)
    return {"statut":status,"stock_fin_theorique":expected,"residu":residual,"sorties_par_jour":speed,"couverture_jours":cover,"position_theorique":pos,"besoin_theorique_unites":need}

def tournee(d):
    schema(d,"debut fin retour_min taches")
    start,end,ret=[n(d[k],integer=True) for k in ("debut","fin","retour_min")]
    if None in (start,end) or end<start or end>1440 or not isinstance(d["taches"],list): raise ValueError("Journée invalide")
    prev=start; errors=[]; unknown=False; seen=set(); travel=Decimal(0); occupation=Decimal(0)
    for row in d["taches"]:
        schema(row,"code debut duree fenetre_debut fenetre_fin trajet_min")
        code=row["code"]
        if not isinstance(code,str) or not code or code in seen: raise ValueError("Code tâche unique requis")
        seen.add(code)
        s,dur,lo,hi,tr=[n(row[k],integer=True) for k in ("debut","duree","fenetre_debut","fenetre_fin","trajet_min")]
        if None in (s,dur,lo,hi) or dur<=0 or hi<lo or hi>1440: raise ValueError("Tâche invalide")
        if s<start or s<lo or s+dur>hi or s+dur>end: errors.append(code+":fenetre")
        if s<prev: errors.append(code+":chevauchement")
        if tr is None: unknown=True
        else:
            travel+=tr
            if s<prev+tr: errors.append(code+":trajet")
        prev=s+dur;occupation+=dur
    if ret is None: unknown=True
    else:
        travel+=ret
        if prev+ret>end: errors.append("retour")
    return {"statut":"incompatible" if errors else ("incomplet" if unknown else "compatible_sur_entrees"),"conflits":errors,"trajets_min":None if unknown else travel,"occupation_min":occupation,"marge_min":None if unknown else end-start-travel-occupation}

def calculate(d):
    schema(d,"mode donnees agregats_autorises")
    if d["agregats_autorises"] is not True: raise ValueError("Agrégats autorisés requis")
    modes={"reporting":report,"secteur":secteur,"stock":stock,"tournee":tournee}
    if not isinstance(d["mode"],str) or d["mode"] not in modes: raise ValueError("Mode inconnu")
    return {"mode":d["mode"],"resultats":modes[d["mode"]](d["donnees"]),"limite":"Contrôles arithmétiques sur entrées attestées; pas de validation réglementaire ni d'optimisation routière."}

def encode(v):
    if isinstance(v,Decimal):
        q=v.quantize(Decimal("0.000001"),rounding=ROUND_HALF_UP)
        r=float(q)
        if not math.isfinite(r): raise ValueError("Résultat non fini")
        return r
    raise TypeError("Type JSON invalide")

def main():
    # JSON CLI portable, y compris sous Windows.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        if len(sys.argv)!=2: raise ValueError("Usage : python calculs-pharma.py donnees.json")
        with open(sys.argv[1],encoding="utf-8") as file: print(json.dumps(calculate(json.load(file)),default=encode,ensure_ascii=False,allow_nan=False,indent=2))
    except (ValueError,TypeError,ArithmeticError,OSError) as exc:
        print(str(exc),file=sys.stderr);return 2
    return 0
if __name__=="__main__": sys.exit(main())
