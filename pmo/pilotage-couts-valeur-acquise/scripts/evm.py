"""Valeur acquise cumulée ; les projections sont des scénarios, pas des certitudes."""
from commun import schema,unique,dec,yes,currency,date_iso,code,basis,sum_known,fraction,cli

def calculate(d):
    schema(d,"devise version_reference date_statut base controle_ac lots")
    currency(d["devise"]);code(d["version_reference"]);date_iso(d["date_statut"])
    basis(d["base"],"couts_encourus_meme_perimetre")
    control=dec(d["controle_ac"],nullable=True)
    lots=[]
    for r in unique(d["lots"]):
        schema(r,"code bac pv ev ac etc ev_justifie")
        b,p,e,a,t=(dec(r[k],nullable=k!="bac") for k in ("bac","pv","ev","ac","etc"))
        if b<=0 or (p is not None and p>b) or (e is not None and e>b):
            raise ValueError("Budget du lot positif ; PV et EV bornées par BAC")
        lots.append((b,p,e,a,t,yes(r["ev_justifie"])))
    b,p,e,a,t=(sum_known(x[i] for x in lots) for i in range(5))
    ev_ok=e is not None and all(x[5] for x in lots)
    ac_ok=a is not None and control is not None and a==control
    ev=e if ev_ok else None
    ac=a if ac_ok else None
    cpi=fraction(ev,ac);spi=fraction(ev,p)
    remaining=None if ev is None else b-ev
    eac_plan=None if ac is None or remaining is None else ac+remaining
    # Fin de périmètre : aucun coût supplémentaire supposé dans les scénarios d'efficacité.
    eac_cpi=None if ac is None or remaining is None else (ac if remaining==0 else (ac+remaining/cpi if cpi is not None and cpi>0 else None))
    bottom=None if ac is None or t is None else ac+t
    tcpi=fraction(remaining,b-ac) if ac is not None and remaining is not None and remaining>0 else None
    return {"devise":d["devise"],"bac":b,"pv":p,"ev_declaree":e,"ac_declare":a,
            "ev_validee":ev_ok,"ac_reconcilie":ac_ok,"ev":ev,"ac":ac,
            "cpi":cpi,"spi":spi,"cv":None if ev is None or ac is None else ev-ac,
            "sv":None if ev is None or p is None else ev-p,"eac_bottom_up":bottom,
            "eac_efficacite_prevue":eac_plan,"eac_cpi":eac_cpi,"tcpi_bac":tcpi,
            "vac_bottom_up":None if bottom is None else b-bottom}
if __name__=="__main__":raise SystemExit(cli(calculate))
