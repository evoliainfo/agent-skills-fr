"""Simulation d'une ligne commerciale HT, hors ristourne différée.
Conditions internes validées requises; aucun contrôle réglementaire automatisé.
"""
import json,sys
from decimal import Decimal, ROUND_HALF_UP, localcontext

def amount(x, maxval):
    if type(x) not in (int,float,str): raise ValueError("Nombre attendu")
    v=Decimal(str(x))
    if not v.is_finite() or not 0<=v<=maxval or v.as_tuple().exponent < -6: raise ValueError("Valeur hors limites")
    return v
def compute(d):
    if type(d) is not dict or set(d)!=set("conditions_validees prix_base_ht quantite remises_pct frais_ht arrondi".split()):
        raise ValueError("Schéma exact requis")
    if d["conditions_validees"] is not True: raise ValueError("Conditions non validées")
    if type(d["quantite"]) is not int or not 1<=d["quantite"]<=1000000: raise ValueError("Quantité invalide")
    if type(d["remises_pct"]) is not list or len(d["remises_pct"])>10: raise ValueError("Liste de remises invalide")
    p=amount(d["prix_base_ht"],Decimal("100000000"));q=d["quantite"]
    rates=[amount(r,Decimal(100)) for r in d["remises_pct"]]
    fees=amount(d["frais_ht"],Decimal("100000000"))
    if d["arrondi"] not in ("unitaire","ligne"): raise ValueError("Règle d'arrondi contractuelle requise")
    with localcontext() as ctx:
        ctx.prec=120
        net=p
        for r in rates: net*=1-r/100
        return result(p,q,fees,net,d["arrondi"])
def result(p,q,fees,net,rounding):
    cent=Decimal("0.01")
    money=lambda x:x.quantize(cent,rounding=ROUND_HALF_UP)
    line=money((money(net) if rounding=="unitaire" else net)*q)
    return {"prix_net_unitaire_ht_arrondi":str(money(net)),"montant_ligne_net_ht":str(line),
            "frais_ht_arrondis":str(money(fees)),"total_ht":str(line+money(fees)),
            "remise_equivalente_pct":None if p==0 else str((100*(1-net/p)).quantize(Decimal("0.0001"),rounding=ROUND_HALF_UP)),
            "arrondi":rounding,"limite":"Simulation de conditions attestées. Pas de validation des remises, prix de revente, TVA, marge ou ristourne différée."}
def main():
    # JSON CLI portable, y compris sous Windows.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        if len(sys.argv)!=2: raise ValueError("Usage : python calcul-conditions.py donnees.json")
        with open(sys.argv[1],encoding="utf-8") as f: print(json.dumps(compute(json.load(f)),ensure_ascii=False,indent=2))
    except (ValueError,TypeError,ArithmeticError,OSError) as e:
        print(str(e),file=sys.stderr);return 2
    return 0
if __name__=="__main__": sys.exit(main())
