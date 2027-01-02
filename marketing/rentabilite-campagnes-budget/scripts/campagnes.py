"""Contribution attribuée descriptive et scénarios de dépenses additionnelles."""
from commun import schema,unique,dec,whole,yes,currency,code,basis,fraction,cli
from decimal import Decimal

def calculate(d):
    schema(d,"devise periode base budget_additionnel_max couts_reconcilies campagnes scenarios")
    currency(d["devise"]);code(d["periode"])
    basis(d["base"],"attribution_non_causale_et_scenarios_incrementaux")
    limit=dec(d["budget_additionnel_max"]);reconciled=yes(d["couts_reconcilies"])
    channels={}
    for r in unique(d["campagnes"]):
        schema(r,"code depense_media cout_hors_media revenu_attribue cout_variable_attribue commandes_attribuees")
        media,other,rev,var=(dec(r[k],nullable=True,signed=k=="revenu_attribue") for k in ("depense_media","cout_hors_media","revenu_attribue","cout_variable_attribue"))
        n=None if r["commandes_attribuees"] is None else whole(r["commandes_attribuees"],0,100000000)
        if n==0 and rev not in (0,None):raise ValueError("Revenu sans commande attribuée")
        pre=None if any(v is None for v in (rev,var,other)) or not reconciled else rev-var-other
        net=None if pre is None or media is None else pre-media
        channels[r["code"]]={"roas":fraction(rev,media) if reconciled else None,"cpa_media":fraction(media,Decimal(n)) if reconciled and n is not None and media is not None and media>0 else None,
           "contribution_attribuee_nette":net,"media_max_equilibre":pre,
           "roas_seuil":fraction(rev,pre) if rev is not None and rev>0 else None}
    scenarios={};valid={};unknown=[]
    for r in unique(d["scenarios"],limit=50):
        schema(r,"code campagne depense_media_add cout_hors_media_add revenu_add cout_variable_add capacite_ok base_prevision")
        code(r["campagne"])
        if r["campagne"] not in channels:raise ValueError("Campagne inconnue")
        if r["base_prevision"] not in ("hypothese","experience","inconnu"):raise ValueError("Base de prévision invalide")
        m,o,rev,var=(dec(r[k],nullable=True,signed=k=="revenu_add") for k in ("depense_media_add","cout_hors_media_add","revenu_add","cout_variable_add"))
        cap=r["capacite_ok"]
        if cap is not None:yes(cap)
        spend=None if m is None or o is None else m+o
        net=None if spend is None or rev is None or var is None else rev-var-spend
        if cap is False or (spend is not None and spend>limit):ok=False
        elif cap is None or net is None or r["base_prevision"]=="inconnu":ok=None
        else:ok=True
        if ok is None:unknown.append(r["code"])
        if ok is True:valid[r["code"]]=net
        scenarios[r["code"]]={"faisable":ok,"depense_add":spend,"contribution_add":net,"base_prevision":r["base_prevision"]}
    complete=not unknown and reconciled
    best=sorted(k for k,v in valid.items() if v==max(valid.values())) if valid and complete else ([] if complete else None)
    return {"campagnes":channels,"scenarios":scenarios,"comparaison_complete":complete,"meilleurs_scenarios":best,
            "scenarios_incomplets":sorted(unknown),"causalite_demontree":False}
if __name__=="__main__":raise SystemExit(cli(calculate))
